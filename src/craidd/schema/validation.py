"""
src/craidd/schema/validation.py — the Craidd validation contract.

The pure-function validation layer (architecture.md §6.2). Every write
path runs through these functions; they take plain data in and return
lists of human-readable error strings — an empty list means valid. They
never touch a database, a file, or the network: callers (the Write API,
craidd-init) supply everything needed, including the subject entity's
type and any existing-claim context for cardinality checks.

These functions validate CLAIM-TABLE-shaped data (design/v0.1-schema.md
§3.2) — subject_id, predicate, the typed value_* columns, qualifiers,
source_id, recorded_by, confidence, status. The looser v0 proposal
format (client/craidd_client.py) is mapped onto this shape by the write
path before validation.

Source of truth for the rules: design/v0.1-schema.md.
"""
from __future__ import annotations

import json
import re
from collections.abc import Collection, Mapping
from typing import Any

from .entity_types import VALID_ENTITY_TYPES
from .grain import (
    DECLARED_GRAINS,
    Grain,
    grain_of_entity_type,
    is_finer_than,
)
from .predicates import (
    PredicateDef,
    PREDICATE_REGISTRY,
    SEED_PREDICATES,
    VALUE_TYPES,
    CARDINALITIES,
)
from .qualifiers import QUALIFIER_KEYS, CLOSED_QUALIFIER_DOMAINS


# Confidence levels permitted on a claim (design/v0.1-schema.md §3.2 DDL).
VALID_CONFIDENCES: frozenset[str] = frozenset({"high", "medium", "low"})

# Claim lifecycle statuses (design/v0.1-schema.md §3.2 DDL).
VALID_CLAIM_STATUSES: frozenset[str] = frozenset(
    {"active", "superseded", "disputed", "withdrawn"}
)

# Entity visibility values (design/v0.1-schema.md §3.1).
VALID_VISIBILITIES: frozenset[str] = frozenset(
    {"public", "restricted", "private"}
)

# Known schemes for entity_proposal.entity.external_refs[].scheme. Per
# design/entity-proposal-shape.md §12.c (resolved 2026-05-16). Lives here
# alongside the other validation-layer constants — it's an entity-reference
# scheme registry, not a qualifier domain. Extensible for v0.3.
KNOWN_EXTERNAL_REF_SCHEMES: frozenset[str] = frozenset(
    {"uprn", "toid", "cadw", "blb", "nhle", "osm-id"}
)

# Proposal ID regexes for the entity-proposal-shape.md formats:
#   EP-<YYYYMMDD>-<HHMM>-<8 hex chars>  for entity proposals
#   B-<YYYYMMDD>-<HHMM>-<8 hex chars>   for bundles
# Both shared by validate_proposal (for bundle_id checks on claim proposals)
# and validate_entity_proposal. The corresponding claim-proposal id format
# (P-<YYYYMMDD-HHMMSS>-<8 hex>, deliberately a different shape because claim
# proposals can be created at sub-minute cadence) lives in
# client/craidd_client.py::_new_proposal_id.
_EP_ID_RE = re.compile(r"^EP-\d{8}-\d{4}-[0-9a-fA-F]{8}$")
_BUNDLE_ID_RE = re.compile(r"^B-\d{8}-\d{4}-[0-9a-fA-F]{8}$")

# value_type -> the claim column(s) that must carry the value. For
# 'bilingual', at least one of the pair must be populated; for 'date',
# value_date is required and value_date_text is an optional companion.
_VALUE_COLUMNS: dict[str, tuple[str, ...]] = {
    "text": ("value_text",),
    "int": ("value_int",),
    "real": ("value_real",),
    "date": ("value_date",),
    "geom": ("value_geom",),
    "bilingual": ("value_cy", "value_en"),
    "entity_ref": ("value_entity_ref",),
}


# Predicates whose value validate_claim checks against their constraint_json enum (task 4.1,
# decision 7: source_kind only, from constitution 0.1.9). + decision_outcome by P-2 (Llys 04/10/2026
# [sig:a40a1dcd], decision 9), a later ruling on that one predicate, taken after Mac 6's estate search
# found every held value inside its domain. Every other constraint_json (listed_grade, in_flood_zone)
# stays unenforced, as decision 7 left it.
VALUE_CHECKED_PREDICATES: frozenset[str] = frozenset({"source_kind", "decision_outcome", "service_provided",
                                                     "nhs_org_role", "care_home_supports",
                                                     "emergency_care_facility_type", "cancer_treatment_role",
                                                     "registration_status", "care_establishment_type",
                                                     "in_flood_zone_wales"})
_CONSTITUTION_FOR_VALUE_CHECK = "0.1.9 SCH-ENTITY-001 $defs.source_kind"
_VALUE_CHECK_BASIS: dict[str, str] = {
    "source_kind": f"closed domain, constitution {_CONSTITUTION_FOR_VALUE_CHECK}",
    "decision_outcome": "closed domain, P-2, Llys 04/10/2026 [sig:a40a1dcd]; an appeal outcome is appeal_outcome",
    "service_provided": "closed domain, G1, Llys 05/10/2026 [sig:75935d1b]; extendable only by a later decision",
    "nhs_org_role": "closed domain, card c0944 (PROPOSED with constitution 0.1.10); the role is a claim, Q1 [sig:8f0740b4]",
    "care_home_supports": "closed domain, card c1055 (PROPOSED in 0.2.41); six CIW terms enforced, Huw [sig:7d9c7466]",
    "emergency_care_facility_type": "closed domain, card c1352 (PROPOSED); StatsWales 3ce1cc28's own Hospital Type labels, verbatim [sig:e8842016]",
    "cancer_treatment_role": "closed domain, card c1834, RATIFIED [sig:699b0367]; 72d6b3's working list of four role words [sig:f34720ce]",
    "registration_status": "closed domain, card c1878, constitution 0.1.11 [sig:0ad68cf6]: registered, de-registered",
    "care_establishment_type": "closed domain, card c1878 [sig:0ad68cf6]: the register's types ruled so far (C9: each further type needs a ruling)",
    "in_flood_zone_wales": "closed domain, card c4762, Llys 27/12/2026 [sig:3730ee03]; no record where it could not be looked up",
}


