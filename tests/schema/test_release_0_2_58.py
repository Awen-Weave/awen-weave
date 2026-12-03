"""awen-weave 0.2.58: constitution 0.1.13 in the grammar, and the Lludd pair's three predicates on `nhs_org` (card c3214).

Huw ruled as Llys on 01/12/2026, on DRAFT-constitution-increment-epc-keys-and-nhs-org-issue-2-2026-11.md (a86eccdd):
  (a) [sig:3dd0d988] SCH-CLAIM-001 admits the nine EPC qualifier keys, with one added sentence (the release sets no
      date format until the store sample is read and, if it shows a time, until he has answered);
  (b) [sig:4252717c] SCH-USECASE-001 gains field_selection and actor_kind (schema only; nothing here validates them);
  (c) [sig:002cb888] org_name_en, premises_address and org_operational_status on `nhs_org`, in place of widening
      ods_code, name_en, address and operational_status, which the grain rule refuses.

These tests hold the grammar's half:
  * QUALIFIER_KEYS is 0.1.12's 24 plus the nine, and equals the vendored SCH-CLAIM-001 key set;
  * each of the nine is ACCEPTED on a claim, with its integer, boolean or string value, one test per key. As drafted,
    the grammar adds no type or format check for them (the schema holds those), so these tests also record that a
    wrong-typed value is not refused HERE;
  * tenure and transaction type stay unknown keys;
  * the three new predicates exist exactly as ruled, validate on `nhs_org` subjects only, and the tally is 300;
  * the four place predicates are unchanged.

THE PIN IS VERSION-BOUND and retires at the next constitution release. Until v0.1.13 is tagged the vendored copy is
the head of awen-constitution#8, NOT a tag; PINNED.json says so, and it is re-vendored from the tag before release.
"""
from __future__ import annotations

import json
import tomllib
from pathlib import Path

import pytest

from craidd import CONSTITUTION_TAG, CONSTITUTION_VERSION
from craidd.constitution_vendor import __file__ as _vendor_init
from craidd.schema.grain import Grain
from craidd.schema.predicates import PREDICATE_REGISTRY, SEED_PREDICATES
from craidd.schema.qualifiers import CLOSED_QUALIFIER_DOMAINS, QUALIFIER_KEYS
from craidd.schema.validation import validate_claim, validate_qualifiers, validate_seed_predicates

VENDOR = Path(_vendor_init).parent
KEYS_0_1_12 = {
    "dialect", "name_type", "floor_scope", "date_precision", "verification_method", "temporal_status",
    "geometry_basis", "binding", "verified_at", "cache_snapshot_id", "field_session_id", "co_signed_by",
    "federated_from", "source_ran_at", "semantics_caveat", "travel_mode", "scenario", "horizon", "baseline",
    "confidence_interval", "uncertainty_basis", "resolved_toid", "spatial_status", "vertical_datum",
}
# stand-in values only: nothing here is read from a store
NINE = {
    "certificate_number": "0000-0000-0000-0000-0000",
    "epc_certificates_for_uprn": 3,
    "inspection_date": "2019-05-01",
    "lodgement_date": "2019-05-03",
    "sequence": 2,
    "certificates_for_uprn": 3,
    "latest": True,
    "inspection_year": "2019",
    "lodgement_year": "2019",
}
EPC = dict(source_id="src:epc-test", recorded_by="test", confidence="high", subject_id="building:100000000000",
           predicate="current_energy_rating", value_text="C")
ORG = dict(source_id="src:lludd-test", recorded_by="lludd", confidence="high")


# ── the release pin (version-bound: retires at the next constitution release) ───────────────────
def test_the_package_pins_constitution_0_1_13_and_is_0_2_58():
    assert (CONSTITUTION_VERSION, CONSTITUTION_TAG) == ("0.1.13", "v0.1.13")
    meta = tomllib.loads((Path(__file__).resolve().parents[2] / "pyproject.toml").read_text())
    assert meta["project"]["version"] == "0.2.58"


def test_the_vendored_copy_names_what_it_was_taken_from():
    pinned = json.loads((VENDOR / "PINNED.json").read_text())
    assert pinned["tag"] == "v0.1.13" and pinned["commit"] == "e6cfc45606945400def527064322f879da1587ee"
    assert (VENDOR / "VERSION").read_text().strip() == "0.1.13"
    assert "NOT A TAG" not in pinned["vendored_from"] and "git archive v0.1.13" in pinned["vendored_from"]


# ── (a) the nine keys ────────────────────────────────────────────────────────────────────────────
def test_qualifier_keys_are_0_1_12s_24_plus_the_nine():
    assert set(QUALIFIER_KEYS) == KEYS_0_1_12 | set(NINE)
    assert len(QUALIFIER_KEYS) == 33 and len(CLOSED_QUALIFIER_DOMAINS) == 10
    assert not set(NINE) & set(CLOSED_QUALIFIER_DOMAINS)


