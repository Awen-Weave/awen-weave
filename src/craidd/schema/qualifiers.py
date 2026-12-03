"""
Qualifier vocabulary — claim-level metadata. Source: design/v0.1-schema.md §3.2
plus the Lleolydd-driven additions in §10 item 7 (landed 2026-05-16).

Qualifiers describe a claim (its dialect, its applicable floor, its date
precision, its name type, its verification provenance, its temporal status)
without warranting separate provenance. They travel with the claim in the
claim.qualifiers_json column.

Two existing domains are CLOSED — a value outside the set is a validation
error (name_type, date_precision). Two existing domains are OPEN with known
values — the listed values are recognised but a value outside is permitted
(dialect accepts any ISO language code; floor_scope accepts free text).

§10 item 7 additions (2026-05-16):
- `verification_method`, `temporal_status`, `geometry_basis` — three new
  CLOSED domains supporting Lleolydd's UPRN-verification flow.
- `verified_at`, `cache_snapshot_id`, `field_session_id`, `co_signed_by` —
  four new OPEN-form keys recognised as valid qualifier names; their
  values get type/format checks in validation.py rather than enum checks.
- Cross-qualifier rule (enforced in validation.py): `co_signed_by` must
  be accompanied by `field_session_id`. Co-sign requires a named session.

Phase 2.1 additions (2026-07-03) — the `federated` binding:
- `binding` — a new CLOSED domain (BINDINGS) recording *how* a claim's
  value was derived: asserted / measured / curated / derived / federated.
  Follows the §10 item 7 precedent exactly (closed-domain qualifier +
  validation + a cross-qualifier rule). No default — binding is explicit.
- `federated_from`, `source_ran_at` — two new OPEN-form keys carrying the
  minimal source-of-record for a federated read (the source instance id
  and the source's OWN run-UTC). Structured, not free text: `source_ran_at`
  parses as ISO-8601 in validation.py; `federated_from` is a non-empty
  string. The FULL federation stamp (repo, paths, counts, licence, …)
  lives in craidd/federation.py and is what Prawf logs — these two keys
  are only the fail-loud gate on the claim itself.
- Cross-qualifier rule (enforced in validation.py): a claim with
  `binding == "federated"` MUST carry both `federated_from` and
  `source_ran_at` (mirrors `co_signed_by` ⇒ `field_session_id`).
  See design/v0.1-schema.md §10 item 8 and craidd/federation.py.

Constitution 0.1.3 addition (2026-07-11) — provenance-with-semantics:
- `semantics_caveat` — a new OPEN-form key: a stated limit on what a claim's
  value MEANS, so meaning travels with the datum and cannot be silently
  over-claimed downstream. Free text, non-empty string (validation.py mirrors
  cache_snapshot_id, not the ISO keys). Advisory cross-rule (SHOULD, not
  enforced): SHOULD accompany binding ∈ {derived, federated} where a
  meaning-limit exists. Amendment: awen-constitution
  amendments/2026-07-11-SCH-CLAIM-001-semantics-caveat.md (SCH-CLAIM-001 14→15).
"""
from __future__ import annotations