# --- NHS organisation subjects (PROPOSED, card c0944; Llys 10/10/2026 Q4 [sig:02dd6f4c]) ---------
# Never guess a kind from the shape of a code. An `nhs_org` or `cluster` subject is written WITH its
# type, and a bare code is refused: `W00005` is not a subject, `nhs_org:W00005` is. The local part's
# shape is checked only so that a typo or a second prefix cannot pass; it never decides the kind.
ORG_SUBJECT_SHAPES: dict[str, "re.Pattern[str]"] = {
    "nhs_org": re.compile(r"^nhs_org:[A-Z0-9]{3,8}$"),
    "cluster": re.compile(r"^cluster:[A-Za-z0-9][A-Za-z0-9_-]{0,31}$"),
    # 0.1.11 (card c1878, [sig:0ad68cf6]; r2 C1, C2): lower case only; a minted HIW id is exactly m and four digits, a
    # CIW id its URN lower-cased; the m-and-digits form belongs to minted ids alone. 0.1.12 (card c1902, [sig:092052fa]):
    # a CQC id is its location id as CQC publishes it, nothing minted: 1-, a digit 1-9, then eight to ten more, as every
    # one of the 55,334 CQC-form ids on the 22/10/2026 active directory (sha256 ea3f91aa...) is. Observed, not promised:
    # an id outside it is refused, and a new length is admitted here by a minor release, a new prefix by the constitution.
    "care_establishment": re.compile(r"^care_establishment:(hiw-m[0-9]{4}|ciw-[a-z]{3}-[0-9]{8}(-[a-z]{4})?|cqc-1-[1-9][0-9]{8,10})$"),
}
_SUBJECT_FORM = {"nhs_org": "nhs_org:<code>", "cluster": "cluster:<code>",
                 "care_establishment": "care_establishment:<register>-<id>"}

# The value shapes of the _NHS_ORG references. "Contained in" points at an `area` on the gazetteer
# spine; "run by" and cluster membership point at the two new kinds. A reference of the wrong kind
# (a board's ODS code where its W11 GSS code belongs, or the reverse) is refused, so containment and
# governance cannot be swapped by accident (Q3 [sig:dc513d4d]).
ENTITY_REF_SHAPES: dict[str, "re.Pattern[str]"] = {
    "premises_in_lsoa": re.compile(r"^area:[EW]01\d{6}$"),
    "premises_in_authority": re.compile(r"^area:(E06|E07|E08|E09|W06)\d{6}$"),
    "premises_in_health_board": re.compile(r"^area:W11\d{6}$"),
    "run_by": ORG_SUBJECT_SHAPES["nhs_org"],
    "in_cluster": ORG_SUBJECT_SHAPES["cluster"],
    "also_listed_on_ods": ORG_SUBJECT_SHAPES["nhs_org"],      # 0.1.11 (c1878): a care establishment also on an ODS list
    # PROPOSED, card c1232: an Output Area's best-fit community, parish or non-civil-parished area.
    "area_in_community": re.compile(r"^area:(W04|E04|E43)\d{6}$"),
}


def org_subject_errors(subject_id: Any, applies_to: Collection[str]) -> list[str]:
    """Refuse a subject that is not written `<type>:<code>` for a predicate that applies ONLY to
    the organisation kinds (Q4). Returns [] for any predicate that applies to another kind, so no
    existing predicate is touched."""
    kinds = set(applies_to)
    if not kinds or not kinds <= set(ORG_SUBJECT_SHAPES):
        return []
    s = str(subject_id or "")
    if any(ORG_SUBJECT_SHAPES[k].match(s) for k in sorted(kinds)):
        return []
    if ":" not in s:
        return [f"subject '{s}' is a bare code: an NHS organisation, cluster or care establishment subject is "
                f"written with its type ({' or '.join(_SUBJECT_FORM[k] for k in sorted(kinds))}), never "
                f"typed from the shape of its code (Q4, Llys 10/10/2026 [sig:02dd6f4c])"]
    return [f"subject '{s}' is not a well-formed {' or '.join(sorted(kinds))} subject "
            f"({' or '.join(_SUBJECT_FORM[k] for k in sorted(kinds))})"]


def _is_empty(value: Any) -> bool:
    """True if a value is absent — None, or an empty/whitespace string."""
    if value is None:
        return True
    if isinstance(value, str) and value.strip() == "":
        return True
    return False


def validate_predicate_def(pred: PredicateDef) -> list[str]:
    """Validate that a predicate definition is itself well-formed. Used
    by craidd-init to check the seed set before writing it to the
    registry."""
    errors: list[str] = []
    if _is_empty(pred.name):
        errors.append("predicate name is empty")
    if pred.value_type not in VALUE_TYPES:
        errors.append(
            f"predicate '{pred.name}': value_type '{pred.value_type}' is not "
            f"one of {sorted(VALUE_TYPES)}"
        )
    if pred.cardinality not in CARDINALITIES:
        errors.append(
            f"predicate '{pred.name}': cardinality '{pred.cardinality}' is "
            f"not one of {sorted(CARDINALITIES)}"
        )
    if not pred.applies_to_types:
        errors.append(f"predicate '{pred.name}': applies_to_types is empty")
    for t in pred.applies_to_types:
        if t not in VALID_ENTITY_TYPES:
            errors.append(
                f"predicate '{pred.name}': applies_to type '{t}' is not a "
                f"valid entity type"
            )
    for q in pred.required_qualifiers:
        if q not in QUALIFIER_KEYS:
            errors.append(
                f"predicate '{pred.name}': required qualifier '{q}' is not a "
                f"known qualifier key"
            )
    if _is_empty(pred.description_en):
        errors.append(f"predicate '{pred.name}': description_en is empty")
    if _is_empty(pred.description_cy):
        errors.append(f"predicate '{pred.name}': description_cy is empty")
    if pred.constraint_json is not None:
        try:
            json.loads(pred.constraint_json)
        except (ValueError, TypeError) as exc:
            errors.append(
                f"predicate '{pred.name}': constraint_json is not valid JSON "
                f"({exc})"
            )
    errors.extend(_grain_declaration_errors(pred))
    return errors


