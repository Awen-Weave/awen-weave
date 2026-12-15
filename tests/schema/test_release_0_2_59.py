"""awen-weave 0.2.59: `attribution`, a predicate on `source` carrying a source's credit line (card c3853).

Huw ruled as Llys on 15/12/2026 (the coordinator's record 2026-12-15T07:32:16Z [sig:1011ea48]): the grammar gains
'attribution' as a predicate on source, carrying a source's credit line, as the Sail seat named it in 'c3138 CREDIT
LINES ANSWER' (2026-11-29T12:38:58Z [sig:33d41421]) and the Energy Code seat built against it in 'c3133 CREDIT LINES'
(2026-11-29T08:45:42Z [sig:5aea60f0]). The served key stays credit_line: that is awen-registry's word in its answer,
not the grammar's. The ruling lifts no hold, releases nothing and moves no pin.

These tests hold the grammar's half:
  * `attribution` exists on `source` only, text, single, not spatial, with no required qualifier, and its Welsh
    description is pending (never self-attested);
  * it validates on a `source` subject and is refused on any other;
  * the gate awen-source-catalogue#235 reads (`_grammar_has_attribution`: registered AND `source` in its applies-to
    types) opens on this release;
  * the other source predicates, `citation` among them, are unchanged, so no served claim changes meaning;
  * no constitution move: still v0.1.13, whose SCH-CLAIM-001 draws `predicate` from this grammar's controlled set;
  * the tally is 301.

THE VERSION PIN IS VERSION-BOUND and retires at the next release.
"""
from __future__ import annotations

import tomllib
from pathlib import Path

import pytest

from craidd import CONSTITUTION_TAG, CONSTITUTION_VERSION
from craidd.schema.grain import Grain
from craidd.schema.predicates import CY_PENDING, PREDICATE_REGISTRY, SEED_PREDICATES
from craidd.schema.validation import validate_claim, validate_seed_predicates

SRC = dict(source_id="ea-flood-map", recorded_by="test", confidence="high", qualifiers={"binding": "asserted"})
# stand-in words only, the shape of a register's credit line: nothing here is read from the register
LINE = "© Environment Agency copyright and/or database right 2025. All rights reserved."


# ── the release pin (version-bound: retires at the next release) ─────────────────────────────────
def test_the_package_is_0_2_59_on_constitution_0_1_13():
    assert (CONSTITUTION_VERSION, CONSTITUTION_TAG) == ("0.1.13", "v0.1.13")
    meta = tomllib.loads((Path(__file__).resolve().parents[2] / "pyproject.toml").read_text())
    assert meta["project"]["version"] == "0.2.59"


# ── the predicate, as ruled ──────────────────────────────────────────────────────────────────────
def test_attribution_is_as_ruled():
    p = PREDICATE_REGISTRY["attribution"]
    assert (p.value_type, p.cardinality, p.applies_to_types, p.finest_grain, p.required_qualifiers) == (
        "text", "single", ("source",), Grain.NOT_SPATIAL, ())
    assert "credit line" in p.description_en
    assert p.description_cy == CY_PENDING, "Welsh is pending, never self-attested"


def test_it_validates_on_a_source_subject():
    c = {**SRC, "subject_id": "ea-flood-map", "predicate": "attribution", "value_text": LINE}
    assert validate_claim(c, subject_entity_type="source") == []


@pytest.mark.parametrize("etype,sid", [("building", "building:100000000000"), ("area", "area:W06000002")])
def test_it_refuses_any_other_subject(etype, sid):
    c = {**SRC, "subject_id": sid, "predicate": "attribution", "value_text": LINE}
    assert validate_claim(c, subject_entity_type=etype)


def test_the_catalogue_gate_opens():
    """awen-source-catalogue#235's emit._grammar_has_attribution, read word for word at its head 080b737c."""
    p = PREDICATE_REGISTRY.get("attribution")
    assert p is not None and "source" in p.applies_to_types


# ── nothing else moves ───────────────────────────────────────────────────────────────────────────
@pytest.mark.parametrize("name", [
    "title_cy", "title_en", "citation", "url", "organisation", "licence", "accessed_at", "file_hash", "source_kind",
])
def test_the_other_source_predicates_are_unchanged(name):
    p = PREDICATE_REGISTRY[name]
    assert p.applies_to_types == ("source",) and p.cardinality == "single" and p.finest_grain == Grain.NOT_SPATIAL


def test_citation_keeps_its_meaning():
    assert PREDICATE_REGISTRY["citation"].description_en == "Full citation string."


def test_the_tally_is_301_and_the_seed_is_well_formed():
    assert len(PREDICATE_REGISTRY) == len(SEED_PREDICATES) == 301
    assert validate_seed_predicates() == []
