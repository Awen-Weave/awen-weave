"""awen-weave 0.2.60: `in_flood_zone_wales`, the flood zone a property in Wales lies in (card c4762).

Huw ruled as Llys on 27/12/2026 (the coordinator's record 2026-12-27T17:35:48Z
[sig:3730ee03]): the grammar has a second word,
in_flood_zone_wales, for the flood zone a property in Wales lies in, leaving in_flood_zone for England alone. The word
is that record's field `the_word`, as the Sail seat proposed it in 'c4734 DONE, item 2' (2026-12-27T16:24:33Z
[sig:c05c6e0e]). It changes what the word accepted on 04/10/2026 [sig:a40a1dcd] foresaw ("Welsh zones to be added").

These tests hold the ruling:
  * the word is on building and site, text, one value per property, with exactly three values;
  * the values are checked when a record is made: any other value, FZ1 and "unknown" among them, is refused;
  * its meaning is the seat's words, whole; the higher zone where zones overlap; no record where it could not be
    looked up, never "outside";
  * each of the two words has a FALSE_FRIENDS entry saying it is not the other;
  * in_flood_zone no longer foresees Welsh zones, and nothing else about it moves;
  * the Welsh description is pending for the tutor;
  * no constitution move; the tally is 302.

THE VERSION PIN IS VERSION-BOUND and retires at the next release.
"""
from __future__ import annotations

import json
import tomllib
from pathlib import Path

import pytest

from craidd import CONSTITUTION_TAG, CONSTITUTION_VERSION
from craidd.schema.grain import Grain
from craidd.schema.predicates import CY_PENDING, FALSE_FRIENDS, PREDICATE_REGISTRY, SEED_PREDICATES
from craidd.schema.validation import VALUE_CHECKED_PREDICATES, validate_claim, validate_seed_predicates

WALES, ENGLAND = "in_flood_zone_wales", "in_flood_zone"
VALUES = ["FZ2", "FZ3", "outside_FZ2_FZ3"]
# field the_word.meaning of the ruling's record, word for word
MEANING = (
    "The zone of Natural Resources Wales's Flood Map for Planning, rivers and sea, that the property's recorded point "
    "lies in: with an allowance for climate change over the next century, and no flood defences assumed. For planning; "
    "not the flood risk of the house. Not comparable with in_flood_zone, which is England's and shows the risk today")
BASE = dict(subject_id="x", source_id="src:test", recorded_by="test", confidence="high")
RAN = {"source_ran_at": "2026-12-27T00:00:00Z"}


def _errors(value, predicate=WALES, etype="building", qualifiers=RAN):
    claim = {**BASE, "predicate": predicate, "qualifiers": qualifiers, "value_text": value}
    return validate_claim(claim, subject_entity_type=etype)


# ── the release pin (version-bound: retires at the next release) ─────────────────────────────────
def test_the_package_is_0_2_60_on_constitution_0_1_13():
    assert (CONSTITUTION_VERSION, CONSTITUTION_TAG) == ("0.1.13", "v0.1.13")
    meta = tomllib.loads((Path(__file__).resolve().parents[2] / "pyproject.toml").read_text())
    assert meta["project"]["version"] == "0.2.60"


# ── the word, as ruled ───────────────────────────────────────────────────────────────────────────
def test_the_word_is_as_ruled():
    p = PREDICATE_REGISTRY[WALES]
    assert (p.value_type, p.cardinality, p.applies_to_types, p.finest_grain, p.required_qualifiers) == (
        "text", "single", ("building", "site"), Grain.PROPERTY, ("source_ran_at",))
    assert json.loads(p.constraint_json) == {"enum": VALUES}


def test_its_meaning_is_the_seats_words_whole():
    assert PREDICATE_REGISTRY[WALES].description_en.startswith(MEANING + ".")


def test_it_says_what_to_do_where_zones_overlap_and_where_there_was_no_look_up():
    d = PREDICATE_REGISTRY[WALES].description_en
    assert "Where zones overlap, the higher zone." in d
    assert "Where it could not be looked up, no record is made, never 'outside_FZ2_FZ3'." in d


def test_the_welsh_description_is_pending_for_the_tutor():
    assert PREDICATE_REGISTRY[WALES].description_cy == CY_PENDING


# ── the values are checked when a record is made ─────────────────────────────────────────────────
@pytest.mark.parametrize("etype", ["building", "site"])
@pytest.mark.parametrize("value", VALUES)
def test_each_of_the_three_values_is_taken(value, etype):
    assert _errors(value, etype=etype) == []


@pytest.mark.parametrize("value", ["FZ1", "FZ3b", "fz2", "Zone 2", "outside", "unknown", "not looked up"])
def test_any_other_value_is_refused(value):
    assert WALES in VALUE_CHECKED_PREDICATES
    assert any(WALES in e and "not one of" in e and "Llys 27/12/2026" in e for e in _errors(value)), value


@pytest.mark.parametrize("value", [None, ""])
def test_a_record_with_no_zone_is_refused(value):
    assert _errors(value)


def test_an_area_is_refused_and_so_is_a_record_with_no_run_time():
    assert _errors("FZ3", etype="area")
    assert _errors("FZ3", qualifiers={})


# ── each word warns that it is not the other ─────────────────────────────────────────────────────
@pytest.mark.parametrize("name,other,nation", [(WALES, ENGLAND, "WALES"), (ENGLAND, WALES, "ENGLAND")])
def test_each_word_has_an_entry_saying_it_is_not_the_other(name, other, nation):
    entries = [f for f in FALSE_FRIENDS if f.name == name and f.use_instead == other]
    assert len(entries) == 1
    assert nation in entries[0].means


# ── in_flood_zone is England's alone, and otherwise as it was ────────────────────────────────────
def test_in_flood_zone_no_longer_foresees_welsh_zones():
    d = PREDICATE_REGISTRY[ENGLAND].description_en
    assert "Welsh" not in d
    assert d == (
        "The flood zone (FZ1 / FZ2 / FZ3, England) the property or development site lies in, per the stated source. "
        "A SITE fact, unlike flood_coverage (an area-share of a whole authority, never a site assessment).")


def test_nothing_else_about_in_flood_zone_moves():
    p = PREDICATE_REGISTRY[ENGLAND]
    assert (p.value_type, p.cardinality, p.applies_to_types, p.finest_grain, p.required_qualifiers) == (
        "text", "single", ("building", "site"), Grain.PROPERTY, ("source_ran_at",))
    assert json.loads(p.constraint_json) == {"enum": ["FZ1", "FZ2", "FZ3"]}
    assert p.description_cy == CY_PENDING
    assert ENGLAND not in VALUE_CHECKED_PREDICATES, "decision 7 left it unchecked; the ruling of 27/12 does not say"


def test_the_tally_is_302_and_the_seed_is_well_formed():
    assert len(PREDICATE_REGISTRY) == len(SEED_PREDICATES) == 302
    assert validate_seed_predicates() == []