def _grain_declaration_errors(pred: PredicateDef) -> list[str]:
    """Phase 8 tasks 8.1/8.2 — the REGISTRATION-time half of the grain rule.

    Two refusals, both of them here so a caller cannot get one without the
    other:

    1. NO GRAIN IS REFUSED. Absent is not a wildcard (accepted by Huw as Llys,
       25/08/2026). THERE IS NO LONGER ANY EXCEPTION: the frozen
       INTERIM_UNDECLARED list that once excused the 143 pre-rule predicates
       was emptied and removed by task 8.6 on 2026-09-12 (dispatch 200).
    2. A GRAIN THE PREDICATE'S OWN `applies_to_types` CONTRADICTS IS REFUSED.
       A predicate declaring an AREA-grain source while accepting `building`
       subjects is a standing permission to emit property-grain claims from an
       area-grain source — which is exactly the `alc-predictive-wales` fault,
       caught here at registration rather than at build. Coarser is untouched:
       a property-grain source that also applies to `area` is a roll-up, which
       is normal and wanted.
    """
    errors: list[str] = []
    grain = pred.finest_grain

    if not isinstance(grain, Grain):
        return [
            f"predicate '{pred.name}': finest_grain {grain!r} is not one of "
            f"{sorted(g.value for g in DECLARED_GRAINS)} — the value set is "
            f"closed (a fourth value is a ruling, not an edit)"
        ]

    if grain is Grain.UNDECLARED:
        errors.append(
            f"predicate '{pred.name}': finest_grain is not declared — "
            f"ABSENT IS NOT A WILDCARD (phase 8 task 8.2). Declare one of "
            f"{sorted(g.value for g in DECLARED_GRAINS)}: the finest grain "
            f"this predicate's SOURCE supports."
        )
        # An undeclared predicate has nothing to be consistent WITH, so the
        # applies_to cross-check below is skipped rather than guessed at.
        return errors

    for t in pred.applies_to_types:
        try:
            subject_grain = grain_of_entity_type(t)
        except KeyError:
            continue            # already reported as an invalid entity type
        if subject_grain is Grain.NOT_SPATIAL or grain is Grain.NOT_SPATIAL:
            if subject_grain is not grain:
                errors.append(
                    f"predicate '{pred.name}': finest_grain '{grain.value}' "
                    f"and applies_to type '{t}' ('{subject_grain.value}') are "
                    f"not comparable — a predicate about places cannot accept "
                    f"a subject that is not one, or the reverse"
                )
            continue
        if is_finer_than(subject_grain, grain):
            errors.append(
                f"predicate '{pred.name}': finest_grain is '{grain.value}' but "
                f"applies_to type '{t}' is '{subject_grain.value}' grain, which "
                f"is FINER — a predicate may not accept claims finer than its "
                f"source supports (phase 8 task 8.3). Coarser is legal; finer "
                f"is a statement the source cannot make."
            )
    return errors


def validate_seed_predicates(
    predicates: Collection[PredicateDef] | None = None,
) -> list[str]:
    """Validate every predicate in `predicates` (default: SEED_PREDICATES).
    craidd-init calls this before bootstrapping the registry — a non-empty
    result means the seed set itself is malformed and bootstrap must not
    proceed.

    THE ARGUMENT EXISTS SO THE CALLER VALIDATES WHAT IT WILL ACTUALLY WRITE.
    Until 12/09/2026 this took no argument and iterated the tuple bound into
    THIS module at import, while `craidd-init` built its INSERT rows from the
    tuple bound into ITS module. The two are the same object in practice and
    the check therefore passed — but only by coincidence of import order, and a
    caller seeding a different set would have had its rows validated against
    someone else's. That is the 26/07 lesson ("the runner must ask the module")
    in its quietest form: the runner was asking, about the wrong thing.
    """
    if predicates is None:
        predicates = SEED_PREDICATES
    errors: list[str] = []
    for pred in predicates:
        errors.extend(validate_predicate_def(pred))
    return errors


def validate_entity(
    entity_id: str,
    entity_type: str,
    visibility: str | None = None,
) -> list[str]:
    """Validate an entity's core fields (design/v0.1-schema.md §3.1, §3.4)."""
    errors: list[str] = []
    if _is_empty(entity_id):
        errors.append("entity_id is empty")
    if entity_type not in VALID_ENTITY_TYPES:
        errors.append(
            f"entity '{entity_id}': entity_type '{entity_type}' is not one "
            f"of {sorted(VALID_ENTITY_TYPES)}"
        )
    elif entity_type in ORG_SUBJECT_SHAPES and not ORG_SUBJECT_SHAPES[entity_type].match(str(entity_id or "")):
        errors.append(
            f"entity '{entity_id}': an '{entity_type}' entity_id is written "
            f"'{_SUBJECT_FORM[entity_type]}' (Q4, Llys 10/10/2026 [sig:02dd6f4c]); a bare or "
            f"mistyped code is refused"
        )
    if visibility is not None:
        if visibility not in VALID_VISIBILITIES:
            errors.append(
                f"entity '{entity_id}': visibility '{visibility}' is not one "
                f"of {sorted(VALID_VISIBILITIES)}"
            )
        if entity_type != "source":
            errors.append(
                f"entity '{entity_id}': visibility is only meaningful for "
                f"source entities (this is a '{entity_type}')"
            )
    return errors


def _validate_iso_date(value: Any) -> str | None:
    """Return an error message if `value` is not a parseable ISO date /
    datetime string, otherwise None. Accepts both date (`YYYY-MM-DD`) and
    datetime (`YYYY-MM-DDTHH:MM:SS[+TZ]`) forms — Python's fromisoformat
    handles both on 3.11+, and on earlier versions we strip a trailing 'Z'
    for compatibility with curator-supplied timestamps."""
    if not isinstance(value, str) or not value:
        return "must be a non-empty ISO-8601 date or datetime string"
    candidate = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        # date.fromisoformat would reject a datetime; try datetime first,
        # fall back to date.
        from datetime import datetime, date  # noqa: PLC0415 — lazy import
        try:
            datetime.fromisoformat(candidate)
        except ValueError:
            date.fromisoformat(candidate)
    except ValueError as exc:
        return f"is not a valid ISO-8601 date/datetime ({exc})"
    return None