def test_qualifier_keys_equal_the_vendored_schema():
    q = json.loads((VENDOR / "schema" / "claim.schema.json").read_text())["$defs"]["qualifiers"]
    assert set(q["properties"]) == set(QUALIFIER_KEYS)
    types = {k: q["properties"][k]["type"] for k in NINE}
    assert types == {k: {bool: "boolean", int: "integer", str: "string"}[type(v)] for k, v in NINE.items()}


@pytest.mark.parametrize("key", list(NINE))
def test_each_key_is_accepted_on_a_claim(key):
    assert validate_qualifiers({key: NINE[key]}) == []
    assert validate_claim({**EPC, "qualifiers": {key: NINE[key]}}, subject_entity_type="building") == []


def test_all_nine_together_as_the_layers_write_them():
    assert validate_claim({**EPC, "qualifiers": dict(NINE)}, subject_entity_type="building") == []


def test_the_grammar_adds_no_type_check_for_the_nine():
    """As drafted: the grammar checks that the key is known; SCH-CLAIM-001 holds the types. The grammar's key check
    does not refuse a date with a time; SCH-CLAIM-001's YYYY-MM-DD pattern (v0.1.13, the store sample of 01/12/2026)
    does, through SchemaValidator: see test_schema_validator_refuses_a_timed_current_date."""
    for key, value in (("latest", 1), ("sequence", "2"), ("inspection_date", "2019-05-03 10:11:12")):
        assert validate_qualifiers({key: value}) == [], key


def test_schema_validator_refuses_a_timed_current_date():
    """SCH-CLAIM-001 at v0.1.13 holds inspection_date and lodgement_date to YYYY-MM-DD. Two claims differing only in
    that qualifier: the timed one carries one more violation, and it names the key."""
    from craidd.validation_gate import SchemaValidator
    gate = SchemaValidator(subject_entity_type="building")
    for key in ("inspection_date", "lodgement_date"):
        day = gate.validate("claim", {**EPC, "qualifiers": {"binding": "asserted", key: "2019-05-03"}}).violations
        timed = gate.validate("claim", {**EPC, "qualifiers": {"binding": "asserted", key: "2019-05-03 10:11:12"}}).violations
        extra = sorted(set(timed) - set(day))
        assert len(extra) == 1 and key in extra[0], (key, extra)


@pytest.mark.parametrize("key", ["tenure", "tenure_type", "transaction_type"])
def test_tenure_and_transaction_type_stay_refused(key):
    assert any("unknown qualifier key" in e for e in validate_qualifiers({key: "x"}))


# ── (c) the three predicates on nhs_org ──────────────────────────────────────────────────────────
@pytest.mark.parametrize("name,vt,card,req", [
    ("org_name_en", "text", "multi", ("name_type",)),
    ("premises_address", "bilingual", "single", ()),
    ("org_operational_status", "text", "single", ()),
])
def test_the_three_are_as_ruled(name, vt, card, req):
    p = PREDICATE_REGISTRY[name]
    assert (p.value_type, p.cardinality, p.applies_to_types, p.finest_grain, p.required_qualifiers) == (
        vt, card, ("nhs_org",), Grain.NOT_SPATIAL, req)


def test_they_validate_on_an_nhs_org_subject():
    s = "nhs_org:W00005"
    ok = lambda pred, q=None, **v: validate_claim({**ORG, "subject_id": s, "predicate": pred, "qualifiers": q or {}, **v},
                                                 subject_entity_type="nhs_org")
    assert ok("org_name_en", {"name_type": "listed_register"}, value_text="A PRACTICE") == []
    assert ok("org_name_en", value_text="A PRACTICE"), "name_type is required"
    assert ok("premises_address", value_en="1 A Street, A Town") == []
    assert ok("org_operational_status", value_text="Active") == []


def test_they_refuse_a_building_subject():
    c = {**ORG, "subject_id": "building:100000000000", "predicate": "org_operational_status", "qualifiers": {},
         "value_text": "Active"}
    assert validate_claim(c, subject_entity_type="building")


def test_the_four_place_predicates_are_unchanged():
    for name in ("ods_code", "name_en", "address", "operational_status"):
        p = PREDICATE_REGISTRY[name]
        assert p.applies_to_types == ("building",) and p.finest_grain == Grain.PROPERTY, name


def test_the_tally_is_300_and_the_seed_is_well_formed():
    assert len(PREDICATE_REGISTRY) == len(SEED_PREDICATES) == 300
    assert validate_seed_predicates() == []
