# Awen Weave — STATUS

**Last updated:** 2026-12-27 (**awen-weave 0.2.60, DRAFT: `in_flood_zone_wales`, the flood zone a property in Wales lies in, its own word beside England's `in_flood_zone`**, on Huw's ruling as Llys of 27/12/2026 [sig:3730ee03], card c4762; 302 predicates; still constitution v0.1.13; NOT merged, tagged or published. Prior headline: 2026-12-15 (**awen-weave 0.2.59, DRAFT: `attribution`, a predicate on `source` carrying a source's credit line**, on Huw's ruling as Llys of 15/12/2026 [sig:1011ea48], card c3853; 301 predicates; still constitution v0.1.13, no constitution change; NOT merged, tagged or published. Prior headline: 2026-12-03 (**awen-weave 0.2.58, DRAFT: constitution v0.1.13's nine EPC qualifier keys, the two current dates held to YYYY-MM-DD, and the Lludd pair's three `nhs_org` predicates**, on Huw's three rulings as Llys of 01/12/2026 [sig:3dd0d988] [sig:4252717c] [sig:002cb888], cards c3214 and c3286; 300 predicates; the constitution re-vendored from the tag v0.1.13, signed and tagged by Huw on 03/12; NOT merged, tagged or published)).



## awen-weave 0.2.60 — `in_flood_zone_wales`, the flood zone a property in Wales lies in (2026-12-27, card c4762; DRAFT)

- **RULING:** Huw as Llys, 27/12/2026 (the coordinator's record 2026-12-27T17:35:48Z [sig:3730ee03]): the grammar has a second word, `in_flood_zone_wales`, leaving `in_flood_zone` for England alone, as the Sail seat proposed it [sig:c05c6e0e]. England's zones show the risk today; Wales's allow for a century of climate change. It changes what G2 foresaw on 04/10/2026 [sig:a40a1dcd].
- **GRAMMAR:** `in_flood_zone_wales` (text, single, `building` and `site`, `Grain.PROPERTY`, `source_ran_at` required as on its sibling, Welsh pending for the tutor), INSIDE `_OPEN_EVIDENCE` beside `in_flood_zone` and named in the tally comment; 301 → **302**. Values `FZ2`, `FZ3`, `outside_FZ2_FZ3`, checked by `validate_claim` (`VALUE_CHECKED_PREDICATES`). The description says: the higher zone where zones overlap; no record where it could not be looked up, never 'outside_FZ2_FZ3'. Those two are for the program that makes the records to keep: the grammar cannot see either.
- **IN PLACE:** `in_flood_zone` loses its sentence "Welsh zones to be added if a Welsh source is registered." Its values, and that they are not checked, are unchanged. Two `FALSE_FRIENDS` entries, one on each word, say it is not the other.
- **CONSTITUTION:** no change; still v0.1.13.
- **TESTS:** `tests/schema/test_release_0_2_60.py` (26), committed first and red (22 failed). Count pins 301 → 302, three `BASE` pins by 1, the flood list in `test_grain_enforcement.py` gains the word, and 0.2.59's exact version pin retires. Full suite 1,004 passed; `scripts/check.sh` passed; constitution drift vs v0.1.13: none.
- **RELEASE:** `pyproject.toml` 0.2.59 → 0.2.60. **Not to be merged, tagged or published until carded.** The building seat does not tag.

## awen-weave 0.2.59 — `attribution` on `source`, a source's credit line (2026-12-15, card c3853; DRAFT)

- **RULING:** Huw as Llys, 15/12/2026 (the coordinator's record 2026-12-15T07:32:16Z [sig:1011ea48]): the grammar gains `attribution` as a predicate on `source`, carrying a source's credit line, as the Sail seat named it in 'c3138 CREDIT LINES ANSWER' [sig:33d41421] and the Energy Code seat built against it in 'c3133 CREDIT LINES' [sig:5aea60f0]. The served key in awen-registry's answer stays `credit_line`. The ruling lifts no hold, releases nothing and moves no pin.
- **GRAMMAR:** `attribution` (text, single, `source` only, `Grain.NOT_SPATIAL`, no required qualifier, Welsh pending), added INSIDE `_SOURCE` beside `source_kind`, and named in the tally comment so the tally stays a count of the code; 300 → **301**. `citation` and the other source predicates are unchanged, so no served claim changes meaning.
- **CONSTITUTION:** no change. SCH-CLAIM-001 (v0.1.13) types `predicate` as a string "drawn from the controlled predicate set (awen-weave predicates.py)", and its `source_id` note lists source metadata only as examples. A new predicate needs no constitution release, as 0.2.54's and 0.2.57's did not.
- **TESTS:** `tests/schema/test_release_0_2_59.py` (17), committed first and red: the predicate as ruled, validates on `source` and is refused on `building` and `area`, the gate awen-source-catalogue#235 reads (`_grammar_has_attribution`) opens, the other source predicates unchanged, the tally. The count pins move to 301 (three `BASE` pins by 1); `test_source_kind_0_1_9.py`'s `source` list gains `attribution`; 0.2.58's exact version pin retires. Full suite 976 passed, 2 skipped.
- **RELEASE:** `pyproject.toml` 0.2.58 → 0.2.59. **Not to be merged, tagged or published until carded.** The building seat does not tag.

## awen-weave 0.2.58 — constitution v0.1.13 (nine EPC qualifier keys), and three predicates on `nhs_org` for the Lludd pair (2026-12-01, card c3214; DRAFT)

- **RULINGS:** Huw as Llys, 01/12/2026, on `DRAFT-constitution-increment-epc-keys-and-nhs-org-issue-2-2026-11.md` (a86eccdd): (a) [sig:3dd0d988], SCH-CLAIM-001 admits the nine EPC qualifier keys, with one sentence added ("If the sample shows a time, the release sets no format until I have answered."); (b) [sig:4252717c], SCH-USECASE-001 gains `field_selection` and `actor_kind` (schema only, nothing here validates a declaration); (c) [sig:002cb888], three new predicates on `nhs_org` in place of widening the four place predicates, which the grain rule refuses.
- **RE-VENDOR, FROM THE TAG (card c3286):** `git archive v0.1.13 schema VERSION` (tag object `72645bb4`, commit `e6cfc456`, the squash merge of awen-constitution#9; signed and tagged by Huw as Llys 03/12/2026). All 7 files byte-identical to the tag. Against the provisional copy of #8's head (`38b7f36d`, card c3214), only `claim.schema.json` moved: the `YYYY-MM-DD` pattern on `inspection_date` and `lodgement_date`, from the store sample of 01/12/2026, and three descriptions. `CONSTITUTION_VERSION/TAG` 0.1.13 / v0.1.13.
- **QUALIFIERS:** `QUALIFIER_KEYS` gains `certificate_number`, `epc_certificates_for_uprn`, `inspection_date`, `lodgement_date`, `sequence`, `certificates_for_uprn`, `latest`, `inspection_year`, `lodgement_year` (24 → 33; still 10 closed domains). As drafted, no type or format check is added for them here: the schema holds the types, and the two current dates are held to `YYYY-MM-DD` by SCH-CLAIM-001's pattern, which the grammar's key check does not repeat (SchemaValidator applies it).
- **GRAMMAR:** a NEW group `_LLUDD_ORG_KEYING`, 297 → **300**, exactly the draft's diff (its two "pending" comment words now cite the ruling): `org_name_en` (text, multi, `name_type` required), `premises_address` (bilingual, single), `org_operational_status` (text, single), each on `nhs_org`, `Grain.NOT_SPATIAL`, Welsh pending. The ODS code is the subject. `ods_code`, `name_en`, `address` and `operational_status` are unchanged.
- **TESTS:** `tests/schema/test_release_0_2_58.py` (26, with one that SchemaValidator refuses a timed current date): a test per key, tenure and transaction type refused, the three predicates as ruled, the tally. The count pins move to 300 (three `BASE` pins by 3); `test_vertical_datum_0_1_8.py`'s total of 24 keys, `test_care_establishment_0_1_12.py`'s pin and `test_llefelys_missed_supply_fts.py`'s exact version retire. Full suite 960 passed (also with `AWEN_CONSTITUTION_DIR` at #8's head); constitution drift vs #8's head: no drift; `scripts/check.sh` passed.
- **RELEASE:** `pyproject.toml` 0.2.57 -> 0.2.58. **Not to be merged, tagged or published until carded**, after constitution v0.1.13 is tagged and this is re-vendored from it. The building seat does not tag.

## awen-weave 0.2.57 — Llefelys missed supply: the two predicates widened to Find a Tender, descriptions only (2026-11-12, card c2410)

- **RULING:** Huw, 12/11/2026: build the Find a Tender layer for Llefelys (AWE-011) as a complement to Sell2Wales, not a replacement, with one awen-weave release to widen these two predicates' descriptions. Row REQ-arloesidolgellau-4c289e is countersigned [sig:4bf0aa58]: Procurement Act 2023 awards only, via the OCP Data Registry (publication 41).
- **IN PLACE:** `public_contract_supplier_awards_count` now reads "The number of public contract awards to suppliers…", not "Sell2Wales contract awards". The shared `_SUPPLY` sentence names two sources, each its own figure: Sell2Wales ('April 2022 to March 2026, Sell2Wales via the OCP Data Registry') and Find a Tender ('<first month> to <last month>, Procurement Act 2023 awards, Find a Tender via the OCP Data Registry', from 24/02/2025). value_en names which source and range, and the two are never added together or read as comparable.
- **UNCHANGED:** names, types, cardinality, subject kind (`area`), `finest_grain`, the classes, the under-5 and no-name rules; 297 predicates; no constitution change; Welsh still pending.
- **TESTS:** `tests/schema/test_llefelys_missed_supply_fts.py` (9), red first (4 failed on main `bd576c0`). The c1318 test still holds, since the Sell2Wales label stays. Full suite 935 passed, 2 skipped; `scripts/check.sh` passed.
- **RELEASE:** `pyproject.toml` 0.2.56 -> 0.2.57. Tag `v0.2.57` on this PR's merge commit; `publish.yml` then publishes to PyPI. The tag is cut by whoever merges it (the 2 November Checker, or Huw); the building seat does not tag. The catalogue's exact pin moves to 0.2.57 in the Find a Tender layer PR once 0.2.57 is on PyPI.

## awen-weave 0.2.52 — Lludd phase 12: pharmacies and dental practices as sites, English A&Es flagged (2026-10-22, card c1545)

- **RULING:** Huw 22/10/2026 [sig:f1f70215]: yes to all five of Lludd Code seat 3's c1537 questions, as proposed (Q2 [sig:d4fba4cf], the cluster by location; Q4 [sig:0c5ab5a8], the English A&E reading). Card c1545: the release carries everything queued and unreleased, which on 22/10 was c1537's four changes only (c1480's three shipped in 0.2.51). **One PR, grammar and version bump together** (c1475 rule 3), for the Mac 5 checker (rule 5).
- **IN PLACE:** `nhs_org_role` gains `community-pharmacy` (ODS edispensary, role RO182; register REQ-arloesidolgellau-e333b5) and `dental-practice` (ODS egdpprac, NHS and private alike, never 'NHS dentist'; -599242), both countersigned [sig:daeee9e6]. `emergency_care_facility_type` gains `ECDS Type 1 & 2 (England)`: NHS England publishes Type 1 and Type 2 together at site level (-90d742), with the trust's Type 1 attendances from the same month's A&E figures; the description says so.
- **GRAMMAR:** a NEW group `_LLUDD_PHASE12`, 280 -> **282**, each single, `nhs_org`, `entity_ref`, `Grain.NOT_SPATIAL`, Welsh pending:
  - `premises_in_cluster`: the cluster whose `area_in_cluster` footprint holds the premises' LSOA, `cluster:<code>`; LOCATION, NOT MEMBERSHIP; `semantics_caveat` required.
  - `premises_in_country`: the country containing the premises (W92000004, E92000001) from ONSPD; CONTAINMENT only; flags English sites carried for Welsh areas (-72d6b3).
- **UNCHANGED:** no constitution change, no new qualifier key.
- **TESTS:** `tests/schema/test_lludd_phase12_sites_ae.py` (11), red first on main `320b284` with the count pins moved to 282 and the two closed lists widened (30 failed, 808 passed). Three `BASE` pins (AHAH, exit 6, emergency care) moved by 2 in the green commit. Full suite 838 passed, 2 skipped; `scripts/check.sh` passed.
- **RELEASE:** `pyproject.toml` 0.2.51 -> 0.2.52. Tag `v0.2.52` on this PR's merge commit and the PyPI publish go to 19 October Seat 1.

## awen-weave 0.2.56 — constitution v0.1.12: care_establishment in England, keyed by CQC's own location id (2026-10-27, card c1950)

- **RULINGS:** Huw signed constitution 0.1.12 as Llys 27/10/2026 [sig:b02e0b48] on revision 2 of the proposal (r2, sha256 eb52b093), decision 1 as recommended; v0.1.12 is his tag on awen-constitution#7's merge commit, tag object 0f3a7b37, commit d28dc1f7 [sig:00499af4]. CQC's "Hospice" in the type domain is his separate decision 2, diff B [sig:8604b563], not part of [sig:092052fa].
- **RE-VENDOR:** `git archive v0.1.12 schema VERSION` into `src/craidd/constitution_vendor`, all 7 files byte-identical to the tag (sha256, file by file). PINNED.json `commit` is d28dc1f7 (the commit, not the tag object). `CONSTITUTION_VERSION` and `CONSTITUTION_TAG` move to 0.1.12 / v0.1.12. `scripts/constitution_drift.py` against the v0.1.12 archive: no drift.
- **THE KEY (diff A):** `ORG_SUBJECT_SHAPES["care_establishment"]` gains `cqc-1-[1-9][0-9]{8,10}`: CQC's location id as CQC publishes it, as every one of the 55,334 CQC-form ids on the 22/10/2026 active directory is (observed on that snapshot, not promised); nothing is minted. Every 0.1.11 key stays valid. `ENTITY_TYPES["care_establishment"]` now reads "as a regulator registers it (HIW or CIW in Wales, CQC in England)". Still 15 entity types, not a place.
- **THE TYPE LABEL (diff B):** `CARE_ESTABLISHMENT_TYPES` is `("Hospices", "Hospice")`: HIW's label and CQC's "Service types" value for the same service type; each reader emits only its own register's label. Nothing else is admitted.
- **TESTS:** diffs A and B are r2 §9's, identical line for line (index lines aside), with `<SIG>` filled as [sig:8604b563]. `tests/schema/test_care_establishment_0_1_12.py` (new) takes the release pin and the vendored-tag check from the 0.1.11 test; `tests/schema/test_care_establishment_cqc_type.py` (new) holds the type domain. Full suite 929 passed (also with AWEN_CONSTITUTION_DIR at the v0.1.12 archive); `scripts/check.sh` passed. 297 predicates, unchanged.
- **RELEASE:** `pyproject.toml` 0.2.55 -> 0.2.56. Tag `v0.2.56` on this PR's merge commit, then the PyPI publish, as 0.2.55. The registry re-vendors to v0.1.12 and takes the same key shape after 0.2.56 is on PyPI.

## awen-weave 0.2.55 — constitution v0.1.11: the care_establishment subject kind (2026-10-26, card c1878)

- **RULINGS:** Huw ruled the kind 26/10/2026 [sig:d458cafe] and signed revision 2 of the proposal as Llys [sig:0ad68cf6], with all six decisions as recommended, after the fresh-seat Class A scrutiny c1852 (PASS WITH CONDITIONS, all nine met). Constitution v0.1.11 is his tag: tag object e617e668, commit f4f07e04.
- **RE-VENDOR:** `git archive v0.1.11 schema VERSION` into `src/craidd/constitution_vendor`, every file byte-identical to the tag (sha256, file by file). PINNED.json `commit` is f4f07e04 (the commit, not the tag object). `CONSTITUTION_VERSION` and `CONSTITUTION_TAG` move to 0.1.11 / v0.1.11. `scripts/constitution_drift.py` against the v0.1.11 archive: no drift.
- **THE KIND:** `care_establishment` in `VALID_ENTITY_TYPES` and the DDL check (fifteen types), grain `not_spatial`. The subject shape in `ORG_SUBJECT_SHAPES` is `^care_establishment:(hiw-m[0-9]{4}|ciw-[a-z]{3}-[0-9]{8}(-[a-z]{4})?)$`: lower case, minted HIW ids exactly m and four digits, CIW URNs lower-cased, the minted form for minted ids only. A bare id is refused as a subject and as an entity id, with the kind's own written form in the message.
- **GRAMMAR:** the seven premises_* (point, postcode, LSOA, authority, health board, country, cluster) take `care_establishment` as well as `nhs_org`. A NEW group `_CARE_ESTABLISHMENT`, 289 -> **297**, Welsh pending:
  - `registered_name`;
  - `care_establishment_type` (closed to 'Hospices' until another type is ruled, value-checked);
  - `care_services_provided` (multi);
  - `care_sector`;
  - `last_inspection_date`;
  - `registration_status` (closed: registered, de-registered; value-checked);
  - `register_reference`;
  - `also_listed_on_ods` (entity_ref to nhs_org, **multi**, semantics_caveat required: listing on ODS is not NHS operation).
- **TESTS:** `tests/schema/test_care_establishment_0_1_11.py`, red first on main `9911e7d` (25 failed, 835 passed, 2 skipped, 1 error). The 0.1.10 test hands its version pin over; the count pins move to 297 and the three BASE pins by 8. Full suite 904 passed; `scripts/check.sh` passed.
- **RELEASE:** `pyproject.toml` 0.2.54 -> 0.2.55. Tag `v0.2.55` on this PR's merge commit, then the PyPI publish, as 0.2.54.

## awen-weave 0.2.54 — Lludd: the GP registers at practice and cluster, cancer treatment roles, deaths by place of death (2026-10-26, cards c1834/c1842)

- **RULINGS:** Huw 26/10/2026 [sig:699b0367] ratifies the five predicates of #69 (card c1842). They serve [sig:e88c3c11] (lludd-registers re-indexed onto practice and cluster), [sig:f34720ce] (72d6b3's role words to the release queue; served as the role word and the page URL only, [sig:e57219af]) and [sig:bb825c01] (987a0f, ONS deaths by place of death). One release PR (c1475 rule 3).
- **GRAMMAR:** a NEW group `_LLUDD_GP_LIST_AND_CANCER_ROLES`, 284 -> **289**, Welsh pending:
  - `gp_list_disease_register_count`, `gp_list_disease_prevalence_crude_pct`, `gp_list_registered_patients_count` (multi, `nhs_org` and `cluster`, Grain.NOT_SPATIAL): the readings of the three place predicates for a practice (`nhs_org:<ODS code>`) or a cluster (`cluster:<code>`). The place predicates cannot widen: a predicate about places may not also take a `not_spatial` subject. They stay as they are, for boards and Wales. Registered patients, not residents; a register is prevalence on the list, not treatment or need.
  - `cancer_treatment_role` (text, multi, `nhs_org`, closed and value-checked: cancer-centre, radiotherapy, chemotherapy, outpatient; `semantics_caveat` required): a WORKING LIST; absence means no sentence was quoted; nothing of capacity.
  - `deaths_by_place_of_death_count` (int, multi, `area`, Grain.AREA; `source_ran_at` and `semantics_caveat` required): the publisher's place labels; registrations or occurrences named; provisional; all causes, not 'palliative deaths'.
- **UNCHANGED:** no constitution change, no new qualifier key, no vendored copy to follow.
- **TESTS:** `tests/schema/test_lludd_registers_practice_cluster_and_cancer_roles.py`, red first on main `282944e` (18 failed, 824 passed, 1 error) and again for the deaths predicate (23 failed). Three `BASE` pins (AHAH, exit 6, emergency care) moved by 5. Full suite 861 passed, 2 skipped; `scripts/check.sh` passed.
- **RELEASE:** `pyproject.toml` 0.2.53 -> 0.2.54. Tag `v0.2.54` on this PR's merge commit, then the PyPI publish, as 0.2.53 was.

## awen-weave 0.2.53 — Llefelys phase 13 L2: community_wider_area, residents_by_place_of_work_count (2026-10-23, card c1626)

- **RULINGS:** Huw 23/10/2026 [sig:a884ac2d] (community_wider_area QUEUED for the next release; for phase 13 the community link stays in the captions of awen-source-catalogue#192) and [sig:3c709fd0] (residents_by_place_of_work_count, as proposed, for L2's workplace clause). One release PR carrying every queued predicate (c1475 rule 3).
- **GRAMMAR:** a NEW group `_LLEFELYS_L2_FLOWS`, 282 -> **284**, Welsh pending:
  - `community_wider_area` (entity_ref, single, area, Grain.AREA): the MSOA (2021) wholly holding a Welsh community, `area:<GSS>`, from the plan's pairs [sig:f0b1fb85]; the community's figures never split from it.
  - `residents_by_place_of_work_count` (int, multi, area, Grain.AREA): Census 2021 ODWP01EW, usual residents aged 16+ in employment living in the subject MSOA, by the place of work named in value_en as an MSOA or local authority code, census day 21/03/2021, suppressed as published; MSOA grain only, never split to a community. Under the Llefelys transition on REQ-arloesidolgellau-7d070c countersigned [sig:a5012975].
- **UNCHANGED:** no constitution change, no new qualifier key.
- **TESTS:** `tests/schema/test_llefelys_0_2_53.py` (4), red first on main `9337d61` with every count pin moved to 284 in the red commit (the literal 282s and the three `BASE` constants). Full suite 842 passed, 2 skipped.
- **RELEASE:** `pyproject.toml` 0.2.52 -> 0.2.53. Tag `v0.2.53` on this PR's merge commit and the PyPI publish go to 19 October Seat 1 on a card.

## awen-weave 0.2.51 — Llefelys phase 13: Welsh speaking, the TS032 community note, the BRES location quotient (2026-10-21, card c1487)

- **RULING:** Huw 21/10/2026 [sig:8e70be16]: build the release now, carrying only the three changes Llefelys Code seat 2 queued on 20/10/2026 (14:29:57Z). Lludd's phase 12 predicates go in a later release. **One PR, grammar and version bump together** (c1475 rule 3: one release PR open at a time), for the Mac 5 checker (rule 5).
- **GRAMMAR:** a NEW group `_LLEFELYS_PHASE13`, 278 -> **280**, each multi, `area`, `Grain.AREA`, Welsh pending:
  - `usual_residents_welsh_speaking_count` (int): Census 2021 TS033, residents aged 3+ by whether they can speak Welsh, under `REQ-arloesidolgellau-7d070c`; LSOA and above, output area built for Llefelys alone and never served; the Llefelys W04 grain.
  - `bres_employment_location_quotient` (real): the area's share of its BRES open access jobs (status Employment) in a broad group over Wales's share, Wales the sum of the 22 authorities' rounded figures; MSOA or authority only, never split to a community; no forecast. One predicate for exits L2 and L6.
- **DESCRIPTION ONLY:** `usual_residents_welsh_language_skills_count` (TS032) gains `_LLEFELYS_GRAIN`, as on TS066. A shared `_LLEFELYS_WELSH_WAIT` on both Welsh tables says no community figure is served until Huw countersigns the 7d070c transition on awen-shared#998. **Defining TS033 serves nothing.**
- **UNCHANGED:** no constitution change, no new qualifier key.
- **TESTS:** `tests/schema/test_llefelys_phase13_l1_l2.py` (8), red first on main `4e6be56` with the count pins moved to 280 (23 failed). Three `BASE` pins (AHAH, exit 6, emergency care) were moved in the green commit. Full suite 827 passed, 2 skipped; `scripts/check.sh` passed.
- **RELEASE:** `pyproject.toml` 0.2.50 -> 0.2.51. Tag `v0.2.51` on this PR's merge commit and the PyPI publish go to 19 October Seat 1 on a card.

## RATIFIED [sig:018a430b] — Llefelys missed local supply: Sell2Wales supplier awards by location (2026-10-18, cards c1318/c1304/c1357; merged in #59, released in 0.2.50 below)

- **RATIFIED by Huw [sig:018a430b].** Llefelys (AWE-011) first build, item 6. Sell2Wales `REQ-arloesidolgellau-ed7120` (countersigned [sig:607e58a8]; supplier names in processing only [sig:e449210e]; route the OCP Data Registry copy), placed by ONSPD `REQ-arloesidolgellau-c94857` (Llefelys processing only [sig:df798785]).
- **GRAMMAR:** a NEW group `_LLEFELYS_SUPPLY`, 272 → **274** (246 → 248 as proposed; main moved to 272 with #60 and #61, merged in on card c1357), each int, multi, `area`, `Grain.AREA`: `public_contract_supplier_awards_count` (each supplier named on an award counts once) and `public_contract_award_value_gbp` (only where an award states a value in pounds; value_en says how many carry one). Classes: in the buyer's community, in the buyer's authority, elsewhere in Wales, outside Wales, location unknown; by CPV division; labelled 'April 2022 to March 2026, Sell2Wales via the OCP Data Registry'. No supplier ever named; fewer than 5 never served [sig:e580fe02].
- **UNCHANGED:** no constitution change, no new qualifier key. **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.**
- **TESTS:** `tests/schema/test_llefelys_missed_supply.py` (7), red first on main `0159692` (7 failed). The count pins move to 248; awen-weave#58 (item 4) also moves them, so whichever merges second re-pins.


## RATIFIED [sig:018a430b] — Llefelys wages and work: APS estimates and ASHE medians (2026-10-18, cards c1317/c1298/c1357; merged in #58, released in 0.2.50 below)

- **RATIFIED by Huw [sig:018a430b].** Llefelys (AWE-011) first build, item 4. Registers countersigned 17/10/2026 [sig:607e58a8]: ASHE `REQ-arloesidolgellau-727844` (route to ONS Tables 5, 7 and 8 on ons.gov.uk, awen-shared#921) and APS `REQ-arloesidolgellau-e14238`.
- **GRAMMAR:** a NEW group `_LLEFELYS_WAGES_WORK`, 272 → **275** (246 → 249 as proposed; main moved to 272 with #60 and #61, merged in on card c1357): `aps_estimate_pct` (real; variable and period verbatim in value_en; 95% interval in `confidence_interval`; '!' never served, '*' served as unreliable with no interval), `earnings_median_annual_gross_gbp` (int) and `earnings_median_hourly_excl_overtime_gbp` (real) (ASHE all employee jobs, median, workplace or residence by authority, Wales by SIC 2007 section; 'x' and '..' never filled in). All multi, `area`, `Grain.AREA`.
- **BORROWED FIGURES:** a Wales figure shown beside an authority whose own figure is not published carries a `semantics_caveat` beginning "Borrowed from <area name> (<GSS code>)" and is never presented as the authority's own. No new qualifier key: the closed key set is constitution's, so a structured `borrowed_from` key is put to Huw separately.
- **UNCHANGED:** no constitution change. **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.**
- **TESTS:** `tests/schema/test_llefelys_wages_and_work.py` (9), red first on main `0159692` (9 failed). The count pins move to 249.



## awen-weave 0.2.50 — life expectancy's confidence interval, Llefelys wages and work, Llefelys missed local supply (2026-10-18, cards c1379/c1384/c1399)

- **CHANGES (this release):** 273 -> **278** on main `9961710`.
  - #64 (`6570ba2`): description only, no predicate added: `life_expectancy_years` and `healthy_life_expectancy_years` say a published confidence interval rides the `confidence_interval` qualifier verbatim.
  - #58 (`630ecc0`): Llefelys wages and work, `_LLEFELYS_WAGES_WORK`: `aps_estimate_pct`, `earnings_median_annual_gross_gbp`, `earnings_median_hourly_excl_overtime_gbp` (+3).
  - #59 (`9961710`): Llefelys missed local supply, `_LLEFELYS_SUPPLY`: `public_contract_supplier_awards_count`, `public_contract_award_value_gbp` (+2).
- **RULINGS:** Huw 18/10/2026 [sig:b6900bd9] (#64) and [sig:018a430b] (#58, #59), recorded in their sections.
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.49 -> 0.2.50 and nothing else in code. Tag `v0.2.50` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## RATIFIED — life expectancy's confidence interval rides the qualifier (2026-10-18, card c1375; ratified by Huw [sig:b6900bd9]; PR head `ce72452`; merged in #64, released in 0.2.50 above)

- **RATIFIED** by Huw [sig:b6900bd9] (card c1380). **DESCRIPTION ONLY, no predicate added (273 unchanged, on main with #62):** `life_expectancy_years` and `healthy_life_expectancy_years` (the shared `_EXIT6_LIFE` sentence) now say a confidence interval published beside the figure rides the constitution's open-form `confidence_interval` qualifier, verbatim; before, "not here". For ONS life expectancy for local areas (`REQ-arloesidolgellau-3942a2`, countersigned [sig:5346672a]), which publishes a lower and upper interval on every figure. **TESTS:** 2 added to `tests/schema/test_exit6_health_and_fuel_poverty.py`, red first. **NO VERSION BUMP.**

## awen-weave 0.2.49 — AHAH v4, phase 11 exit 6 and exit 4 (2026-10-18, cards c1360/c1368/c1384)

- **CHANGES (this release):** 27 new predicates, 246 -> **273**: the nineteen AHAH v4 predicates (#60, `e47cdf9`), the seven exit 6 life expectancy, healthy life expectancy and fuel poverty predicates (#61, `a07ca2c`) and `emergency_care_facility_type`, the exit 4 A&E flag on `nhs_org` (#62, `3ce5b1a`), as ratified there.
- **RULINGS:** Huw as Llys 18/10/2026, AHAH [sig:5f435c5e], exit 6 [sig:e91d110b] and exit 4 [sig:3277a240], recorded in the sections below.
- **NOT IN THIS RELEASE:** #64 (life expectancy confidence interval [sig:b6900bd9]), #58 and #59 (Llefelys, ratified [sig:018a430b]) were not merged when 0.2.49 was re-cut on main `3ce5b1a`; they follow in 0.2.50 (cards c1379/c1384).
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.48 -> 0.2.49 and nothing else in code. Tag `v0.2.49` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## RATIFIED — emergency_care_facility_type, phase 11 scope 11.4 / exit 4 (2026-10-18, card c1352 after c1334; ratified by Huw [sig:3277a240]; PR head `112785f`; merged in #62, released in 0.2.49 above)

- **RATIFIED** by Huw [sig:3277a240] (card c1367). Huw ruled the source [sig:e8842016]: A&E sites come from `REQ-arloesidolgellau-8fcae2` (StatsWales 3ce1cc28, emergency department performance, OGL-3.0) extended by the c1342 use transition; a site is A&E when its Hospital Type is 'Major Emergency Departments' in the latest month, joined to ods-wlhbsite (3b1c41) by ODS site code, with the month recorded on every flag. Huw rules the name and description before merge.
- **GRAMMAR:** a NEW group `_EMERGENCY_CARE`, after `_EXIT6`, 272 -> **273**: `emergency_care_facility_type`, text, single, `nhs_org`, `Grain.NOT_SPATIAL`; the value is the publisher's 'Hospital Type' label VERBATIM, one of `EMERGENCY_CARE_FACILITY_TYPES` ('Major Emergency Departments', 'Other Emergency Departments/Minor Injury Units'), enforced in `validate_claim` (added to `VALUE_CHECKED_PREDICATES`); `semantics_caveat` REQUIRED, so the month travels with each flag. The road travel times to the nearest A&E need no new predicate: `travel_time_to_nearest` (0.1.4) already carries minutes, the destination, `source_ran_at` and `travel_mode`.
- **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.** **TESTS:** `tests/schema/test_emergency_care_facility_type.py` (12), red first (collection error on main e47cdf9). **MAIN MERGED IN** (card c1370): main at a07ca2c carries #60 (AHAH) and #61 (exit 6), 272; both sides' entries kept, and the count pins re-set to **273**.

## RATIFIED — life expectancy, healthy life expectancy and fuel poverty, phase 11 exit 6 (2026-10-18, card c1332; ratified by Huw as Llys [sig:e91d110b]; merged in #61, released in 0.2.49 above)

- **RATIFIED as written** by Huw as Llys 18/10/2026 [sig:e91d110b] (PR head `4f0a6de`). Registers countersigned [sig:55e8e1e2] (awen-shared#930): `REQ-arloesidolgellau-837c00` (ONS HLE, UK), `c4f429` (ONS LE/HLE by WIMD 2019 quintile, Wales), `513c1d` (WG fuel poverty, Wales level only [sig:aa8f1685]). Huw rules the names and descriptions before merge.
- **GRAMMAR:** a NEW group `_EXIT6`, 265 -> **272**, each multi, area, `Grain.AREA`, the sex, age band, period and any quintile or breakdown in value_en: `life_expectancy_years`, `healthy_life_expectancy_years`, `good_health_life_share_pct`, `life_expectancy_gap_years`, `healthy_life_expectancy_gap_years` (range and Slope Index of Inequality), `fuel_poverty_households_count`, `fuel_poverty_households_share`.
- **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.** **TESTS:** `tests/schema/test_exit6_health_and_fuel_poverty.py` (16), red first (16 failed on main 0159692); the count pins move to 272 (on main after #60, AHAH).

## RATIFIED — AHAH, phase 11 scope 11.2, F2 (2026-10-18, card c1321; ratified by Huw as Llys [sig:5f435c5e]; merged in #60, released in 0.2.49 above)

- **RATIFIED as written** by Huw as Llys 18/10/2026 [sig:5f435c5e] (PR head `393478e`). Register `REQ-arloesidolgellau-9c29cf` (AHAH v4, countersigned [sig:6c817dd7], redistributable [sig:fca1c0cd]). Huw rules the names and descriptions before merge.
- **GRAMMAR:** a NEW group `_AHAH`, 246 -> **265**, one predicate per thing, each single, area, `Grain.AREA`: ten `ahah_drive_minutes_<asset>` (real, MINUTES by car, the exit 2 drive time), three `ahah_air_<no2|so2|pm10>_ugm3`, `ahah_greenspace_ndvi`, and five `ahah_percentile_<combined|domain>` (int 1-100 within Great Britain, 100 = least healthy). Units from the publisher's code: v4 times are ((length/1000)/speed_kph)*60 (cjber/ukroutes), so minutes.
- **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.** **TESTS:** `tests/schema/test_ahah.py` (45), red first (45 failed on main 0159692); the count pins move to 265.

## awen-weave 0.2.48 — Llefelys jobs and firms, BRES open access and UK Business Counts (2026-10-18, card c1315)

- **CHANGES (this release):** three new predicates, 243 -> **246**: `bres_employment_count` (BRES open access), `enterprises_count` and `local_units_count` (UK Business Counts), each int, multi, `area`, served for an MSOA or a local authority only, never split to a community. All landed in #56 (`0159692`), as ratified there.
- **RULING:** Huw as Llys 18/10/2026 [sig:b7345f2f], recorded in the section below.
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.47 -> 0.2.48 and nothing else in code. Tag `v0.2.48` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## RATIFIED — Llefelys jobs and firms: BRES open access and UK Business Counts (2026-10-18, cards c1297/c1281; ratified by Huw as Llys [sig:b7345f2f]; merged in #56, released in 0.2.48 above)

- **RATIFIED as written** by Huw as Llys 18/10/2026 [sig:b7345f2f] (PR head `7047747`). Llefelys (AWE-011) first build, item 3. Registers countersigned by Huw 17/10/2026 [sig:607e58a8]: BRES `REQ-arloesidolgellau-551c2c` ("the open-access tier only; never safeguarded or confidential cells") and UK Business Counts `REQ-arloesidolgellau-c1fbf7` ("as filed").
- **GRAMMAR:** a NEW group `_LLEFELYS_JOBS_FIRMS`, 243 → **246**, each int, multi, `area`, `Grain.AREA`: `bres_employment_count` (workplace jobs by employment status, broad industry group and year in value_en; open access only, never the safeguarded tier, no confidential cell; farm agriculture excluded and incompleteness carried), `enterprises_count` and `local_units_count` (IDBR March reference date, broad industry group and size band in value_en; ONS-rounded, zeros not necessarily true zeros; never mixed with each other). All served for an MSOA or a local authority, never split to a community.
- **UNCHANGED:** no constitution change, no new qualifier key. **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.**
- **TESTS:** `tests/schema/test_llefelys_jobs_and_firms.py` (9), red first on main `b331a66` (9 failed). The count pins move to 246.

## awen-weave 0.2.47 — Llefelys Census profiles, TS067 and TS066 at community grain (2026-10-18, card c1290)

- **CHANGES (this release):** one new predicate, 242 -> **243**: `usual_residents_highest_qualification_count` (Census TS067, seven leaves, served at LSOA and above); and one added sentence on `usual_residents_economic_activity_count` (TS066) allowing Welsh community (W04) grain under the grain rule countersigned on `REQ-arloesidolgellau-7d070c` [sig:607e58a8], the existing LSOA-only wording kept. Both landed in #54 (`998d173`), as ratified there.
- **RULING:** Huw as Llys 18/10/2026 [sig:0224013d], recorded in the section below.
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.46 -> 0.2.47 and nothing else in code. Tag `v0.2.47` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## RATIFIED — Llefelys Census profiles: TS067 and TS066 at community grain (2026-10-18, cards c1272/c1281; ratified by Huw as Llys [sig:0224013d]; merged in #54, released in 0.2.47 above)

- **RATIFIED by Huw as Llys, 18/10/2026 [sig:0224013d]**, as written (head `0da07d1`). This answers Q1 of the Llefelys Code seat's c1281 item 2 record; its Q2-Q4 stay open.
- **WHEN PROPOSED (kept as written):** Llefelys (AWE-011) first build, item 2, Census profiles. Register `REQ-arloesidolgellau-7d070c` (ONS tables via Nomis, OGL v3.0): Llefelys consumer addition for TS066 and TS067 countersigned by Huw 17/10/2026 [sig:607e58a8] with the grain rule (at least 1,000 residents and 400 households; smaller communities merged with a neighbour or the wider area and labelled; output-area values never leave the working copy).
- **GRAMMAR:** a NEW group `_LLEFELYS_CENSUS`, 242 → **243**: `usual_residents_highest_qualification_count` (TS067; int, multi, `area`, `Grain.AREA`; the seven leaves verbatim in value_en). **AMENDED:** `usual_residents_economic_activity_count` (TS066) keeps its LSOA and Lludd wording [sig:691127c0] and adds the community grain sentence, `_LLEFELYS_GRAIN`, shared by both: Welsh community (W04) grain under the rule, approximate (a best-fit sum of whole output areas), output area values never served.
- **UNCHANGED:** no constitution change, no new qualifier key. **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.**
- **TESTS:** `tests/schema/test_llefelys_census_profiles.py` (5), red first on main `8154126` (4 failed, 1 passed: the kept-wording test). The eleven count pins move to 243.

## awen-weave 0.2.46 — area_in_community (2026-10-17, card c1240)

- **CHANGES (this release):** one predicate, 241 -> **242**: `area_in_community`, the output area to community link (Llefelys, AWE-011, build step 1). It landed in #51 (`3ad0c18`), as ratified there.
- **RULING:** Huw as Llys 17/10/2026 [sig:1ffc4503], recorded in the section below.
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.45 -> 0.2.46 and nothing else in code. Tag `v0.2.46` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## RATIFIED — area_in_community (2026-10-17, cards c1232/c1237; ratified by Huw as Llys [sig:1ffc4503]; merged in #51, released in 0.2.46 above)

- **RATIFIED by Huw as Llys, 17/10/2026 [sig:1ffc4503]**, as written (card c1237). Llefelys (AWE-011) first build, step 1, the community unit. Licence row `REQ-arloesidolgellau-e56561` (ONS Output Area (2021) to PARNCP (December 2025) best-fit lookup, OGL v3.0), countersigned by Huw 17/10/2026 [sig:607e58a8].
- **GRAMMAR:** a NEW group `_LLEFELYS_COMMUNITY`, 241 → **242** (236 → 237 as proposed; main had moved to 241 with the Census group, #50): `area_in_community` (entity_ref, single, `area`, `Grain.AREA`) on an Output Area 2021, value `area:<GSS code>` for a Welsh community (W04), an English parish (E04) or an English non-civil-parished area (E43); the value shape is checked in `validation.ENTITY_REF_SHAPES`. Each output area goes wholly to the community holding its population-weighted centre: a best fit, so every community figure summed through it is approximate, and the description says so.
- **UNCHANGED:** no constitution change (v0.1.10), no new qualifier key. **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.**
- **TESTS:** `tests/schema/test_area_in_community.py` (11). Red first on main `9bd4be6`. The count pins move to 242: main (with #50's Census group, 241) merged into this branch on card c1237, and the pins re-set to 241 + area_in_community.

## awen-weave 0.2.45 — Census 2021 for Wales, phase 11 scope 11.5 (2026-10-17, card c1234)

- **CHANGES (this release):** five predicates, 236 -> **241**: `usual_residents_general_health_count` (TS037), `usual_residents_disability_count` (TS038), `usual_residents_unpaid_care_count` (TS039), `usual_residents_welsh_language_skills_count` (TS032) and `households_composition_count` (TS003). They landed in #50 (`fc80320`), as ratified there.
- **RULING:** Huw as Llys 17/10/2026 [sig:33658231], recorded in the section below.
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.44 -> 0.2.45 and nothing else in code. Tag `v0.2.45` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## RATIFIED — Census 2021 for Wales, phase 11 scope 11.5 (2026-10-17, card c1209; ratified by Huw as Llys [sig:33658231]; merged in #50, released in 0.2.45 above)

- **RATIFIED by Huw as Llys, 17/10/2026 [sig:33658231]**, as proposed: the names, the descriptions and the serving grains. Register `REQ-arloesidolgellau-7d070c` (ONS tables via Nomis, OGL v3, redistributable; bulk files [sig:a7374d4e]). This line was written by the 17 October Checker on card c1233, which instructed it; the rest of this section is the building seat's.
- **GRAMMAR:** a NEW group `_CENSUS_PHASE11`, 236 -> **241**, one predicate per table, each int, multi, area, `Grain.AREA`, the leaf category verbatim in value_en: `usual_residents_general_health_count` (TS037), `usual_residents_disability_count` (TS038), `usual_residents_unpaid_care_count` (TS039; its unmarked '19 hours or less' and '20 to 49 hours' subtotals not carried), `usual_residents_welsh_language_skills_count` (TS032, the detailed table), `households_composition_count` (TS003; older people living alone = 'One person household: Aged 66 years and over').
- **GRAIN, AS RATIFIED (the question asked on card c1209, answered [sig:33658231]):** TS037, TS038 and TS039 served at LSOA only, the sensitivity of TS066's 'long-term sick or disabled' [sig:691127c0]; TS032 and TS003 at output area.
- **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.** **TESTS:** `tests/schema/test_census_phase11.py` (19), red first (19 failed on main 9bd4be6); the count pins move to 241.

## awen-weave 0.2.44 — PPFI v2.1 ranks and deciles, and area_in_cluster (2026-10-16, card c1197)

- **CHANGES (this release):** seventeen predicates, 219 -> **236**. F1, the sixteen PPFI v2.1 predicates `ppfi_rank_<d>` and `ppfi_decile_<d>` for d in combined, supermarket_proximity, supermarket_accessibility, ecommerce_access, socio_demographic, nonsupermarket_proximity, food_for_families and fuel_poverty; P2, `area_in_cluster`. They landed in #47 (`6a00bb0`), as ratified there.
- **RULING:** Huw as Llys 16/10/2026 [sig:a00b8fe2], recorded in the section below.
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.43 -> 0.2.44 and nothing else in code. Tag `v0.2.44` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## RATIFIED — PPFI v2.1 and area_in_cluster (2026-10-16, cards c1181/c1187/c1192; merged in #47, released in 0.2.44 above)

- **GRAMMAR:** a NEW group `_PPFI_AND_CLUSTER`, 219 → **236**. F1 (PPFI v2.1, `REQ-arloesidolgellau-e2c2c8`, redistributable [sig:fca1c0cd]): `ppfi_rank_<d>` and `ppfi_decile_<d>` for d in combined, supermarket_proximity, supermarket_accessibility, ecommerce_access, socio_demographic, nonsupermarket_proximity, food_for_families, fuel_poverty — each int, single, area, `Grain.AREA`, one predicate per thing as the WIMD domains ([sig:0c677900]). Ranks within Wales, 1 = the highest priority: MEASURED (rank 1 aligns with WIMD's most deprived, Spearman 0.91 on the socio-economic domain; combined decile 1 = ranks 1-192), because the publisher's guide does not state the direction in words. P2 (`REQ-arloesidolgellau-5ba9fe`): `area_in_cluster` (entity_ref `cluster:<code>`, single, area), best fit by registration, not an exact boundary, 63 clusters as at October 2024. Tests: `tests/schema/test_ppfi_and_area_in_cluster.py` (35), red first; count pins to 236.
- **RATIFIED by Huw as Llys 16/10/2026 [sig:a00b8fe2]**, with one correction: the socio-demographic and family-food descriptions name their domains as HASP does ('Socio-demographic barriers', 'Need for family food support'); predicate names unchanged. On its own PR (card c1187): awen-weave#46 merged as 960f015 with the five P1/F3 predicates only (219), before these were pushed.

## awen-weave 0.2.43 — GP practice deprivation and food outlets (2026-10-16, card c1189)

- **CHANGES (this release):** five predicates, 214 -> **219**: `practice_population_count`, `practice_patients_most_deprived_20pct_count`, `practice_patients_most_deprived_20pct_pct`, `practice_deprivation_quintile` (on `nhs_org`) and `food_outlets_count`. They landed in #46 (`960f015`), as written there.
- **RULING:** Huw, 16/10/2026 [sig:57853ef9]: release now, with what is merged on main, as v0.2.43. The P2/F1 grammar (card c1187, 17 predicates, not ratified) is **not** in this release; it goes in a later one.
- **RELEASE:** this PR bumps `pyproject.toml` 0.2.42 -> 0.2.43 and nothing else in code. Tag `v0.2.43` goes on this PR's merge commit, and `publish.yml` publishes to PyPI.

## PROPOSED, HOLD — GP practice deprivation and food outlets (2026-10-16, card c1181; the hold as it was written, before the ruling above)

- **NOT YET RULED.** Phase 11 scope 11.1 (P1 and F3), exit 1. Licence rows declared and countersigned: StatsWales Deprivation at GP practice level `REQ-arloesidolgellau-4e09d9` [sig:f8f167fa]; FSA Food Hygiene Rating Scheme open data `REQ-arloesidolgellau-7f5412` [sig:6c817dd7].
- **GRAMMAR:** a new `_PHASE11_ROUND2` group, 214 → **219**: `practice_population_count` (int), `practice_patients_most_deprived_20pct_count` (int), `practice_patients_most_deprived_20pct_pct` (real), `practice_deprivation_quintile` (int), each `multi` on `nhs_org`, `Grain.NOT_SPATIAL` (as `run_by` and `premises_postcode`); and `food_outlets_count` (int, multi, `area`, `Grain.AREA`). All need `source_ran_at`; the date, method and business type ride `value_en`.
- **DESCRIPTIONS** say: quintile 1 = the most deprived fifth (StatsWales' own words: "practice quintile 1 containing the 74 practices with the most deprived populations"), relative to the practices open at that date, so not compared across dates; WIMD 2025 from April 2026, WIMD 2019 before; the list, never a person. Food outlets: a count derived from the FSA list, no name or address, the area's food environment, not what anyone eats.
- **UNCHANGED:** no constitution change (v0.1.10), no new qualifier key. **NO WELSH:** pending, for Catrin. **NO VERSION BUMP.**
- **TESTS:** `tests/schema/test_practice_deprivation_and_food_outlets.py` (8). Red first on main `b3c2b99`. The seven count pins move to 219.
## awen-weave 0.2.42 — care delays and online job adverts (2026-10-16, card c1140)

- **RATIFIED** by Huw as Llys 16/10/2026 [sig:601d19a2], as written in #44: the five names and descriptions below. The job adverts reader serves every SOC group its tables carry, not narrowed to care work.
- **RELEASE:** #44 merged as `ed576fe`; this PR bumps `pyproject.toml` 0.2.41 -> 0.2.42 and nothing else in code. Tag `v0.2.42` goes on this PR's merge commit, and `publish.yml` publishes to PyPI (card c1140).

## PROPOSED, HOLD — care delays and online job adverts (2026-10-15, cards c1125/c1130/c1132; the hold as it was written, before the ruling above)

- **NOT YET RULED.** Phase 10 task 10.4 and exit 4. Licence rows declared: StatsWales Pathways of Care Delays `REQ-arloesidolgellau-9fdd66` (countersigned 12/10/2026) and ONS labour demand by SOC 2020 `REQ-arloesidolgellau-f89d55` (countersigned 15/10/2026 [sig:fd1a1adc]). Huw rules the five names and descriptions before merge.
- **GRAMMAR:** a new `_CARE_DELAYS_AND_ADVERTS` group, 209 → **214**: `care_delays_count_by_provider_board`, `care_delays_days_by_provider_board`, `care_delays_count_by_residence_authority`, `care_delays_days_by_residence_authority`, `online_job_adverts_count`. Each is `int`, `multi`, `area`, `Grain.AREA`, `source_ran_at` required; the category and period ride `value_en` (the `cancer_pathway_patients_count` pattern).
- **WHY FOUR DELAYS PREDICATES:** the register row says the provider-board and residence-authority views are never mixed, summed or joined; separate names hold that rule without code.
- **DESCRIPTIONS** say: reasons nest (never add a category to its sub-reasons); a provider board's figure can include patients living outside its area; adverts, not vacancies; an ONS `[x]` is not a zero and is never filled.
- **UNCHANGED:** no constitution change (v0.1.10), no new qualifier key. **NO WELSH:** pending, for Catrin. **NO VERSION BUMP:** the release (0.2.42) is 01 October Seat 1's.
- **TESTS:** `tests/schema/test_care_delays_and_job_adverts.py` (13). Red first on main `448c7b4`. The six count pins move to 214.

## awen-weave 0.2.41 — the eleven CIW care home predicates (2026-10-14, c1055; NOT merged, tagged or published)

- **RULED by Huw [sig:7d9c7466]:** section 2 of `PROPOSAL-care-home-predicates-2026-10-14.md` (awen-shared, as merged in #809). The 11 predicates are approved, `care_home_supports`' six terms are enforced, and the as-of date of a rating is `source_ran_at` only (the extract has no inspection or rating date column). Licence: REQ-arloesidolgellau-ede820, countersigned [sig:a0ef1cd8].
- **GRAMMAR:** a new `_CARE_HOMES` group, 198 → **209**: `care_home_urn` (text, multi), `care_home_type`, `care_home_sub_type`, `care_home_supports` (text, multi), `care_home_max_places` (int), `care_home_language`, `care_home_website`, `care_home_rating_well_being`, `care_home_rating_care_support`, `care_home_rating_leadership_management`, `care_home_rating_environment`. Each applies to `building` at property grain (the service address UPRN), single unless named multi.
- **DESCRIPTIONS:** values are CIW's verbatim. `care_home_max_places` is registered capacity, never occupancy. Each rating is as published in CIW's extract at `source_ran_at`, not an inspection date.
- **CLOSED LIST:** `CARE_HOME_SUPPORTS` (dementia, mental health, learning disability, short breaks/respite, physical disability, younger adults up to 25) is the `care_home_supports` enum and joins `VALUE_CHECKED_PREDICATES`, as `nhs_org_role` did.
- **UNCHANGED:** no constitution change (v0.1.10), no new qualifier key (`source_ran_at` and `semantics_caveat` already exist); `url` and `inspection_date` are not touched. **NO WELSH:** every new `description_cy` is pending, for Catrin.
- **TESTS:** `tests/schema/test_care_home_predicates.py` (45). Red first: it failed to collect on main `53b9a56`. The five count pins move to 209.
- **NOT PUBLISHED.**

## awen-weave 0.2.40 — `nhs_org_role` gains `service` (2026-10-14, c1039; NOT merged, tagged or published)

- **RULED by Huw as Llys 14/10/2026 [sig:81e81fa4]:** option B of `PROPOSAL-nhs-org-service-role-2026-10-14.md` (awen-shared#820, card c1029).
- **HUW'S READING OF `nhs_org`:** SCH-ENTITY-001's `nhs_org` means an NHS organisation identified by its ODS code. GP practice, site and health board are examples, not an exhaustive list. So the closed role list, which lives only in awen-weave, widens here with **no constitution change** (v0.1.10 untouched).
- **GRAMMAR:** `NHS_ORG_ROLES` (and so `nhs_org_role`'s `constraint_json` enum, enforced through `VALUE_CHECKED_PREDICATES`) becomes `gp-practice`, `site`, `health-board`, **`service`**. The description defines it: an NHS body with its own ODS code that delivers care but holds no registered patient list (for example an urgent primary care centre), never counted as a GP practice. Predicate count unchanged at 198.
- **NO WELSH:** `description_cy` stays pending, for Catrin.
- **COUNTING PRACTICES:** nothing in awen-weave counts practices. Counts are made by producers and consumers (Lludd's builders; the later catalogue card that emits services; any read-back), and each must filter on `nhs_org_role = gp-practice`.
- **TESTS:** `tests/schema/test_nhs_org_service_role.py` (10). Red first: the 4 service tests failed on main `9fd4157`, and the 6 controls (unknown roles refused, the rest unchanged) passed. `test_nhs_org_0_1_10.py`'s pinned tuple moves.
- **NOT PUBLISHED.** Premises for the 11 services are a later catalogue card.

## awen-weave 0.2.39 — the eight WIMD 2025 domain ranks (2026-10-14, c1012; NOT merged, tagged or published)

- **RULED by Huw [sig:0c677900]:** option A of `PROPOSAL-wimd-domains-grammar-2026-10-14.md` (awen-shared, card c1007). It answers the question the 10/10 ruling Q5 [sig:b1dc51f4] deferred, on the one-predicate-per-thing pattern of Q3 [sig:1451bb92].
- **GRAMMAR:** a new `_WIMD_DOMAINS` group, 190 → **198**: `deprivation_domain_rank_income`, `_employment`, `_health`, `_education`, `_access_to_services`, `_housing`, `_community_safety`, `_physical_environment`. Each is `int`, `single`, `area`, `Grain.AREA`, 1 = most deprived among Wales's 1,917 LSOAs.
- **DESCRIPTIONS** say: WIMD 2025, LSOA 2021; a rank, not a score; not to be summed or averaged into an overall rank (that is `deprivation_rank`); not comparable with WIMD 2019 or earlier.
- **UNCHANGED:** `deprivation_rank` stays the overall rank (Q4 [sig:563f0c3c]). No qualifier key, no constitution change (v0.1.10).
- **NO WELSH:** every new `description_cy` is pending, for Catrin.
- **LICENCE:** REQ-arloesidolgellau-069104 (wimd-2025, OGL v3), no new act.
- **TESTS:** `tests/schema/test_wimd_domains.py` (27). Red first: all 27 failed on main `d85e5d1`. The four count pins move to 198.
- **NOT PUBLISHED.** The catalogue reader is a later card.

## awen-weave 0.2.38 — `population_projection` names sex and single-year age (2026-10-14, c0991; NOT merged, tagged or published)

- **RULED by Huw 13/10/2026 [sig:105df4ca], Q1 and Q2,** on `PROPOSAL-wg-projections-age-sex-2026-10-12.md` section 3 (awen-shared): amend `population_projection`'s description through the one gate so `value_en` / `value_cy` name the sex and the single-year age, as `registered_patients_count` names sex and age band (the 0.2.30 precedent). Today's Persons / all-ages claims keep `value_en` 'All ages' byte-identical; the rest write `'<Sex>, <Age>'`.
- **DESCRIPTION ONLY:** "for the age band named in value_en / value_cy" becomes "for the sex and single-year age named in value_en / value_cy ('<Sex>, <Age>', e.g. 'Female, Age 47'; 'All ages' alone is persons, all ages, the total)". The rest of the definition stands.
- **NO QUALIFIER KEY, NO CONSTITUTION CHANGE:** `scenario`, `horizon` and `baseline` stay the required qualifiers; type, cardinality, `applies_to`, grain and the pending Welsh are unchanged; constitution v0.1.10 untouched. Predicate count stays 190.
- **TESTS:** `tests/schema/test_population_projection_sex_age.py` (5). Red first: 4 failed on the old wording, and the control (nothing but the description moves) passed.
- **NOT PUBLISHED:** PyPI is a later card; so are the catalogue reader and the box rebuild (the ruling's build order).

## awen-weave 0.2.37 — NHS organisations as subjects, with constitution 0.1.10 (2026-10-13, c0944; ratified and tagged, re-pinned c0970)

- **RATIFIED by Huw as Llys 13/10/2026 [sig:68d29e12]; constitution v0.1.10 tagged on b2e9511, and the vendored tree re-taken from the tag (card c0970).** Step 1 of `IDR-006 Awen/PROPOSAL-nhs-organisation-subject-kind-2026-10-10-r2.md`, under its rulings of Llys 10/10/2026 (Q1 [sig:8f0740b4], Q2 as amended [sig:3cc4cb54], Q3 [sig:dc513d4d], Q4 [sig:02dd6f4c], Q5 [sig:cc120f20]). The plain-words page is `IDR-006 Awen/PROPOSAL-nhs-org-step1-grammar-2026-10-13.md`.
- **ENTITY TYPES 12 → 14:** `nhs_org` and `cluster`, both `Grain.NOT_SPATIAL`; the DDL CHECK follows.
- **GRAMMAR:** a new `_NHS_ORG` group, 182 → **190**: `nhs_org_role` (closed domain gp-practice / site / health-board, joins `VALUE_CHECKED_PREDICATES`); the five location claims `premises_point` (geom, `semantics_caveat` required), `premises_postcode`, `premises_in_lsoa`, `premises_in_authority`, `premises_in_health_board`; `run_by` and `in_cluster`. All on `nhs_org` only, all `not_spatial`, all single.
- **WHY NOT `gp_location` WIDENED, as r2 section 3 step 1 said:** the registration rule refuses a predicate on both a place kind and a `not_spatial` kind. The existing GP predicates stay on `building` and `town`, untouched.
- **Q3:** `premises_in_health_board` (containment) and `run_by` (governance) are false friends both ways, plus `operated_by` → `run_by`; `validation.ENTITY_REF_SHAPES` refuses a reference of the wrong kind.
- **Q4:** `validation.org_subject_errors` refuses a bare or mistyped subject on these predicates, and `validate_entity` refuses a bare `nhs_org` or `cluster` id. No existing predicate is touched.
- **CONSTITUTION:** vendored from awen-constitution `f2343f1` (branch `c0944-nhs-org-cluster`, UNTAGGED); `CONSTITUTION_VERSION`/`TAG` 0.1.10. CI's drift job needs tag `v0.1.10`, so it reds until Huw tags (the 0.2.26 precedent).
- **NO WELSH:** every new `description_cy` is pending.
- **TESTS:** `tests/schema/test_nhs_org_0_1_10.py` (collection error on main, green here); the four count pins move to 190; `test_the_package_pins_constitution_0_1_9` retires. Suite 527 passed with `AWEN_CONSTITUTION_DIR` at the 0.1.10 tree; drift clean against it; `scripts/check.sh` clean.

## awen-weave 0.2.29 — the Lludd dialysis grammar decisions (2026-10-05, c0481; NOT merged, tagged or published)

- **ACCEPTED BY HUW AS LLYS 05/10/2026 [sig:75935d1b]:** the decisions of `PROPOSAL-lludd-dialysis-grammar-2026-10-05.md` sections 3-4 (Awen-Weave/lludd `docs/`, #7 at `c91aebe`), as recommended.
- **GRAMMAR:** a new `_LLUDD_DIALYSIS` group, taking 156 → **159** predicates:
  - G1 `service_provided`: `building`, `text`, `multi`, `Grain.PROPERTY`, closed list haemodialysis-main-unit / haemodialysis-satellite-unit / home-therapies-training;
  - G2 `operated_by`: `building`, `text`, `single`, `Grain.PROPERTY`; the value is the operator's ODS organisation code, its name in `value_en`;
  - G3 `population_share_within_travel_time`: `area`, `real` (a fraction 0-1), `multi`, `Grain.AREA`, `source_ran_at` and `travel_mode` required; labelled ODbL when Valhalla-derived, in its description.
- **A-1:** `ods_code` and `operational_status` descriptions now say "an ODS-coded organisation or site" instead of a practice. Type, cardinality and `applies_to` are unchanged, so LL01 and `gp-locations` claims are unchanged.
- **CLOSED DOMAIN:** `service_provided` joins `validation.VALUE_CHECKED_PREDICATES`, as `decision_outcome` did (confirmed by the coordinator on c0481, on [sig:75935d1b]). Every other `constraint_json` stays unenforced.
- **FALSE_FRIENDS:** `current_use` → `service_provided`; `organisation` → `operated_by`; `tenant_organisation` → `operated_by`.
- **NOTHING REMOVED OR RENAMED. NO WELSH:** every new `description_cy` is pending.
- **CONSTITUTION UNTOUCHED:** vendored v0.1.9.
- **DECISION 5 (licence rows for the renal-network unit list and the ONS LSOA estimates and centroids, before any build) is not this repo's;** it sits with the register.
- **TESTS:** `tests/schema/test_lludd_dialysis_grammar.py` (12). Red first (`7a04571`, on main `2a09b09`): 9 of 12 failed and the four count pins moved to 159; the 3 that passed are controls.

## awen-weave 0.2.28 — the Open Evidence grammar decisions (2026-10-04, c0434; NOT merged, tagged or published)

- **ACCEPTED BY HUW AS LLYS 04/10/2026 [sig:a40a1dcd]:** all ten recommendations in section 3 of `PROPOSAL-open-evidence-grammar-2026-10-03.md` (Awen-Weave/open-evidence `docs/`, #4), answering question `e544a95b`.
- **GRAMMAR:** a new `_OPEN_EVIDENCE` group, taking 148 → **156** predicates:
  - G1 `decision_grant_share` and G9 `median_price_paid_gbp`: `area`, `real`, `multi`, `Grain.AREA`, `source_ran_at` required;
  - G2 `in_flood_zone` (building and site, single, declared domain FZ1/FZ2/FZ3), G3 `within_article_4_direction` (building, site and area) and G4 `near_listed_building` (building and site): `Grain.PROPERTY`, `source_ran_at` required;
  - G5 `policy_cited`, G6 `cites_decision` and G7 `appeal_reference`: event identifiers, `NOT_SPATIAL`.
- **NOT MINTED:** G8 `main_issue` and G10 `hmo_share` (deferred by the ruling).
- **P-1:** `conservation_area` and `listed_grade` also bind to `site`. `listed_id` does NOT (decision 8b: it is returnable).
- **P-2:** `decision_outcome` gets `constraint_json` {granted, refused, split, withdrawn} and joins `validation.VALUE_CHECKED_PREDICATES`, so `validate_claim` refuses an off-domain value such as an appeal's `dismissed`. Mac 6's estate search (04/10) found every held value inside the domain (granted 1928, refused 258, withdrawn 89). `predicates.decision_outcome_to_mhclg()` maps to MHCLG's binary `grant | refuse` at export (split and withdrawn → None). The authority's own wording travels in `semantics_caveat`.
  - **The one judgement call:** decision 7 (task 4.1, [sig:ca783ae5]) limited value checking to `source_kind`. P-2 is a later ruling on `decision_outcome` alone; every other `constraint_json` (`listed_grade`, `in_flood_zone`) stays unenforced.
- **FALSE_FRIENDS:** `flood_coverage` → `in_flood_zone` beside its existing `properties_at_flood_risk_count` entry.
- **NO WELSH:** every new `description_cy` is pending.
- **CONSTITUTION UNTOUCHED:** vendored v0.1.9; `scripts/constitution_drift.py` against tag v0.1.9 shows no drift.
- **DECISION 10 (register rows before G1/G2 are used) is not this repo's;** it sits with the register.
- **TESTS:** `tests/schema/test_open_evidence_grammar.py` (15). Red first: on main `29ca287`, 10 of 15 failed and the four count pins moved to 156; the 5 that passed are controls. The RoFRS guard in `test_grain_enforcement.py` now lists `in_flood_zone` (a flood ZONE, not a RoFRS band). Suite 438 passed; `scripts/check.sh` clean.

## awen-weave 0.2.27 — the Welsh Government allowance predicates (2026-10-02, PR #27; NOT merged, tagged or published)

- **ACCEPTED BY HUW AS LLYS 02/10/2026 [sig:dc82671f]:** every recommendation in `PROPOSAL-climate-allowances-grammar-2026-10-02-r2.md` section 6, answering Climate's grammar gap [sig:7ed42030]. The next minor after 0.2.26 (constitution v0.1.9's pair, tagged and on PyPI).
- **GRAMMAR (a one-gate grammar-addition payload):** a new `_CLIMATE_ALLOWANCES` group, taking 145 → **148** predicates:
  - `sea_level_rise_allowance_m` requires scenario, horizon and baseline;
  - `peak_river_flow_allowance_pct` and `rainfall_intensity_allowance_pct` require `horizon` only, because the source states no scenario or baseline for those tables;
  - all three are `area`, `multi`, `Grain.AREA`.
- **FALSE_FRIENDS** pairs `sea_level_rise_m` and `sea_level_rise_allowance_m` both ways. `sea_level_rise_m` itself is unchanged.
- **NO WELSH:** every `description_cy` is pending, so Climate cannot emit these until attested (NWC-WLM-001).
- **CONSTITUTION UNTOUCHED:** vendored v0.1.9 is unchanged; `CONSTITUTION_VERSION`/`TAG` stay 0.1.9.
- **THE TALLY IN `predicates.py` NOW NAMES `source_kind`** (+1 inside `_SOURCE`, 0.2.26), which 0.2.26 had not added: 144 + 1 = 145, + 3 = 148.
- **What waits for v0.1.10, and what stays blocked:** `design/climate-allowances-v0.1.10-and-blocked.md`.
- **TESTS:** `tests/schema/test_climate_allowances.py` (9). Each of these reversals turns at least one test red:
  - requiring a scenario on an uplift;
  - widening `sea_level_rise_m` to `area`;
  - dropping the false-friend pair.

## awen-weave 0.2.26 — constitution 0.1.9: `source_kind` (2026-10-02, phase 4 task 4.1)

- **RULED BY HUW AS LLYS 02/10/2026 [sig:ca783ae5]** on task 4.1 (placement A, Llys 01/10/2026). This is the paired minor for constitution v0.1.9 (awen-constitution PR #3). 0.2.26 was the next free minor when cut: there is no `v0.2.26` tag, and PyPI's latest is 0.2.25.
- **`source_kind`**, the ninth predicate on `source` (text, single, `NOT_SPATIAL`). Its `constraint_json` is **built from the vendored `SCH-ENTITY-001 $defs.source_kind`** (`predicates.SOURCE_KINDS`), not typed here, and a malformed vendor copy fails at import. Registry 144 → 145.
- **The value check**: `validate_claim` refuses an off-domain `source_kind` value. This is for `source_kind` only (`validation.VALUE_CHECKED_PREDICATES`, decision 7). Every other `constraint_json` (for example `listed_grade`) is exactly as unenforced as before; that gap is measured separately. The check reads the PredicateDef's own constraint, so a DB-loaded registry is honoured. Porth's `constitution_validate` does **not** refuse an off-domain value (Class A pass N1).
- **Welsh**: `description_cy` is `CY_PENDING`, never self-attested. Under the Llys ruling of 31/08/2026 that makes `source_kind` unemittable by a bilingual-parity instance until a tutor attests it. That is on exit 3's path, not the tag's (pass N3).
- **Vendored at the v0.1.9 PR head** (`f6c86e9`). Only `claim.schema.json` (description text) and `entity.schema.json` (`$defs`) changed; the other four schemas are byte-identical. **Re-checked at the tag (03/10/2026):** `git archive v0.1.9` (tag object `ddee132` on `6942fd3`, the #3 merge) is byte-identical to the vendored `schema/` and `VERSION`. `PINNED.json` now records `commit` `6942fd3…` and `vendored_from` `git archive v0.1.9`.
- **Tests**: `tests/schema/test_source_kind_0_1_9.py` (18) was red first, 16 failed and 2 passed on 0.2.25; the 2 that passed are controls that already held. The suite is 414 passed with `AWEN_CONSTITUTION_DIR` at the v0.1.9 tree. The three 144 counts move to 145. `test_vertical_datum_0_1_8.py`'s exact `== 0.1.8` pin retires to `>= 0.1.8` (pass N4: only the current release's test pins the version).

## awen-weave 0.2.25 — the porth default leaves the craidd Pi (2026-10-01, dispatch 502)

- **RULED BY HUW AS LLYS 01/10/2026:** estate code stops defaulting to the craidd Raspberry Pi; dispatch 498 found three defaults still dialling its tailnet porth. **Corrected ~12:20Z the same day: the Pi stays on** — it holds the original Dolgellau Town Dataset — so there is no power-off step.
- **ONE CONSTANT, THREE CALLERS.** `craidd.validation_gate.DEFAULT_PORTH_URL` was `http://100.68.238.84:8081/mcp`; it is now `https://porth.awenweave.com/mcp`, read from awen-porth `deploy/mythic/Caddyfile:22` (the vhost) and `deploy/mythic/smoke-porth.sh:20` (`/mcp`). `PorthValidator`, `default_gate()`, and the `--porth-url` defaults of `cli/craidd_snapshot.py` and `cli/craidd_return.py` all read it. Measured before the change: the box porth answers this `PorthValidator` and serves constitution 0.1.8 at `2199bbd`, the same pin vendored here.
- **INDIRECT CALLERS:** eight `default_gate()` calls in awen-source-catalogue (`scripts/build_layer_snapshot.py` and the alc, epc, flood, gazetteer, gp, planning and uprn snapshot modules) take the same default, so they move with this release and need no code change.
- **GUARD:** `tests/craidd/test_no_pi_default.py` (8) checks the constant, both signature defaults, both CLI `--porth-url` defaults as parsed, and every `.py` under `src/` and `client/` for a Pi marker. Mutation-checked: restoring the Pi constant reds 7 of 8; hard-coding the Pi in one CLI reds 2.
- **NOT HERE:** the `/srv/town-dataset` path defaults and the "(Pi) git add" hint in `craidd_return.py` (dispatch 498 list B); tref's unused `DEFAULT_PORTH_URL`; docstrings in tref, egni and awen-source-catalogue that still name the Pi URL.

## awen-weave 0.2.24 — constitution 0.1.8, the bundle (2026-09-26, dispatch 428)

- **RULED BY HUW AS LLYS 26/09/2026 [sig:c8426dc4]:** Option C of Climate's tide-level proposal with every amendment of the 424 pass, bundled into constitution 0.1.8 with dispatch 417's `geometry_basis` value and dispatch 381's `verification_method` value (B3); all five station water predicates `multi` (B4).
- **GRAMMAR.** `tide_level` (real, `station`, `multi`, `Grain.PROPERTY`, `description_cy` pending) joins `_HYDROLOGY`; 143 → **144** predicates. `water_level` gains `required_qualifiers=("vertical_datum",)` and its description drops "or mAOD where datum-referenced". `water_flow`, `water_level`, `rainfall`, `groundwater_level` move `single` → `multi`, matching the 06/08 ratified text.
- **QUALIFIERS.** `vertical_datum` CLOSED {`ordnance-datum-newlyn`, `chart-datum`, `local-stage-datum`, `unstated`}: 23 → **24** keys, 9 → **10** closed domains. `VERIFICATION_METHODS` += `sensor-measured`; `GEOMETRY_BASES` += `field-placed-witnessed`.
- **WHERE IT IS ENFORCED (N1):** here — `validate_claim` via `required_qualifiers`, so `craidd.validation_gate` and every snapshot builder. **Not** by the constitution schema or porth's `constitution_validate` (the `travel_mode` precedent).
- **`unstated` ONLY FROM THE PUBLISHER (N3):** `craidd/schema/vertical_datum.py` — `UNIT_TO_DATUM` (`mAOD`→ODN, `mASD`→local stage, `mACD`→chart, `m`/`---`→unstated), exact match, an unknown unit raises `UnknownUnit` rather than guessing. The snapshot manifest's `counts.vertical_datum` reports every value (`unstated` included) for any layer with level claims, and is absent otherwise, so existing manifests are byte-identical.
- **DRIFT (N2):** the existing `scripts/constitution_drift.py` covers the new key and domains with no code change; five round-trip fixtures added, and mutation tests prove it reds when the schema loses any of the three ruled values or the key.
- **VENDORED** `constitution_vendor/` at v0.1.8 (`2199bbd`, byte-identical to `git archive`); `CONSTITUTION_VERSION`/`TAG` 0.1.8. Suite **388 passed** (346 before; +42 in `tests/schema/test_vertical_datum_0_1_8.py`). Drift clean against the 0.1.8 tree.
- **CI's drift job checks the constitution out at tag `v0.1.8`, which does not exist until the constitution PR is merged and tagged** — so it is red on this PR until then, by construction. Re-run it after the tag.
- **NOT HERE:** Welsh forms (pending placeholder; Climate cannot emit `tide_level` or `water_level` until attested, NWC-WLM-001); no catalogue module emits hydrology yet; the 19/09 question's cure is the Climate seat's (B1).

## Proposed `SCH-BATCH-001` — the Prawf batch commitment, landed as a proposal (2026-09-23, Dispatch 381)

- **RULED BY HUW AS LLYS 23/09/2026, `IDR-006-9D914F`:** validate both sensor schema drafts against the live 0.1.7 grammar first, then land the batch-commitment structure. The deadline is physical — a record sealed after the fact is provable unchanged only since sealing, so every reading taken before this exists is permanently second-class evidence.
- **VALIDATED FIRST.** `validate_claim` (origin/main `88e88f0`, vendored 0.1.7) and served porth 0.1.7 (`9112ce0`) agree: `binding=measured` + `verification_method=on-site` valid; `sensor-measured` refused by the enum; the witnessing qualifiers reuse cleanly. **The claim delta at 0.1.7 is still exactly one enum value** — and it is NOT landed here.
- **LANDED VERBATIM** at `design/proposed-schemas/prawf-batch-commitment.schema.json` (sha256 `47a22329…c379`, pinned by test). Rule id proposed, **not allocated**. Nothing written into `awen-constitution` or `constitution_vendor/`.
- `tests/schema/test_batch_commitment_proposal.py` (11) holds the design points: per-device `stamp_id`+`stamp_version` required, per-reading verification tally, empty window valid without witness, closed shape. Mutation-checked: dropping `stamp_version` from `required` reds two tests. Suite **346 passed** (335 before).
- **NOT HERE:** `SCH-DEVICE-001` (waits on the `geometry_basis` card; its `co_signed_by` does not mirror the claim grammar's `co_signed_by ⇒ field_session_id` dependency — recorded, not repaired), the inferred class, and items 4–7 of the 12/07 sequence.

## `alc_grade` supersedes its backfill entry — AWE-004 read-contract (2026-09-12, **0.2.23**)

- **ONE PREDICATE, ONE ENTRY.** The 2026-07-27 backfill sweep registered `alc_grade` off the published data while this branch was open; this lands the **pinned AWE-004 read-contract definition** (2026-07-18) and **removes** the backfill entry rather than leaving it beside it — *a second entry under the same name would shadow silently*. Registry count is **unchanged at 143**, asserted, and `alc_grade` appears exactly once.
- **WHAT THE NEW ENTRY ADDS:** the bilingual gloss, and the two qualifiers the live emitter already sends (`alc_predictive_wales.py`: `verification_method`, `semantics_caveat`). Same name, value type, cardinality, entity type **and grain**.
- **THE GRAIN SURVIVED THE REBASE UNCHANGED: `area`**, and it was evidenced the same way on both sides — `awen-source-catalogue/spines.py` declares `"alc-predictive-wales": "gazetteer"`, the place/GSS spine, never the UPRN spine. Read off the catalogue's declaration (task 8.6's method), not inferred from the name.
- **REBASED ONTO 0.2.22 AND THE RESOLUTION IS RECORDED**, because it was not mechanical. Two conflicts in `predicates.py`: the first kept 8.6's `finest_grain` on the *preceding* predicate while taking this PR's deletion of the `alc_grade` entry; the second **took `main` whole** — this PR had re-pinned the interim digest at 142, and task 8.6 deleted the interim block entirely, so there was nothing left to re-pin. Both conflicts in `test_grain_enforcement.py` took `main`: this PR's three interim tests reference symbols 8.6 removed.
- Suite **335 passed** (334 before). `description_cy` is flagged pending tutor attestation, as the branch wrote it.

## Task 8.6 — every predicate carries an evidenced grain (2026-09-12, **0.2.22**)

- **ALL 143 DECLARED: 74 `property`, 25 `area`, 44 `not_spatial`** — and the 44 matches the coordinator's independently measured non-spatial count exactly. Evidence: **33** `catalogue-spine`, **22** `module-read`, **88** `subject-declared`, with **39** rows honestly carrying *"none found — subject-declared only"*.
- **THE INTERIM IS DELETED.** `INTERIM_UNDECLARED`, its digest pin and `validation.py`'s exemption branch are gone; `_assert_grain_declarations` refuses any undeclared grain **at import**. There is no longer a list a writer could append a name to.
- **A LAYER'S SPINE IS NOT ALWAYS ITS SOURCE'S FINEST GRAIN.** The five `gp-locations` predicates sit on a gazetteer (area) spine but bind to one ODS practice as `building` (`gp_locations.py:190`). Measured: with `area` those claims are **refused**; with `property` they are legal.
- Evidence pack for Huw's exit-6 attestation: `IDR-006 Awen/EVIDENCE-8.6-grain-backfill-2026-09-12.md`, sha256 `e3318af10c62798825ca32b6cfd2f0951c318d5407dbbd53b35e0767dd47a563`. **Exit 6 is attested by Huw, not by the seat.**

## Grain enforcement at registration — phase 8, tasks 8.1–8.5 (2026-09-12, **0.2.21**)

- **THE RULE.** A predicate declares the finest grain its SOURCE supports (`PredicateDef.finest_grain`); a claim may be at that grain or **coarser, never finer**; a predicate registered with **no** grain is **refused — absent is not a wildcard**. Accepted by Huw as Llys 25/08/2026 `[sig:e61b92b3]` on `IDR-006 Awen/GRAIN-ENFORCEMENT-grammar-proposal-2026-08-19.md`; PHASES.yaml phase 8.
- **The value set is THREE, ruled by Huw as Llys 12/09/2026** (`RULING-to-199-seat-grain-value-set-2026-09-12.md`, `[sig:00fa9f13]`): `property` finer than `area` for spatial subjects, plus `not_spatial` for predicates whose subjects are not places (`event`, `tenancy`, `source`, `research_question` — 44 of the 143). `station` / `coastal_cell` subjects sit at the `property` end. The ORDER is defined over the spatial pair and is encoded as an order, not as interchangeable strings — **a fourth value is a ruling, not an edit**, which is why the enumeration and the entity-type map live in ONE module (`src/craidd/schema/grain.py`) and no caller holds a classification of its own.
- **Registry tier, not Tier-1 — verified, not assumed.** The constitution's qualifier key set is closed at 23 with `additionalProperties: false` (v0.1.7), so a per-CLAIM grain field would be a constitution change; grain sits on the PREDICATE, which is an open registry. `constitution_drift.py` runs clean against the pinned v0.1.7 after the change — **no re-vendor, no lockstep**.
- **Enforced ON THE REGISTRATION PATHS, not in a module a caller may skip** (task 8.5, the 26/07 lesson): `validate_predicate_def` (both refusals), the **import-time invariant** in `predicates.py` (`_assert_grain_declarations` — a predicate added straight into the module reaches no validator and is still refused), `craidd-init` (the only code path that writes a `predicate` row), and `validation_gate.grammar_violations` (the path EVERY snapshot builder on the estate takes). **Found and fixed in passing:** `validate_seed_predicates()` iterated the tuple bound into `validation.py` while `craidd-init` built its INSERT rows from the tuple bound into its own module — the same object only by coincidence of import order. It now takes the set it is asked about and `craidd-init` passes the very tuple it writes.
- **Two refusals at registration.** No grain; and a grain the predicate's own `applies_to_types` contradicts — an AREA-grain source that accepts `building` subjects is a standing permission to emit property-grain claims from an area-grain source, which is exactly the `alc-predictive-wales` fault, now caught at registration rather than at build.
- **Coarser stays legal and is tested** (task 8.4): a property-grain source rolled up to an `area` subject registers untouched. A guard that refused legitimate aggregation would break every roll-up in the estate and be deleted by the next person.
- **THE INTERIM, NAMED RATHER THAN IMPLIED.** All **143** registered predicates carry `Grain.UNDECLARED` until task 8.6 evidences each against its source. They are grandfathered by a frozen list (`INTERIM_UNDECLARED`) **pinned by digest so it can only ever shrink** — a new predicate cannot be waved through by adding a line. `undeclared_predicates()` reports what is outstanding, and the gate returns `finest_grain` in its `unchecked` tuple, so nobody can state the rule is fully enforced while 8.6 is owed. An undeclared grain is **unchecked, not refused**: every claim on the estate cites one of the 143 and every snapshot builder runs through that gate, so refusing would have hard-stopped every build between 8.5 and 8.6.
- **Also corrected:** the import-time tally in `predicates.py` said "115 distinct names expected" and counted the groups to 139 against a real 143. The four it missed were added INSIDE two existing groups (2 DESNZ 09/08, 2 Welsh heritage 11/08) rather than as new groups, so no line the tally mentioned changed. Tally kept and brought to 143 — it is the file's provenance.
- **VERSION: 0.2.21, NOT the 0.3.0 the dispatch named — and the reason is the estate's own record, not a preference.** `constitution_drift.py::pairing_diff` compares the `0.MINOR` SERIES against `compatibility.md`, which pairs constitution 0.1.7 with awen-weave `0.2.17`; at 0.3.0 the CI drift job went **RED** (run 34689981994). It cannot be fixed on this side: the workflow checks the constitution out **at the pinned tag `v0.1.7`**, so a `compatibility.md` edit on constitution `main` is invisible to it, and moving the pin for a prose-only row is exactly what `compatibility.md` forbids (“the pin moves only when SCH-*/VOC-*/POL-* change, not on prose-only constitution bumps”). **And `0.3` is the estate's reserved breaking boundary, deliberately**: five repos pin `awen-weave…,<0.3` — `awen-source-catalogue` (>=0.2.17), `awen-core` (>=0.2.13), `instance-kit` (>=0.2.12), `tref` (>=0.2.12), `maes` — and the 0.1.5/0.1.6/0.1.7 rows each say *“Minor (not major) bump deliberately”*. In this estate's practice a registry-tier addition — a new entity type, two new qualifier keys — took 0.2.13, 0.2.14, 0.2.17. **0.3.0 is not an awen-weave minor here; it is a five-repo pin migration plus a released-tag problem.** Raised for Huw rather than taken.
- Suite **329 passed** (305 before), discipline harness green, constitution drift clean at 0.2.21. Tasks **8.6 (backfill) and exits 6/8 remain open**.

## Constitution 0.1.3 re-pin (2026-07-12, PR in flight)
- **Llys released combined 0.1.3** (2026-07-12): SCH-CLAIM-001 `semantics_caveat` (14→15, standard tier, additive) + four foundational-clause activations (ADJ-RETURN-001, ADJ-ROYALTY-001, RIGHTS-MHI-001, ALIGN-S80-001). Constitution `main` + tag `v0.1.3` pushed (commit `42bb25d`). awen-weave mirrors: `qualifiers.py` QUALIFIER_KEYS 14→15; `validation.py` treats `semantics_caveat` as a non-empty string (free text — mirrors `cache_snapshot_id`, not `verified_at`'s ISO check); `CONSTITUTION_VERSION`/`TAG` **0.1.0→0.1.3** (first machine-layer re-pin — the model actually moved); S1 offline-gate schemas at `src/craidd/constitution_vendor/` re-vendored to v0.1.3 @ `42bb25d` (else the offline snapshot gate would reject a `semantics_caveat` claim live porth accepts); **package 0.2.0→0.2.1** (honest pairing for the moved machine layer). Full suite **255 passed** — the two previously-failing `test_constitution_drift` tests are now green at 0.1.3. Porth re-vendored to v0.1.3 in lockstep (its own PR). Lesson: a machine-layer release re-vendors porth AND this offline gate together.

## S1 — Federation spine (2026-07-11, in working tree, not yet committed)
- **Deliverable A — snapshot builder** (`src/craidd/snapshot.py`): materialises a governed dataset into `snapshot-<iso>/{manifest,place-anchors,claims,stamps}.json`. Every record is `constitution.validate`-clean before anything is written; fail-loud with the full violation list and **no partial snapshot** on any invalid record. Deterministic output (sorted keys, stable ordering) so a committed snapshot diffs meaningfully.
- **Deliverable B — stamp emitter** (`src/craidd/gazetteer.py`): reuses the core `provenance_stamp` (no hand-rolled stamp) to emit one SCH-FEDERATION-001 stamp per federated read, plus `place_anchor()` (SCH-PLACEANCHOR-001) and `federated_name_claim()` (SCH-CLAIM-001 carrying `binding=federated` + `federated_from` + `source_ran_at`, derived from the same `SourceOfRecord` so stamp and claim can't drift). `source ran_at_utc` read from the source, never re-derived (verify-not-recall); `federated_utc` ≠ `ran_at_utc`.
- **`ran_at_utc` resolution order + self-declaring basis** (`src/craidd/ran_at.py`, reusable across every source): (1) the source's `run-manifest.json` `ran_at_utc` if it emits one → basis `run-manifest`; (2) else the source repo's **git HEAD commit time** (a real recorded source fact, verify-not-recall — not the builder's clock) → basis `git-head-commit`; (3) else **fail-loud**. The basis is declared in the stamp's `notes` free-text (`"ran_at_utc basis: …"`) so a Craffter can see whether the timestamp is authoritative or a proxy — no new Tier-1 property (SCH-FEDERATION-001 untouched). Git commit time can drift from actual build time, so an authoritative manifest is preferred once a source emits one.
- **Deliverable C — async request queue** (`src/craidd/queue.py`): the `requests/{inbox,claimed,done}` directory contract + the §6 request schema + a reader stub that lists/parses/validates inbox items; `claim()`/`mark_done()` lifecycle wired for S6.
- **Validation gate** (`src/craidd/validation_gate.py`): one `Validator` seam, two backends — `PorthValidator` (live MCP `constitution.validate`/`.version` on craidd `:8081`, the canonical build-time gate) and `SchemaValidator` (offline, vendored machine-layer schemas at `src/craidd/constitution_vendor/`, pinned tag). `default_gate()` prefers porth, falls back to offline. Manifest pins the **live** constitution version read from porth at build time (0.1.2), not a hardcode.
- **First target** (`src/craidd/readers/dolgellau.py` + `cli/craidd_snapshot.py`): the Dolgellau gazetteer reader materialises place-anchors from the Town Dataset buildings (UPRN + geometry + labels; `county_gss`=Gwynedd W06000002; ward/community/lsoa null until Lleolydd coverage). `craidd-snapshot dolgellau-gazetteer` runs it on craidd.
- **Proven live**: all three record kinds validate `valid=true` against live porth (constitution 0.1.2); a federated claim missing `source_ran_at` fails loud (confirmed against porth AND offline). Committed sample: `samples/dolgellau-gazetteer/snapshot-20260711T000000Z/` (3 anchors / 4 claims / 1 stamp, built from real craidd data, validated by live porth). 14 spine tests green (full suite 247 passed; the 2 `test_constitution_drift` failures are the pre-existing 0.1.0-pin vs local-0.1.2-tree gap, unrelated).
- **Delivery = committed-to-repo** (resolved 2026-07-11, not a static craidd endpoint for the first proof): `craidd-snapshot` writes straight into the tracked path `snapshots/dolgellau-gazetteer/<snapshot-id>/` (its `--out` default, computed from the running checkout — no external dir to copy in), pushed as `huw-awenweave`. CHI's `pull_tref.py --snapshot <dir>` points at the checked-out snapshot; a static endpoint is the later transport-hop option. The real-craidd-data sample already lives at that path, so CHI can prove the S2 loop against it now; the live re-emit is a freshness/repeatable-run formality, not a blocker. (The `samples/` dir now holds just the queue-contract example.)
- **Next for S1**: Huw deploys to craidd (`git pull` + `pip install -e .`); runs `craidd-snapshot dolgellau-gazetteer` (defaults into the committed path); `git add snapshots/ && git push`; appends the deploy signal (draft staged at `SharedData/DRAFT-s1-deploy-signal-2026-07-11.md`); **hands S2 to the CHI chat** (`pull_tref.py` consumes the snapshot; handover in `NEXT-STEPS-2026-07-10-S2-tref-consumer.md`). §9 non-blocking open (signalled to ARL-021): the Town Dataset to emit its own `run-manifest.json` (built_utc + inputs) so stamps carry an authoritative run time rather than the git-HEAD-commit proxy — `resolve_ran_at` picks it up automatically once present.

## What works (framework, pre-S1)
- Framework extracted (Brief 1 ✓)
- **v0.2.0 published to PyPI** ✓ — `pip install awen-weave==0.2.0`; Phase 2.1 `federated` binding + provenance contract in core (`craidd.federation`); 234 tests green
- **v0.1.0 published to PyPI** ✓ — `pip install awen-weave`
- **v0.1.1 published to PyPI** ✓ — `pip install awen-weave==0.1.1`; clean-venv smoke test on the Dolgellau Pi (Python 3.13.5) confirms `address.description_cy == 'cyfeiriad post'` and zero remaining `CY_PENDING` across all 60 predicates
- CI check workflow green ✓
- **Constitution drift-check ride-along** — *added to this working tree, verified locally, not yet pushed.* A CI job (`constitution-drift`) that fails loud if this package's in-code model drifts from the awen-constitution `SCH-*` it declares compatibility with (`craidd.CONSTITUTION_TAG = v0.1.0`). From constitution 0.2.0 the spec leads and this is the enforcement (compatibility.md / constitution-mcp brief §6). Two layers: an exhaustive **model diff** (entity types; confidence/status/visibility enums; the 14 qualifier keys; the 6 closed qualifier domains; both cross-rules — `co_signed_by⇒field_session_id` and `binding=federated⇒federated_from+source_ran_at`; required claim fields) and a behavioural **round-trip** (this package's validators vs the schema must agree on every fixture). Verified: passes clean on the 0.2.0 model; catches injected enum/cross-rule drift with a named finding + exit 1. Files: `scripts/constitution_drift.py`, `.github/workflows/constitution-drift.yml`, `tests/schema/test_constitution_drift.py`, `tests/schema/fixtures/constitution_roundtrip.json`, and new `CONSTITUTION_VERSION` / `CONSTITUTION_TAG` in `src/craidd/__init__.py`.
- **First downstream consumer (Dolgellau Town Dataset) now running on v0.1.0** ✓ — Pi at Arloesi Dolgellau pulled the migrated repo, installed awen-weave==0.1.0, framework imports resolve from site-packages, all 3 entry-point scripts work, operational data (51 claims / 12 entities / 60 predicates) intact through the migration. (Pi is one upgrade behind v0.1.1 — picks up the Welsh on its next `pip install --upgrade`.)

## What doesn't yet
- Namespace restructure (Option β proper) deferred to v0.2.
- BRA refactor + extraction (Brief 4) — `src/bra/` stays in town-dataset until instance-specific constants are lifted into config.

## Next
- **Push the constitution drift-check ride-along** (staged in this working tree — see "What works"). Commit + push so `constitution-drift` runs on push/PR to main. **Only remaining gate: the PAT** — if `Awen-Weave/awen-constitution` is private, add a fine-grained read-only secret `CONSTITUTION_RO_TOKEN` (contents:read on awen-constitution); else the workflow falls back to `github.token`. (The `v0.1.0` tag the workflow checks out already exists on the constitution remote, alongside `v0.1.1` — confirmed 2026-07-04, `git ls-remote --tags`. So the old "tag must exist" dependency is done.)
- **Re-pin discipline (drift check):** bump `CONSTITUTION_TAG` (`src/craidd/__init__.py`) + the `compatibility.md` pairing row together **only when the constitution's machine layer (`SCH-*/VOC-*/POL-*`) changes** — NOT on prose-only constitution releases. Worked example: constitution 0.1.1 = `SOV-TRANSFER-001 draft→active`, machine layer byte-identical to `v0.1.0`, so the pin **stays** `v0.1.0`. A re-pin is the deliberate signal that the enforced model itself moved. Convention recorded in the constitution's `compatibility.md` → "Machine-layer pin".
- **Phase 2.5 — consumers re-pin** to `awen-weave==0.2.0`: Wnion (refactor `federation.py` onto core imports — brief staged) and Dolgellau Energy `EGNI-001` (native on the core binding — note staged). Both in their own chats.
- Remaining v0.2 design questions parked: namespace restructure, BRA refactor + extraction.
- Brief 16 (Welsh place-names) — framework-module ingestion that targets this repo (not town-dataset) per the 2026-05-22 routing decision.

## Recent releases

- **2026-07-03 — v0.2.0** ✓ published — Phase 2.1: the `federated` binding + provenance contract promoted into the core (design/v0.1-schema.md §10 item 8). Additive over 0.1.1 — no API break. PyPI: <https://pypi.org/project/awen-weave/0.2.0/>. Tag: `v0.2.0`. PR #7. (Publish note: after the Huw-Lab→Awen-Weave org move the PyPI trusted publisher had to be re-registered to owner `Awen-Weave` before the workflow could upload.) New: `binding` closed qualifier domain (`asserted`/`measured`/`curated`/`derived`/`federated`, no default), `federated_from` + `source_ran_at` source-of-record keys, the federated cross-rule (fail-loud), and `craidd/federation.py` (`SourceOfRecord`, `FederatedResult`, `provenance_stamp`, `federation_qualifiers`, `now_utc`, `FederationError`). DDL shape unchanged (qualifiers travel in `qualifiers_json`; stamp in `prawf_log.payload_json`). Full suite green: **234 passed**. Unblocks Wnion's Craidd migration + Dolgellau Energy federation. _(IDR-006 Awen/phase-2/awen-weave-federated-binding-BRIEF.md)_

- **2026-05-22 — v0.1.1** — `description_cy` backfill (additive bilingual data; no API change). All 60 predicates now carry tutor-attested Welsh from Catrin Stephens' 2026-05-19 magic-link session. PyPI: <https://pypi.org/project/awen-weave/0.1.1/>. Tag: `v0.1.1`. Workflow run: 26294896889 (success). _(cowork-to-code-awen-weave-0.1.1-cy-republish.md)_

## Deferred from initial migration

- `src/bra/` (Building Research Agent) code stays in
  arloesidolgellau/town-dataset for now. Design notes for BRA ship
  in this repo (`design/bra-*`), but the implementation requires a
  refactor to lift instance-specific constants into config before
  extraction is clean. Deferred to a follow-up brief (Brief 4)
  after the v0.1 migration arc completes.

## Routing
- Cowork: ~/CoworkOutbox/IDR-006 Awen/
- Working patterns: github.com/Huw-Lab/working-patterns
- Constitution rule service: **awen-porth** (`~/Developer/awen-porth`, → Awen-Weave org) — the MCP service that serves awen-constitution (`get_rule`/`list_rules`/`validate`/`version`), pinned at `v0.1.0`. The drift-check above is its §6 ride-along on this side.