def validate_qualifiers(
    qualifiers: Mapping[str, Any],
    pred: PredicateDef | None = None,
) -> list[str]:
    """Validate a claim's qualifiers against the §3.2 vocabulary plus the
    §10 item 7 additions, optionally checking predicate-required keys.

    `qualifiers` is the parsed mapping (the write path parses
    claim.qualifiers_json before calling). `pred` is optional — entity
    proposals carry qualifiers without a single owning predicate, and pass
    `pred=None` so the required-qualifier check is skipped.

    Checks applied:
      - required qualifiers from `pred.required_qualifiers` are present
        (only when `pred` is supplied);
      - every supplied qualifier key is in QUALIFIER_KEYS;
      - closed-domain values are in their domain (open-domain values are
        not rejected);
      - open-form item-7 keys with type/format expectations are checked:
        `verified_at` parses as ISO-8601; `cache_snapshot_id`,
        `field_session_id`, `co_signed_by` are non-empty strings;
      - cross-qualifier rule (design/lleolydd.md §12.A): `co_signed_by`
        requires `field_session_id` in the same qualifier set — co-sign
        is a synchronous acceptance path that needs a named session.
    """
    errors: list[str] = []
    # required qualifiers must all be present and non-empty
    if pred is not None:
        for required in pred.required_qualifiers:
            if required not in qualifiers or _is_empty(qualifiers.get(required)):
                errors.append(
                    f"predicate '{pred.name}' requires the '{required}' qualifier"
                )
    # every supplied qualifier key must be known; closed-domain values
    # must be in their domain (open-domain values are not rejected)
    for key, value in qualifiers.items():
        if key not in QUALIFIER_KEYS:
            errors.append(f"unknown qualifier key '{key}'")
            continue
        domain = CLOSED_QUALIFIER_DOMAINS.get(key)
        if domain is not None and value not in domain:
            errors.append(
                f"qualifier '{key}' value '{value}' is not one of "
                f"{sorted(domain)}"
            )
            continue
        # Open-form keys with type/format expectations.
        # ISO-8601 timestamps: verified_at (item 7), source_ran_at (Phase 2.1).
        if key in ("verified_at", "source_ran_at"):
            err = _validate_iso_date(value)
            if err is not None:
                errors.append(f"qualifier '{key}' {err}")
        # Non-empty strings: item-7 keys + federated_from (Phase 2.1) +
        # semantics_caveat (constitution 0.1.3, free text — a meaning-limit).
        elif key in (
            "cache_snapshot_id",
            "field_session_id",
            "co_signed_by",
            "federated_from",
            "semantics_caveat",
            # Constitution 0.1.6 — projection keys (open-form; ISO-8601 periods for
            # horizon/baseline are not schema-checked beyond non-empty, per the
            # source-verify discipline). uncertainty_basis is CLOSED (handled above).
            "scenario",
            "horizon",
            "baseline",
            "confidence_interval",
        ):
            if not isinstance(value, str) or _is_empty(value):
                errors.append(
                    f"qualifier '{key}' must be a non-empty string"
                )

    # Cross-qualifier rule: co_signed_by requires field_session_id.
    # Applies to claims AND to proposals (validate_entity_proposal and
    # validate_proposal both delegate here). Fires once per qualifier set
    # regardless of the iteration above.
    if "co_signed_by" in qualifiers and "field_session_id" not in qualifiers:
        errors.append(
            "qualifier 'co_signed_by' requires 'field_session_id' in the "
            "same qualifier set — co-sign requires a named session "
            "(design/lleolydd.md §12.A)"
        )

    # Cross-qualifier rule (constitution 0.1.6): a projection declares a scenario,
    # and a scenario is meaningless without the period it is FOR (horizon) and the
    # period it is measured AGAINST (baseline). Mirrors the co_signed_by shape and the
    # SCH-CLAIM-001 dependentRequired {scenario: [horizon, baseline]}. See
    # amendments/2026-08-07-SCH-CLAIM-001-projection-qualifiers.md.
    if "scenario" in qualifiers:
        for required in ("horizon", "baseline"):
            if required not in qualifiers or _is_empty(qualifiers.get(required)):
                errors.append(
                    f"qualifier 'scenario' requires '{required}' in the same "
                    f"qualifier set — a projection scenario is meaningless without "
                    f"its horizon and baseline (constitution 0.1.6, SCH-CLAIM-001)"
                )

    # Cross-qualifier rule (Phase 2.1): a federated binding requires its
    # source-of-record. A claim marked binding=federated is a read-only
    # reference to ANOTHER instance's datum (invariant 1, "reference don't
    # copy"); it is invalid unless it carries the minimal source-of-record —
    # the source instance id (`federated_from`) and the source's OWN run-UTC
    # (`source_ran_at`). Missing either is a hard error (mirrors invariants
    # 2 & 3 in the federation spec; the full stamp lives in
    # craidd/federation.py). Mirrors the co_signed_by ⇒ field_session_id
    # shape above. See design/v0.1-schema.md §10 item 8.
    if qualifiers.get("binding") == "federated":
        for required in ("federated_from", "source_ran_at"):
            if required not in qualifiers or _is_empty(qualifiers.get(required)):
                errors.append(
                    f"qualifier 'binding'='federated' requires "
                    f"'{required}' in the same qualifier set — a federated "
                    f"read must carry its source-of-record (source instance "
                    f"id + source run-UTC); reference, don't copy "
                    f"(design/v0.1-schema.md §10 item 8)"
                )
    return errors


def grain_check(
    pred: PredicateDef, subject_entity_type: str | None,
) -> tuple[list[str], tuple[str, ...]]:
    """Phase 8 tasks 8.3 / 8.4 — the CLAIM-time half of the grain rule.

    Returns `(errors, unchecked)`. A claim may be at its predicate's declared
    grain or COARSER; finer is refused. The split return is the point: this
    rule has three outcomes, not two, and the third has to be sayable.

      * REFUSED — the subject is FINER than the predicate's source supports.
      * CLEAN — equal or coarser (an aggregation), or both sides `not_spatial`.
      * UNCHECKED — the rule could not be decided for this claim, and the gate
        reports which rule that was. Two causes, both honest and both named:
        the caller could not resolve the subject's entity type (a snapshot
        builder usually cannot — the subject of a search-layer claim lives in
        the frozen spine, not in the record set). The second former reason — a
        predicate among the 143 whose grain 8.6 had not yet evidenced — ENDED
        WITH 0.2.22: none is undeclared now.

    WHY AN UNDECLARED PREDICATE IS UNCHECKED AND NOT REFUSED *HERE*, since the
    alternative was considered and measured. Between 8.5 and 8.6 every claim on
    the estate cited one of the 143, all UNDECLARED; and every snapshot builder
    reaches this contract through `validation_gate.grammar_violations`, which
    runs over EVERY record materialised into EVERY snapshot. Refusing on
    UNDECLARED would therefore have hard-stopped every build on the estate — a
    guard that stops all legitimate work is deleted by the next person, which
    is the failure 8.4 exists to prevent. Refusing would also assert something
    untrue: an undeclared predicate has not been found to conflict with the
    claim, it has not been ASSESSED. `unchecked` says that, where a refusal
    would say something else.

    TASK 8.6 LANDED IN 0.2.22 (2026-09-12, dispatch 200) AND THE RULE IS NOW
    FULLY ENFORCED. All 143 registered predicates carry an evidenced grain, the
    frozen INTERIM_UNDECLARED list is deleted, and an undeclared grain is
    refused at registration AND at import. So this branch is no longer reachable
    from the registry — it is kept as the CLAIM-time contract for a predicate
    that is somehow undeclared anyway (a hand-built `PredicateDef` in a test, a
    future regression), and the reasoning above is kept because it is why this
    path reports rather than refuses, which has not changed.
    """
    grain = pred.finest_grain
    if not isinstance(grain, Grain) or grain is Grain.UNDECLARED:
        # A malformed grain is reported by validate_predicate_def at
        # registration; here it is simply not a basis for refusing a claim.
        return [], ("finest_grain",)
    if subject_entity_type is None:
        return [], ("finest_grain",)
    try:
        subject_grain = grain_of_entity_type(subject_entity_type)
    except KeyError:
        # An invalid entity type is already reported by validate_entity /
        # applies_to; the grain rule has nothing to say about it.
        return [], ("finest_grain",)

    if grain is Grain.NOT_SPATIAL or subject_grain is Grain.NOT_SPATIAL:
        if subject_grain is grain:
            return [], ()          # not applicable, and both sides agree it is
        return [
            f"predicate '{pred.name}': finest_grain '{grain.value}' does not "
            f"admit a '{subject_grain.value}' subject (entity type "
            f"'{subject_entity_type}') — a predicate about places cannot take "
            f"a subject that is not one, or the reverse"
        ], ()

    if is_finer_than(subject_grain, grain):
        return [
            f"predicate '{pred.name}': finest_grain is '{grain.value}' but "
            f"this claim's subject is '{subject_grain.value}' grain (entity "
            f"type '{subject_entity_type}'), which is FINER — a claim may be "
            f"at its predicate's grain or coarser, never finer (phase 8 task "
            f"8.3)"
        ], ()
    return [], ()


