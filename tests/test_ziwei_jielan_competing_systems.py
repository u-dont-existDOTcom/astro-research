from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "tools" / "timing_tests" / "ziwei_jielan_competing_systems.json"


class ZiWeiJielanCompetingSystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

    def test_catalogue_verifies_edition_not_annual_contents(self):
        bib = self.registry["independent_bibliography"]
        self.assertEqual(bib["catalogue"]["entry_number"],4051)
        self.assertEqual(bib["catalogue"]["pdf_page_1_based"],40)
        self.assertIn("not authenticity",bib["catalogue"]["verified_observation"])
        self.assertIn("No independently inspectable annual-table page",bib["facsimile_acquisition"]["status"])
        self.assertIn("not independently verified",self.registry["source_witness"]["annual_table_identity_status"])

    def test_historical_holding_index_verifies_institution_not_contents(self):
        r = self.registry["independent_bibliography"]["historical_holding_index"]
        self.assertEqual((r["entry_number"],r["institution_code"]),(4051,1881))
        self.assertEqual((r["entry_index_pdf_page_1_based"],r["institution_code_pdf_page_1_based"]),(136,20))
        self.assertEqual(r["institution"],"安徽省博物館")
        self.assertIn("current possession/access unconfirmed",r["status"])
        self.assertIn("not independently verified",self.registry["source_witness"]["annual_table_identity_status"])

    def test_all_twelve_branch_rules_are_covered_in_order(self):
        rows = self.registry["annual_branch_rules"]
        self.assertEqual([row["branch"] for row in rows], list("子丑寅卯辰巳午未申酉戌亥"))
        for row in rows:
            self.assertIn("source_locator", row)
            self.assertIn("lines", row["source_locator"])
            self.assertTrue(row["favorable_groups"] or row["adverse_groups"])
            self.assertIn("natal star", row["star_layer"])
            self.assertIn("target branch", row["star_layer"])
            self.assertEqual(row["empirical_status"], "not tested")
            self.assertEqual(row["scoring_status"], "not admitted")

    def test_coordinate_contract_is_distinct_and_explicit(self):
        for row in self.registry["annual_branch_rules"]:
            fields = {item["field"] for item in row["required_coordinates"]}
            self.assertEqual(fields, {
                "annual_tai_sui_branch",
                "minor_limit_branch",
                "natal_life_palace_branch",
            })
            self.assertEqual(row["brightness_lookup_id"], "jielan-per-star-branch-miao-xian")
            self.assertIn("unresolved", row["brightness_aggregation_status"])

    def test_star_groups_have_structured_birth_year_filters(self):
        for row in self.registry["annual_branch_rules"]:
            for group in row.get("favorable_groups", []) + row.get("adverse_groups", []) + row.get("additional_groups", []):
                self.assertTrue(group["stars"])
                self.assertTrue(group["outcome_paraphrase"])
                self.assertTrue(all(isinstance(x, str) for x in group["birth_year_stems"]))
                self.assertNotIn("source_text", group)

    def test_brightness_witnesses_are_separate_and_conflicts_remain_visible(self):
        witnesses = {row["lookup_id"]: row for row in self.registry["brightness_lookup_witnesses"]}
        self.assertIn("jielan-twelve-palace-grouped-star-status", witnesses)
        per_star = witnesses["jielan-per-star-branch-miao-xian"]
        self.assertEqual(len(per_star["per_star_rules"]), 22)
        self.assertTrue(per_star["known_conflicts"])
        self.assertTrue(any("午" in item["conflict"] for item in per_star["known_conflicts"]))
        self.assertIn("NOT_FULLY_NORMALIZED", witnesses["jielan-twelve-palace-grouped-star-status"]["normalization_status"])

    def test_four_transformations_strength_is_not_star_brightness(self):
        row = next(x for x in self.registry["brightness_lookup_witnesses"] if x["lookup_id"] == "jielan-four-transformations-palace-strength")
        self.assertEqual(len(row["branch_statuses"]), 12)
        self.assertIn("distinct", row["status"])
        self.assertIn("Miao/Xian", row["status"])

    def test_other_annual_timing_families_are_separate(self):
        ids = {row["rule_id"] for row in self.registry["other_timing_rules"]}
        self.assertIn("jielan-annual-operation-travel", ids)
        self.assertIn("jielan-yangtuo-overlap-and-qi-sha-recurrence", ids)
        self.assertIn("jielan-annual-qi-sha-directional-map", ids)
        three = next(row for row in self.registry["other_timing_rules"] if row["rule_id"] == "jielan-annual-three-killers-directional-map")
        self.assertEqual(len(three["cycle_group_mapping"]), 4)
        self.assertEqual(three["cycle_group_mapping"][2]["three_killer_branch_group"], ["巳","酉","丑"])
        self.assertIn("only the three-branch group is given", three["star_to_branch_assignment"])

    def test_editorial_provenance_and_nonvalidation_are_explicit(self):
        source = self.registry["source_witness"]
        self.assertIn("Wanli 9", source["edition_claim"])
        self.assertTrue(any("combined" in item for item in source["editorial_provenance"]))
        self.assertIn("pseudonym", source["colophon_counterclaim"])
        self.assertIn("not yet been directly collated", source["annual_table_identity_status"])
        self.assertIn("not empirically tested or scored", self.registry["status"])
        self.assertIn("facsimile collation pending", self.registry["status"])
        self.assertTrue(self.registry["not_admitted"])

    def test_annual_table_identity_is_unresolved_not_a_verified_1581_attribution(self):
        source = self.registry["source_witness"]
        self.assertIn("not yet been directly collated", source["annual_table_identity_status"])
        self.assertIn("questions the authenticity", source["colophon_counterclaim"])
        self.assertTrue(all("not yet been visually collated" in row["source_identity_status"]
                            for row in self.registry["annual_branch_rules"]))
        rel = self.registry["source_witness_relationships"][0]
        self.assertIn("Do not count as independent", rel["relationship"])

    def test_new_annual_limit_families_are_source_mapped_but_unscored(self):
        ids = {row["rule_id"] for row in self.registry["other_timing_rules"]}
        self.assertIn("jielan-branch-specific-limit-taboos", ids)
        self.assertIn("jielan-multi-condition-limit-overturning", ids)
        self.assertIn("jielan-24-annual-star-family", ids)
        self.assertIn("jielan-female-annual-childbirth-difficulty", ids)
        row = next(x for x in self.registry["other_timing_rules"]
                   if x["rule_id"] == "jielan-24-annual-star-family")
        self.assertEqual(len(row["primary_annual_stars"]), 12)
        self.assertEqual(len(row["additional_twelve_aliases"]), 12)
        childbirth = next(x for x in self.registry["other_timing_rules"] if x["rule_id"] == "jielan-female-annual-childbirth-difficulty")
        self.assertEqual(childbirth["explicit_worked_example"]["annual_tai_sui_branch"], "酉")
        self.assertIn("UNRESOLVED", childbirth["verse_mapping_status"])

    def test_branch_verse_and_prose_locators_are_separate(self):
        for row in self.registry["annual_branch_rules"]:
            self.assertIn("verse_source_locator", row)
            self.assertIn("prose_source_locator", row)
            self.assertIn("verse_prose_comparison_status", row)
            self.assertTrue(row["verse_excerpt"])

    def test_no_long_source_transcripts_or_personal_evidence(self):
        serialized = json.dumps(self.registry, ensure_ascii=False).lower()
        self.assertNotIn('"source_text"', serialized)
        self.assertNotIn("owner_person_name_marker", serialized)
        self.assertNotIn("third_party_person_name_marker", serialized)
        self.assertNotIn("individual event chronology", serialized)


if __name__ == "__main__":
    unittest.main()