# The qualifier keys that exist at all in v0.1.
# 4 original + 7 added by §10 item 7 + 3 added by Phase 2.1 + 1 added by
# constitution 0.1.3 + 1 (travel_mode) 0.1.4 + 5 projection keys 0.1.6 + 2 spatial-membership keys 0.1.7 + 1 (vertical_datum) 0.1.8 = 24 total.
QUALIFIER_KEYS: frozenset[str] = frozenset(
    {
        # Original v0.1 vocabulary.
        "dialect",
        "name_type",
        "floor_scope",
        "date_precision",
        # §10 item 7 — closed-domain additions.
        "verification_method",
        "temporal_status",
        "geometry_basis",
        # §10 item 7 — open-form additions (string-shaped, no closed enum).
        "verified_at",
        "cache_snapshot_id",
        "field_session_id",
        "co_signed_by",
        # Phase 2.1 — the federated binding.
        "binding",              # CLOSED domain (BINDINGS).
        "federated_from",       # open-form: source instance id.
        "source_ran_at",        # open-form: source's OWN run-UTC (ISO-8601).
        # Constitution 0.1.3 — provenance-with-semantics.
        "semantics_caveat",     # open-form: a stated limit on the value's meaning.
        # Constitution 0.1.4 — reachability. CLOSED domain (TRAVEL_MODES).
        "travel_mode",
        # Constitution 0.1.6 — climate PROJECTIONS (NWC-FEEDBACK-001). 4 open-form +
        # uncertainty_basis CLOSED. A projected value is meaningless without scenario/
        # horizon/baseline; claim `confidence` is editorial, so uncertainty is stated
        # statistically here. Cross-rule (validation.py): scenario => horizon + baseline.
        "scenario",             # open-form: IPCC RCP/SSP pathway, verbatim.
        "horizon",              # open-form: ISO-8601 period the projection is FOR.
        "baseline",             # open-form: ISO-8601 reference period measured AGAINST.
        "confidence_interval",  # open-form: statistical spread (distinct from editorial confidence).
        "uncertainty_basis",    # CLOSED domain (UNCERTAINTY_BASES).
        # Constitution 0.1.7 — spatial-membership provenance (confidence/provenance model).
        "resolved_toid",        # open-form: the OGL OS TOID a property resolves to.
        "spatial_status",       # CLOSED domain (SPATIAL_STATUSES).
        # Constitution 0.1.8 — the vertical reference of a height/level reading. CLOSED
        # (VERTICAL_DATUMS); required on tide_level + water_level (predicates.py).
        "vertical_datum",
        # Constitution 0.1.13 — the nine keys the two energy-certificate layers write (Huw as Llys,
        # 01/12/2026 [sig:3dd0d988], card c3214). The FIRST integer and boolean qualifiers. This
        # module checks only that each key is known: no type or format check is added for them here,
        # as drafted ("integer and boolean values pass once the keys are listed"). SCH-CLAIM-001 holds
        # their types and limits. The two current dates are held to YYYY-MM-DD by SCH-CLAIM-001 (the store sample of 01/12/2026).
        "certificate_number",          # open-form string: the register's certificate id (epc-domestic).
        "epc_certificates_for_uprn",   # integer >= 1: certificates for the UPRN (epc-domestic).
        "inspection_date",             # string, held to YYYY-MM-DD by SCH-CLAIM-001 (the store sample of 01/12/2026) (epc-domestic).
        "lodgement_date",              # string, held to YYYY-MM-DD by SCH-CLAIM-001 (the store sample of 01/12/2026) (epc-domestic).
        "sequence",                    # integer >= 1: place in the UPRN's history (epc-domestic-history).
        "certificates_for_uprn",       # integer >= 1: the same count, the history's name (epc-domestic-history).
        "latest",                      # boolean: the history certificate served as current (epc-domestic-history).
        "inspection_year",             # four digits (epc-domestic-history).
        "lodgement_year",              # four digits (epc-domestic-history).
    }
)

# --- uncertainty_basis: CLOSED domain (constitution 0.1.6, SCH-CLAIM-001) ---
# How a projected/estimated value's uncertainty was established. Anchor: OGC UncertML /
# statistical convention. `observed` marks a measured (non-projected) reading — so
# scenario/horizon/baseline are then legitimately absent; the same key separates observation
# from projection without a second predicate (fork (c), Llys 07/08/2026).
UNCERTAINTY_BASES: frozenset[str] = frozenset(
    {"ensemble", "single-model", "expert-judgement", "observed"}
)

# --- spatial_status: CLOSED domain (constitution 0.1.7, SCH-CLAIM-001) ---
# The result of a spatial-membership test of a property against an area boundary (the rung-1
# OS OpenMap Local footprint-snap). `boundary-adjacent` = the footprint straddles / is within the
# margin of the boundary — membership is NOT asserted in or out; paired with editorial `confidence`
# (within→high, boundary-adjacent→low). `resolved_toid` is open-form (an OGL identifier, not a domain).
SPATIAL_STATUSES: frozenset[str] = frozenset({"within", "boundary-adjacent", "outside"})

# --- vertical_datum: CLOSED domain (constitution 0.1.8, SCH-CLAIM-001) ---
# The vertical reference a height/level value is measured from, declared from the publisher's own
# unit or statement, never inferred (Llys 26/09/2026 [sig:c8426dc4], Option C). A river level and a
# tide level measured against different zeros must not be comparable by accident, so the datum
# travels with the claim — the travel_mode discipline. REQUIRED on `tide_level` and `water_level`
# (their `required_qualifiers`); enforced here in awen-weave, not by the constitution schema.
#   ordnance-datum-newlyn — EPSG:5701, EA/NRW mAOD
#   chart-datum           — the local port's Chart Datum, EA mACD
#   local-stage-datum     — the gauge's own zero, EA mASD
#   unstated              — the publisher states no datum (EA bare `m`, `---`); ONLY from those
#                           units, via the table in vertical_datum.py — never typed by a seat.
VERTICAL_DATUMS: frozenset[str] = frozenset(
    {"ordnance-datum-newlyn", "chart-datum", "local-stage-datum", "unstated"}
)

# --- travel_mode: CLOSED domain (constitution 0.1.4, SCH-CLAIM-001) ---
# The travel profile a routing-derived claim was computed under. Required on the reachability
# predicates: a duration or distance is meaningless without its mode, so the mode travels with
# the claim rather than being encoded in the predicate name — three predicates cover
# reachability instead of nine, and a future mode costs nothing.
#
# `transit` is deliberately ABSENT until GTFS feeds exist. An unavailable mode must be rejected,
# never silently served as a driving time: that error is invisible to the consumer.
TRAVEL_MODES: frozenset[str] = frozenset({"auto", "pedestrian", "bicycle"})