def validate_claim(
    claim: Mapping[str, Any],
    *,
    subject_entity_type: str | None,
    predicate_registry: Mapping[str, PredicateDef] = PREDICATE_REGISTRY,
    deprecated_predicates: Collection[str] = (),
    existing_active_predicates: Collection[str] = (),
) -> list[str]:
    """Validate a single claim against the schema. Returns a list of
    error strings — an empty list means the claim is valid.

    Pure function. The caller (the Write API) supplies everything needed:

      subject_entity_type         entity_type of the claim's subject, so
                                  the predicate's applies_to can be checked.
                                  `None` means the caller genuinely cannot
                                  resolve it — a build-time snapshot gate sees
                                  claims whose subject entity lives in another
                                  layer's store — and applies_to is then the
                                  ONE check skipped. Passing None is explicit
                                  precisely so it cannot happen by accident;
                                  the gate reports the skip (see
                                  validation_gate.ValidationResult.unchecked)
      predicate_registry          name -> PredicateDef. Defaults to the
                                  seed registry; the live Write API passes
                                  the registry loaded from the DB
      deprecated_predicates       predicate names currently deprecated —
                                  new claims using one are rejected
      existing_active_predicates  predicate names that already have an
                                  active, conflicting claim on this
                                  subject, for single-cardinality checks

    `claim` is a mapping keyed by the claim-table column names
    (design/v0.1-schema.md §3.2). `claim['qualifiers']` is the parsed
    qualifiers mapping (not the raw qualifiers_json string).
    """
    errors: list[str] = []

    # --- required structural fields -------------------------------------
    if _is_empty(claim.get("subject_id")):
        errors.append("claim has no subject_id")
    if _is_empty(claim.get("source_id")):
        errors.append("claim has no source_id")
    if _is_empty(claim.get("recorded_by")):
        errors.append("claim has no recorded_by")

    confidence = claim.get("confidence")
    if confidence not in VALID_CONFIDENCES:
        errors.append(
            f"confidence '{confidence}' is not one of "
            f"{sorted(VALID_CONFIDENCES)}"
        )

    status = claim.get("status")
    if status is not None and status not in VALID_CLAIM_STATUSES:
        errors.append(
            f"status '{status}' is not one of {sorted(VALID_CLAIM_STATUSES)}"
        )

    # --- predicate resolution -------------------------------------------
    predicate_name = claim.get("predicate")
    if _is_empty(predicate_name):
        errors.append("claim has no predicate")
        return errors  # nothing further is checkable without a predicate
    pred = predicate_registry.get(predicate_name)
    if pred is None:
        errors.append(f"unknown predicate '{predicate_name}'")
        return errors  # nothing further is checkable without the definition

    if predicate_name in deprecated_predicates:
        errors.append(
            f"predicate '{predicate_name}' is deprecated; new claims using "
            f"it are rejected"
        )

    # --- applies_to ------------------------------------------------------
    # Skipped only when the caller passed None, i.e. it cannot resolve the
    # subject's entity type at all. Every other check below still runs.
    if subject_entity_type is not None and subject_entity_type not in pred.applies_to_types:
        errors.append(
            f"predicate '{predicate_name}' does not apply to entity type "
            f"'{subject_entity_type}' (applies to: "
            f"{', '.join(pred.applies_to_types)})"
        )

    # --- an organisation subject is written with its type (Q4) ----------
    if not _is_empty(claim.get("subject_id")):
        errors.extend(org_subject_errors(claim.get("subject_id"), pred.applies_to_types))

    # --- grain (phase 8 tasks 8.3 / 8.4) ---------------------------------
    grain_errors, _ = grain_check(pred, subject_entity_type)
    errors.extend(grain_errors)

    # --- value placement -------------------------------------------------
    columns = _VALUE_COLUMNS.get(pred.value_type, ())
    has_value = any(not _is_empty(claim.get(col)) for col in columns)
    if not has_value:
        if pred.value_type == "bilingual":
            errors.append(
                f"predicate '{predicate_name}' is bilingual: at least one of "
                f"value_cy / value_en must be set"
            )
        else:
            errors.append(
                f"predicate '{predicate_name}' expects a {pred.value_type} "
                f"value in {columns[0] if columns else '(unknown column)'}, "
                f"but it is empty"
            )

    # --- closed value domain (constitution 0.1.9, task 4.1) ----------------
    # For the predicates in VALUE_CHECKED_PREDICATES only (decision 7: `source_kind`). Every other
    # constraint_json stays as unenforced as before; that general gap is measured separately. The
    # domain is the PredicateDef's own constraint_json (built from the vendored $defs), never a
    # second list kept here.
    if has_value and predicate_name in VALUE_CHECKED_PREDICATES and pred.constraint_json:
        allowed = json.loads(pred.constraint_json).get("enum")
        value = claim.get("value_text")
        if allowed is not None and value not in allowed:
            errors.append(
                f"predicate '{predicate_name}' value '{value}' is not one of {allowed} "
                f"({_VALUE_CHECK_BASIS.get(predicate_name, 'closed domain')})"
            )

    # --- the shape of an NHS organisation reference (card c0944) ----------
    shape = ENTITY_REF_SHAPES.get(predicate_name)
    if has_value and shape is not None:
        ref = str(claim.get("value_entity_ref") or "")
        if not shape.match(ref):
            errors.append(
                f"predicate '{predicate_name}' value '{ref}' is not of the form "
                f"{shape.pattern} — containment points at an area, governance and "
                f"membership at an organisation, and the two are not interchangeable"
            )

    # --- qualifiers ------------------------------------------------------
    qualifiers = claim.get("qualifiers") or {}
    if not isinstance(qualifiers, Mapping):
        errors.append("claim 'qualifiers' must be a mapping")
    else:
        errors.extend(validate_qualifiers(qualifiers, pred))

    # --- cardinality -----------------------------------------------------
    if (
        pred.cardinality == "single"
        and predicate_name in existing_active_predicates
    ):
        errors.append(
            f"predicate '{predicate_name}' is single-cardinality and the "
            f"subject already has an active claim on it — supersede the "
            f"existing claim rather than adding a second"
        )

    return errors


# --- proposal validation -----------------------------------------------------
# A proposal (client/craidd_client.py format) is the looser pre-claim
# shape: it carries a single untyped `value` and may identify its subject
# by `subject_hint` rather than a resolved entity_id. validate_proposal
# checks the subset of the claim contract decidable WITHOUT the database —
# predicate registry membership and deprecation, value typing, qualifiers,
# confidence, source shape, subject identification. The checks that need
# the live store — resolving subject_hint to an entity, the predicate's
# applies_to against that entity's type, and single-cardinality conflicts
# — are deliberately deferred to craidd-review. A clean validate_proposal
# result means a proposal is well formed enough to enter the queue; it is
# never a guarantee of acceptance.

def _proposal_value_errors(value: Any, pred: PredicateDef) -> list[str]:
    """Check a proposal's untyped `value` against its predicate's
    value_type. Partial by design: it confirms the Python type is
    consistent, but does not deeply parse dates or geometry — that
    resolves when craidd-review maps the value into the typed claim
    columns."""
    vt = pred.value_type
    name = pred.name

    if vt == "bilingual":
        if not isinstance(value, Mapping):
            return [
                f"predicate '{name}' is bilingual: value must be a mapping "
                f"with 'cy' and/or 'en' keys"
            ]
        if _is_empty(value.get("cy")) and _is_empty(value.get("en")):
            return [
                f"predicate '{name}' is bilingual: at least one of 'cy' / "
                f"'en' must be set"
            ]
        return []

    if _is_empty(value):
        return [f"predicate '{name}' expects a {vt} value, but it is empty"]

    if vt == "text":
        ok = isinstance(value, str)
    elif vt == "int":
        ok = isinstance(value, int) and not isinstance(value, bool)
    elif vt == "real":
        ok = isinstance(value, (int, float)) and not isinstance(value, bool)
    elif vt in ("date", "geom", "entity_ref"):
        # date precision (precise vs value_date_text) and geometry parsing
        # resolve at review; here we only require a non-empty string.
        ok = isinstance(value, str)
    else:
        ok = False

    if not ok:
        return [
            f"predicate '{name}' expects a {vt} value, got "
            f"{type(value).__name__}"
        ]
    return []


def validate_proposal(
    proposal: Mapping[str, Any],
    *,
    predicate_registry: Mapping[str, PredicateDef] = PREDICATE_REGISTRY,
    deprecated_predicates: Collection[str] = (),
) -> list[str]:
    """Validate a proposal (the looser pre-claim format) against the
    subset of the schema contract decidable without the database. Returns
    a list of error strings — an empty list means the proposal is well
    formed enough to enter the queue.

    Pure function. `proposal` is a mapping in the client/craidd_client.py
    proposal format: submitter, subject / subject_hint, predicate, value,
    source, confidence, and an optional qualifiers mapping.

    What this does NOT check (deferred to craidd-review against the live
    store): resolution of subject_hint to a real entity, the predicate's
    applies_to against that entity's type, and single-cardinality
    conflicts with existing active claims.
    """
    errors: list[str] = []

    # --- submitter -------------------------------------------------------
    if _is_empty(proposal.get("submitter")):
        errors.append("proposal has no submitter")

    # --- bundle membership (optional) -----------------------------------
    # When a claim proposal is part of a bundle (entity-proposal-shape.md
    # §4), it carries bundle_id and may use subject_hint == "<bundle>"
    # as a deferred-subject sentinel — the bundled entity proposal hasn't
    # been accepted yet, so its entity_id doesn't exist. craidd-review
    # resolves the sentinel to the just-created entity_id at accept-time.
    bundle_id = proposal.get("bundle_id")
    if bundle_id is not None:
        if not isinstance(bundle_id, str) or not _BUNDLE_ID_RE.match(bundle_id):
            errors.append(
                f"proposal bundle_id {bundle_id!r} must match B-<YYYYMMDD>-"
                f"<HHMM>-<8-hex>"
            )

    # --- subject identification -----------------------------------------
    subject = proposal.get("subject")
    subject_hint = proposal.get("subject_hint")
    has_subject = not _is_empty(subject)
    # Bundle-member sentinel: subject_hint == "<bundle>" is valid iff
    # bundle_id is also present and validates above.
    is_bundle_sentinel = (
        isinstance(subject_hint, str) and subject_hint == "<bundle>"
        and bundle_id is not None
    )
    has_hint = (
        is_bundle_sentinel
        or (isinstance(subject_hint, Mapping) and len(subject_hint) > 0)
    )
    if (
        subject_hint is not None
        and not isinstance(subject_hint, Mapping)
        and not is_bundle_sentinel
    ):
        errors.append(
            "proposal 'subject_hint' must be a mapping (or the bundle "
            "sentinel '<bundle>' when bundle_id is present)"
        )
    if not has_subject and not has_hint:
        errors.append(
            "proposal must identify its subject — either 'subject' (an "
            "entity_id), a non-empty 'subject_hint' mapping, or "
            "subject_hint='<bundle>' alongside a valid bundle_id"
        )

    # --- confidence ------------------------------------------------------
    confidence = proposal.get("confidence")
    if confidence not in VALID_CONFIDENCES:
        errors.append(
            f"confidence '{confidence}' is not one of "
            f"{sorted(VALID_CONFIDENCES)}"
        )

    # --- source ----------------------------------------------------------
    source = proposal.get("source")
    if not isinstance(source, Mapping) or _is_empty(source.get("id")):
        errors.append(
            "proposal 'source' must be a mapping including a non-empty 'id'"
        )

    # --- predicate resolution -------------------------------------------
    predicate_name = proposal.get("predicate")
    if _is_empty(predicate_name):
        errors.append("proposal has no predicate")
        return errors  # nothing further is checkable without a predicate
    pred = predicate_registry.get(predicate_name)
    if pred is None:
        errors.append(f"unknown predicate '{predicate_name}'")
        return errors  # nothing further is checkable without the definition

    if predicate_name in deprecated_predicates:
        errors.append(
            f"predicate '{predicate_name}' is deprecated; new proposals "
            f"using it are rejected"
        )

    # --- value -----------------------------------------------------------
    errors.extend(_proposal_value_errors(proposal.get("value"), pred))

    # --- qualifiers ------------------------------------------------------
    qualifiers = proposal.get("qualifiers") or {}
    if not isinstance(qualifiers, Mapping):
        errors.append("proposal 'qualifiers' must be a mapping")
    else:
        errors.extend(validate_qualifiers(qualifiers, pred))

    return errors