# --- dialect: OPEN domain. Default for Dolgellau is north-Wales register. ---
DEFAULT_DIALECT = "cy-GB-north"
KNOWN_DIALECTS: frozenset[str] = frozenset(
    {"cy-GB-north", "cy-GB-south", "cy-GB-mid", "cy-GB"}
)

# --- name_type: CLOSED domain. Required on every name_cy / name_en claim. ---
NAME_TYPES: frozenset[str] = frozenset(
    {"current_local", "listed_register", "historic", "vernacular"}
)

# --- floor_scope: OPEN domain. Used on tenancy and event claims. ---
KNOWN_FLOOR_SCOPES: frozenset[str] = frozenset(
    {"whole", "ground", "first", "upper", "attic", "basement"}
)

# --- date_precision: CLOSED domain. Used on claims carrying a value_date. ---
DATE_PRECISIONS: frozenset[str] = frozenset(
    {"exact", "year", "decade", "century", "range"}
)

# --- verification_method: CLOSED domain. v0.1-schema.md §10 item 7.3. -------
# Records *how* the curator reached a verification decision, on geometry,
# verified_building_toid, and location_verification_status claims.
# `sensor-measured` (constitution 0.1.8, dispatch 381): a reading taken by a physical sensor,
# carried with `binding=measured`; the witnessing reuses field_session_id / co_signed_by /
# verified_at / evidence_uri. It does NOT cover an inferred output (a classifier result whose
# evidence was discarded) — that class is an open constitutional question.
VERIFICATION_METHODS: frozenset[str] = frozenset(
    {"on-site", "aerial", "local-knowledge", "documentary", "desk-derived", "sensor-measured"}
)

# --- temporal_status: CLOSED domain. v0.1-schema.md §10 item 7.4. -----------
# Lets one drag-to-place primitive serve both curator-correcting-existing-UPRN
# (existing) and energy-modeller-placing-future-PV (proposed) without changing
# the underlying claim shape.
TEMPORAL_STATUSES: frozenset[str] = frozenset(
    {"existing", "proposed", "historic", "removed"}
)
DEFAULT_TEMPORAL_STATUS = "existing"

# --- geometry_basis: CLOSED domain. v0.1-schema.md §10 item 7.2. ------------
# v0.1 item 7 introduces this enum (no pre-existing values in the code as of
# 2026-05-16 — zero usage in src/, tests/, seed/). Existing geometry claims
# with no geometry_basis qualifier remain valid; the qualifier is optional.
GEOMETRY_BASES: frozenset[str] = frozenset(
    {
        "os-open-uprn-original",        # original OS Open UPRN coordinate
        "auto-snapped-to-toid",         # snapped to unique TOID centroid
        "curator-placed",               # drag-to-place from scratch
        "curator-confirmed-original",   # original confirmed, no change
        "field-placed-witnessed",       # device placed in the field, placement witnessed
                                        # on site (constitution 0.1.8, dispatch 417)
    }
)

# --- binding: CLOSED domain. Phase 2.1 (2026-07-03), v0.1-schema.md §10 item 8.
# Records HOW a claim's value was derived. The provenance-derivation axis,
# distinct from confidence (how sure) and verification_method (how a curator
# decided). No DEFAULT_BINDING — a binding, when carried, is always explicit;
# claims may omit `binding` entirely (it is not a required qualifier), but a
# stated binding must be in this set.
#   asserted  — stated by a source (a source entity says so).
#   measured  — an instrument / open-data reading.
#   curated   — a human decided it.
#   derived   — computed from other claims on this instance.
#   federated — referenced read-only from ANOTHER Awen instance (never copied).
#               Requires source-of-record provenance — see the cross-rule in
#               validation.py and the stamp in craidd/federation.py.
BINDINGS: frozenset[str] = frozenset(
    {"asserted", "measured", "curated", "derived", "federated"}
)

# Closed domains: a qualifier value here MUST be in the set.
# Order: original v0.1 entries first, then §10 item 7 additions, then Phase 2.1.
CLOSED_QUALIFIER_DOMAINS: dict[str, frozenset[str]] = {
    "name_type": NAME_TYPES,
    "date_precision": DATE_PRECISIONS,
    "verification_method": VERIFICATION_METHODS,
    "temporal_status": TEMPORAL_STATUSES,
    "geometry_basis": GEOMETRY_BASES,
    "binding": BINDINGS,
    "travel_mode": TRAVEL_MODES,
    "uncertainty_basis": UNCERTAINTY_BASES,
    "spatial_status": SPATIAL_STATUSES,
    "vertical_datum": VERTICAL_DATUMS,
}

# Open domains: the listed values are recognised, but a value outside the
# set is permitted (validation may warn, but does not reject).
OPEN_QUALIFIER_DOMAINS: dict[str, frozenset[str]] = {
    "dialect": KNOWN_DIALECTS,
    "floor_scope": KNOWN_FLOOR_SCOPES,
}