# --- claim-columns -> proposal value -----------------------------------------
# A claim (design/v0.1-schema.md §3.2) carries its value spread across
# type-tagged columns (value_text, value_int, value_real, value_date,
# value_date_text, value_geom, value_cy, value_en, value_entity_ref). A
# proposal carries a single untyped `value`. value_from_claim_columns
# collapses the former into the latter — the inverse of how the Write API
# will later spread a proposal's value back across the columns. It is the
# core of the BRA -> proposal-queue adapter (design/bra-proposal-handoff.md).

_ALL_VALUE_COLUMNS: tuple[str, ...] = (
    "value_text", "value_int", "value_real", "value_date",
    "value_date_text", "value_geom", "value_cy", "value_en",
    "value_entity_ref",
)


def value_from_claim_columns(
    claim: Mapping[str, Any], pred: PredicateDef
) -> tuple[Any, list[str]]:
    """Collapse a claim's type-tagged value_* columns into the single
    `value` the proposal format carries.

    Returns (value, errors). A non-empty errors list means the columns
    were inconsistent with the predicate's value_type — nothing populated
    where a value is required, or a column for a different type populated.
    When errors is non-empty the returned value is best-effort and should
    not be trusted.

    Pure function. The caller supplies the predicate so the value_type is
    known; `claim` is a mapping keyed by claim-table column names.
    """
    errors: list[str] = []
    vt = pred.value_type

    # which columns this value_type legitimately uses
    if vt == "date":
        expected = {"value_date", "value_date_text"}
    else:
        expected = set(_VALUE_COLUMNS.get(vt, ()))

    # any value column populated outside the expected set is a mismatch
    populated = {
        col for col in _ALL_VALUE_COLUMNS if not _is_empty(claim.get(col))
    }
    stray = populated - expected
    if stray:
        errors.append(
            f"predicate '{pred.name}' is {vt}, but value column(s) "
            f"{', '.join(sorted(stray))} are populated"
        )

    # extract the value in the shape the proposal format expects
    if vt == "bilingual":
        value: dict[str, Any] = {}
        if not _is_empty(claim.get("value_cy")):
            value["cy"] = claim["value_cy"]
        if not _is_empty(claim.get("value_en")):
            value["en"] = claim["value_en"]
        if not value:
            errors.append(
                f"predicate '{pred.name}' is bilingual, but neither "
                f"value_cy nor value_en is set"
            )
        return value, errors

    if vt == "date":
        # v0.1's hybrid date: prefer the precise value_date, fall back to
        # the free-text value_date_text (date_precision lives on a qualifier).
        v = claim.get("value_date")
        if _is_empty(v):
            v = claim.get("value_date_text")
        if _is_empty(v):
            errors.append(
                f"predicate '{pred.name}' is date, but neither value_date "
                f"nor value_date_text is set"
            )
            return None, errors
        return v, errors

    columns = _VALUE_COLUMNS.get(vt, ())
    column = columns[0] if columns else None
    v = claim.get(column) if column else None
    if _is_empty(v):
        errors.append(
            f"predicate '{pred.name}' expects a {vt} value in "
            f"{column or '(unknown column)'}, but it is empty"
        )
        return None, errors
    return v, errors


# --- entity_proposal validation ------------------------------------------------
# The entity_proposal shape (design/entity-proposal-shape.md) is a second
# proposal type alongside claim proposals. It carries an entity-creation
# request rather than a single new claim; craidd-review composes it with
# bundled claim proposals (same bundle_id) on acceptance.
#
# validate_entity_proposal is the schema-layer pure-function counterpart
# of validate_proposal — it checks everything decidable without the live
# store. Collision detection (external_refs against existing entities),
# bundle-member consistency, and curator-identity checks are deferred to
# craidd-review.
#
# _EP_ID_RE and _BUNDLE_ID_RE are defined at module scope above (next to
# the other validation-layer constants) so validate_proposal can also use
# _BUNDLE_ID_RE for bundle-member claim proposals.

# Per-scheme value-shape sanity checks for external_refs. Strictly cheap
# pattern matches — not real-world validity. UPRN is 12 digits per OS;
# TOID is 'osgb' + digits; Cadw / BLB / NHLE / osm-id are numeric strings.
_EXTERNAL_REF_PATTERNS: dict[str, "re.Pattern[str]"] = {
    "uprn": re.compile(r"^\d{12}$"),
    "toid": re.compile(r"^osgb\d+$"),
    "cadw": re.compile(r"^\d+$"),
    "blb": re.compile(r"^\d+$"),
    "nhle": re.compile(r"^\d+$"),
    "osm-id": re.compile(r"^\d+$"),
}


def _check_name_entry(idx: int, entry: Any) -> list[str]:
    """Validate one entry in entity.names. Returns a list of error strings
    prefixed with the entry's index."""
    errors: list[str] = []
    prefix = f"entity.names[{idx}]"
    if not isinstance(entry, Mapping):
        return [f"{prefix} must be a mapping"]
    language = entry.get("language")
    if language not in ("cy", "en"):
        errors.append(
            f"{prefix}: language must be 'cy' or 'en', got {language!r}"
        )
    from .qualifiers import NAME_TYPES  # local import to avoid cycle hazard
    name_type = entry.get("name_type")
    if name_type not in NAME_TYPES:
        errors.append(
            f"{prefix}: name_type {name_type!r} is not one of "
            f"{sorted(NAME_TYPES)}"
        )
    value = entry.get("value")
    if not isinstance(value, str) or _is_empty(value):
        errors.append(f"{prefix}: value must be a non-empty string")
    return errors


def _check_external_ref(
    idx: int,
    ref: Any,
    schemes: Collection[str],
) -> list[str]:
    """Validate one entry in entity.external_refs."""
    errors: list[str] = []
    prefix = f"entity.external_refs[{idx}]"
    if not isinstance(ref, Mapping):
        return [f"{prefix} must be a mapping"]
    scheme = ref.get("scheme")
    value = ref.get("value")
    if scheme not in schemes:
        errors.append(
            f"{prefix}: scheme {scheme!r} is not one of {sorted(schemes)}"
        )
        return errors
    if not isinstance(value, str) or _is_empty(value):
        errors.append(f"{prefix}: value must be a non-empty string")
        return errors
    pattern = _EXTERNAL_REF_PATTERNS.get(scheme)
    if pattern is not None and not pattern.match(value):
        errors.append(
            f"{prefix}: value {value!r} is not well-formed for scheme "
            f"{scheme!r}"
        )
    return errors


def validate_entity_proposal(
    proposal: Mapping[str, Any],
    *,
    entity_types: Collection[str] = VALID_ENTITY_TYPES,
    known_external_ref_schemes: Collection[str] = KNOWN_EXTERNAL_REF_SCHEMES,
) -> list[str]:
    """Validate an entity_proposal (the new proposal shape introduced by
    design/entity-proposal-shape.md). Returns a list of error strings —
    an empty list means the proposal is well formed enough to enter the
    queue.

    Pure function. The caller (the Write API, or
    client.craidd_client.propose_entity) supplies everything decidable
    without the DB:

      entity_types                permitted entity_type values. Defaults
                                  to the v0.1 nine.
      known_external_ref_schemes  the allow-list of identifier schemes
                                  for entity.external_refs (uprn, toid,
                                  cadw, blb, nhle, osm-id at v0.1).

    `proposal` is a mapping matching the file shape in
    entity-proposal-shape.md §3 — proposal_type, proposal_id,
    submitted_at, submitter, optional bundle_id / field_session_id,
    entity{entity_type, names[], optional address_text / external_refs[]},
    source, confidence, optional qualifiers, optional bilingual note.

    What this does NOT check (deferred to craidd-review):
      - whether the entity already exists (external_ref collision);
      - whether bundled claim proposals are consistent with the EP;
      - whether the submitter is a known curator;
      - whether `field_session_id` references a real open session.

    The cross-qualifier rule (co_signed_by ⇒ field_session_id) is
    delegated to validate_qualifiers and so applies here too.
    """
    errors: list[str] = []

    # --- proposal_type literal ------------------------------------------
    proposal_type = proposal.get("proposal_type")
    if proposal_type != "entity":
        errors.append(
            f"proposal_type must be 'entity', got {proposal_type!r}"
        )

    # --- proposal_id -----------------------------------------------------
    proposal_id = proposal.get("proposal_id")
    if not isinstance(proposal_id, str) or not _EP_ID_RE.match(proposal_id):
        errors.append(
            f"proposal_id {proposal_id!r} must match EP-<YYYYMMDD>-<HHMM>-"
            f"<8-hex>"
        )

    # --- submitted_at ----------------------------------------------------
    err = _validate_iso_date(proposal.get("submitted_at"))
    if err is not None:
        errors.append(f"submitted_at {err}")

    # --- submitter -------------------------------------------------------
    if _is_empty(proposal.get("submitter")):
        errors.append("submitter must be a non-empty string")

    # --- bundle_id / field_session_id (both optional) -------------------
    bundle_id = proposal.get("bundle_id")
    if bundle_id is not None:
        if not isinstance(bundle_id, str) or not _BUNDLE_ID_RE.match(bundle_id):
            errors.append(
                f"bundle_id {bundle_id!r} must match B-<YYYYMMDD>-<HHMM>-"
                f"<8-hex>"
            )
    field_session_id = proposal.get("field_session_id")
    if field_session_id is not None:
        if not isinstance(field_session_id, str) or _is_empty(field_session_id):
            errors.append("field_session_id must be a non-empty string")

    # --- entity block ----------------------------------------------------
    entity = proposal.get("entity")
    if not isinstance(entity, Mapping):
        errors.append("entity must be a mapping")
        # Without an entity block there's nothing more to check.
        return _finalise_entity_proposal_errors(errors, proposal)

    entity_type = entity.get("entity_type")
    if entity_type not in entity_types:
        errors.append(
            f"entity.entity_type {entity_type!r} is not one of "
            f"{sorted(entity_types)}"
        )

    # names: non-empty list, each entry well formed.
    names = entity.get("names")
    if not isinstance(names, list) or len(names) == 0:
        errors.append("entity.names must be a non-empty list")
    else:
        for i, entry in enumerate(names):
            errors.extend(_check_name_entry(i, entry))

    # address_text optional, must be a string if present.
    address_text = entity.get("address_text")
    if address_text is not None and not isinstance(address_text, str):
        errors.append("entity.address_text must be a string when present")

    # external_refs optional; if present, must be a list with valid entries.
    external_refs = entity.get("external_refs")
    if external_refs is not None:
        if not isinstance(external_refs, list):
            errors.append("entity.external_refs must be a list when present")
        else:
            for i, ref in enumerate(external_refs):
                errors.extend(
                    _check_external_ref(i, ref, known_external_ref_schemes)
                )

    # --- source: same minimal shape as claim proposals ------------------
    source = proposal.get("source")
    if not isinstance(source, Mapping) or _is_empty(source.get("source_id")):
        # Accept both 'source_id' (entity-proposal-shape.md §3 example) and
        # 'id' (claim proposals' convention) for forward-compatibility.
        if not isinstance(source, Mapping) or _is_empty(source.get("id")):
            errors.append(
                "source must be a mapping with a non-empty 'source_id' "
                "(or 'id')"
            )

    # --- confidence ------------------------------------------------------
    confidence = proposal.get("confidence")
    if confidence not in VALID_CONFIDENCES:
        errors.append(
            f"confidence {confidence!r} is not one of "
            f"{sorted(VALID_CONFIDENCES)}"
        )

    # --- note (optional, bilingual mapping) ------------------------------
    note = proposal.get("note")
    if note is not None:
        if not isinstance(note, Mapping):
            errors.append("note must be a mapping with cy and/or en keys")
        else:
            for lang in ("cy", "en"):
                if lang in note and not isinstance(note[lang], str):
                    errors.append(f"note.{lang} must be a string")

    # --- qualifiers (optional) ------------------------------------------
    qualifiers = proposal.get("qualifiers")
    if qualifiers is not None:
        if not isinstance(qualifiers, Mapping):
            errors.append("qualifiers must be a mapping when present")
        else:
            errors.extend(validate_qualifiers(qualifiers, pred=None))

    return errors


def _finalise_entity_proposal_errors(
    errors: list[str], proposal: Mapping[str, Any]
) -> list[str]:
    """Helper for the early-return path when entity block is missing.
    Still applies the qualifier and confidence checks that don't depend
    on the entity block."""
    confidence = proposal.get("confidence")
    if confidence not in VALID_CONFIDENCES:
        errors.append(
            f"confidence {confidence!r} is not one of "
            f"{sorted(VALID_CONFIDENCES)}"
        )
    qualifiers = proposal.get("qualifiers")
    if isinstance(qualifiers, Mapping):
        errors.extend(validate_qualifiers(qualifiers, pred=None))
    return errors
