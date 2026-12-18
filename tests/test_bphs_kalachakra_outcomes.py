"""Synthetic integrity checks for the BPHS Kalachakra outcome registries."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_kalachakra_source import CH64_AMSA_TABLE_ROWS, ROWS, SIGN_LORDS  # noqa: E402

DATA = json.loads((ROOT / "tools" / "timing_tests" / "bphs_kalachakra_outcomes.json").read_text())


class KalachakraOutcomeRegistryTests(unittest.TestCase):
    def test_chapter64_has_exactly_54_unique_outcome_verses(self):
        rows = DATA["chapter64_antardasha_outcomes"]
        self.assertEqual(len(rows), 54)
        self.assertEqual([x["verse"] for x in rows], list(range(2, 56)))
        expected = {"Ar":1,"Ta":3,"Ge":5,"Cn":6,"Le":5,"Vi":5,
                    "Li":5,"Sc":5,"Sg":4,"Cp":4,"Aq":5,"Pi":6}
        actual = {a:sum(1 for x in rows if x["source_amsa"] == a) for a in expected}
        self.assertEqual(actual, expected)

    def test_chapter64_rows_use_the_verified_amsa_template_crosswalk(self):
        for row in DATA["chapter64_antardasha_outcomes"]:
            for occ in row["candidate_antardasha_occurrences_primary"]:
                amsa = occ.get("source_amsa", row["source_amsa"])
                expected = list(ROWS[CH64_AMSA_TABLE_ROWS[amsa]])
                self.assertEqual(expected[occ["position"]-1], occ["sign"])
                self.assertEqual(SIGN_LORDS[occ["sign"]], occ["lord"])

    def test_verse25_and_38_preserve_literal_and_alternative_readings(self):
        by_verse = {x["verse"]:x for x in DATA["chapter64_antardasha_outcomes"]}
        for verse in (25,38):
            self.assertTrue(by_verse[verse]["source_planet_terms_alternative"])
            self.assertEqual(by_verse[verse]["mapping_status"], "VARIANT_DEPENDENT_SIGN_MAPPING")
        self.assertIn("bandhu (kin/relative)", by_verse[25]["source_nonplanetary_terms"])
        self.assertIn("Mercury", by_verse[25]["source_planet_terms_alternative"])
        self.assertIn("Mercury", by_verse[38]["source_planet_terms_alternative"])

    def test_capricorn_saturn_verses_remain_distinct_and_unresolved(self):
        by_verse = {x["verse"]:x for x in DATA["chapter64_antardasha_outcomes"]}
        for verse in (41,44):
            row = by_verse[verse]
            self.assertEqual(row["mapping_status"], "UNRESOLVED_DUPLICATE_SATURN_OCCURRENCE")
            self.assertEqual([x["sign"] for x in row["candidate_antardasha_occurrences_primary"]], ["Cp","Aq"])
        self.assertNotEqual(by_verse[41]["outcome_summary_paraphrase"],
                            by_verse[44]["outcome_summary_paraphrase"])

    def test_table_vs_outcome_lord_mismatches_are_preserved_not_repaired(self):
        audit = {x["amsa"]:x for x in DATA["chapter64_table_vs_outcome_lord_coverage_audit"]}
        self.assertEqual(audit["Ta"]["table_lords_not_named_after_supported_variants"], [])
        self.assertEqual(audit["Ge"]["table_lords_not_named_after_supported_variants"], [])
        self.assertIn("Sun", audit["Ge"]["outcome_lords_absent_from_table_under_any_supported_variant"])
        self.assertIn("Sun", audit["Cp"]["table_lords_not_named_after_supported_variants"])
        self.assertIn("Mercury", audit["Vi"]["table_lords_not_named_by_primary_outcomes"])
        self.assertIn("Mercury", audit["Sg"]["table_lords_not_named_by_primary_outcomes"])
        self.assertEqual(audit["Vi"]["table_lords_not_named_after_supported_variants"], [])
        self.assertEqual(audit["Sg"]["table_lords_not_named_after_supported_variants"], [])

    def test_chapter65_has_108_unique_ordered_rasi_outcome_slots(self):
        rows = DATA["chapter65_rasi_dasha_in_amsa_outcomes"]
        self.assertEqual(len(rows), 108)
        self.assertEqual(len({x["outcome_id"] for x in rows}), 108)
        for amsa in CH64_AMSA_TABLE_ROWS:
            group = [x for x in rows if x["source_amsa"] == amsa]
            self.assertEqual(len(group), 9)
            self.assertEqual([x["position_in_nine_sign_sequence"] for x in group], list(range(1,10)))
            self.assertEqual([x["rasi"] for x in group], list(ROWS[CH64_AMSA_TABLE_ROWS[amsa]]))

    def test_all_domain_tags_are_defined(self):
        allowed = set(DATA["coding_dictionary"])
        for family in ("chapter64_antardasha_outcomes", "chapter65_rasi_dasha_in_amsa_outcomes", "chapter65_vedicpupil_outcomes"):
            for row in DATA[family]:
                self.assertTrue(row["event_domains"])
                self.assertTrue(set(row["event_domains"]) <= allowed)

    def test_verse6_is_split_across_taurus_and_gemini_amsa(self):
        row = next(x for x in DATA["chapter64_antardasha_outcomes"] if x["verse"] == 6)
        clauses = {x["clause_id"]:x for x in row["clause_assignments"]}
        self.assertEqual(clauses["v6-sun"]["primary_amsa"], "Ta")
        self.assertEqual(clauses["v6-sun"]["alternative_amsa"], "Ge")
        self.assertEqual(clauses["v6-venus"]["primary_amsa"], "Ge")
        self.assertEqual([x["sign"] for x in clauses["v6-sun"]["candidate_antardasha_occurrences_primary"]], ["Le"])
        self.assertEqual([x["sign"] for x in clauses["v6-venus"]["candidate_antardasha_occurrences_primary"]], ["Ta","Ta"])
        self.assertEqual(row["mapping_status"], "SPLIT_AMSA_ASSIGNMENT_VARIANT")

    def test_chapter64_clause_coverage_does_not_invent_capricorn_sun_result(self):
        audit={x["amsa"]:x for x in DATA["chapter64_outcome_clause_lord_coverage_audit"]}
        self.assertIn("Sun", audit["Cp"]["table_lords_not_named_by_outcome_clauses"])
        self.assertIn("Sun", audit["Ge"]["outcome_lords_not_present_in_table"])
        self.assertNotIn("Sun", audit["Ta"]["table_lords_not_named_by_outcome_clauses"])
        by_id={x["clause_id"]:x for x in DATA["chapter64_outcome_clauses"]}
        self.assertEqual(by_id["64.41a"]["candidate_antardasha_occurrences_primary"],
                         by_id["64.44a"]["candidate_antardasha_occurrences_primary"])
        self.assertNotEqual(by_id["64.41a"]["outcome_summary_paraphrase"],
                            by_id["64.44a"]["outcome_summary_paraphrase"])

    def test_vedicpupil_chapter65_has_108_outcomes_and_all_12_sequences_align(self):
        witness = DATA["source_numbering_concordance"]["VedicPupil_Kalachakra_Navamsa_Dasha"]
        self.assertEqual(witness["chapter_label"], "65")
        self.assertEqual(witness["verse_count"], 32)
        self.assertEqual(witness["counted_sign_outcome_clauses"], 108)
        self.assertEqual(witness["alignment_status"], "ALIGNED_ALL_12_AMSA_GROUPS")
        self.assertIn("does not establish a separate period-arithmetic engine", witness["timing_engine_relation"])
        rows = DATA["chapter65_vedicpupil_outcomes"]
        self.assertEqual(len(rows), 108)
        self.assertEqual(len({x["outcome_id"] for x in rows}), 108)
        for amsa in CH64_AMSA_TABLE_ROWS:
            group = [x for x in rows if x["source_amsa"] == amsa]
            self.assertEqual(len(group), 9)
            self.assertEqual([x["position_in_nine_sign_sequence"] for x in group], list(range(1,10)))
            self.assertEqual([x["rasi"] for x in group], list(ROWS[CH64_AMSA_TABLE_ROWS[amsa]]))
            self.assertTrue(all(x["sequence_alignment_verified"] for x in group))

    def test_vedicpupil_midverse_marker_transcription_is_correct(self):
        groups = {x["goud_amsa"]:x for x in DATA["chapter65_vedicpupil_group_concordance"]}
        self.assertEqual(groups["Ta"]["vedicpupil_amsa_marker"], "Vṛṣa")
        self.assertEqual(groups["Ta"]["alignment_status"], "ALIGNED")
        self.assertEqual(groups["Cp"]["vedicpupil_amsa_marker"], "Mṛga")
        self.assertEqual(groups["Cp"]["alignment_status"], "ALIGNED")

    def test_vedicpupil_translation_variants_are_preserved_without_harmonizing(self):
        witness = DATA["source_numbering_concordance"]["VedicPupil_Kalachakra_Navamsa_Dasha"]
        variants = {x["goud_outcome_id"]:x for x in witness["outcome_text_variants"]}
        self.assertEqual(len(variants), 26)
        self.assertEqual(variants["Ge-07"]["sanskrit_term"], "śastrasaṅghāta")
        self.assertEqual(variants["Ta-07"]["sanskrit_term"], "patnījane kaṣṭam")
        self.assertEqual(variants["Li-07"]["sanskrit_term"], "striyāḥ pīḍā")
        self.assertEqual(variants["Cn-09"]["variant_type"], "MATERIAL_OUTCOME_DIFFERENCE")
        self.assertEqual(variants["Pi-07"]["variant_type"], "RELATIONSHIP_SCOPE")

    def test_chapter64_has_58_individual_outcome_clauses(self):
        rows = DATA["chapter64_outcome_clauses"]
        self.assertEqual(len(rows), 58)
        self.assertEqual(len({x["clause_id"] for x in rows}), 58)
        counts = {v:sum(1 for x in rows if x["source_verse"]==v) for v in range(2,56)}
        self.assertEqual(counts[2],3)
        self.assertEqual(counts[3],2)
        self.assertEqual(counts[6],2)
        self.assertTrue(all(counts[v]==1 for v in range(2,56) if v not in (2,3,6)))

    def test_chapter64_clause_level_amsa_assignment_preserves_verse6_arms(self):
        rows={x["clause_id"]:x for x in DATA["chapter64_outcome_clauses"]}
        sun=rows["64.6a"]
        venus=rows["64.6b"]
        self.assertEqual(sun["source_amsa"],"Ta")
        self.assertEqual(sun["source_amsa_alternative"],"Ge")
        self.assertEqual([x["sign"] for x in sun["candidate_antardasha_occurrences_primary"]],["Le"])
        self.assertEqual(sun["candidate_antardasha_occurrences_alternative"],[])
        self.assertEqual(venus["source_amsa"],"Ge")
        self.assertEqual([x["sign"] for x in venus["candidate_antardasha_occurrences_primary"]],["Ta","Ta"])

    def test_vedicpupil_108_clause_coordinates_and_marker_boundaries_are_exact(self):
        rows=DATA["chapter65_vedicpupil_outcomes"]
        self.assertEqual(len(rows),108)
        for verse in range(1,32):
            group=[x for x in rows if x["vedicpupil_verse"]==verse]
            self.assertTrue(group)
            indices=sorted(x["source_clause_index_within_verse"] for x in group)
            self.assertEqual(indices,list(range(1,len(group)+1)))
            self.assertTrue(all(x["source_clause_count_in_verse"]==len(group) for x in group))
        markers=[x for x in rows if x["amsa_boundary_after_clause"]]
        self.assertEqual(len(markers),12)
        mid={x["source_amsa"] for x in markers if x["marker_is_midverse"]}
        self.assertEqual(mid,{"Ta","Cn","Vi","Sc","Cp"})
        by_id={x["outcome_id"]:x for x in rows}
        self.assertEqual(by_id["Ta-09"]["source_clause_coordinate"],"65.6#1")
        self.assertEqual(by_id["Ge-01"]["source_clause_coordinate"],"65.6#2")
        self.assertEqual(by_id["Cp-09"]["source_clause_coordinate"],"65.26#1")
        self.assertEqual(by_id["Aq-01"]["source_clause_coordinate"],"65.26#2")
        self.assertEqual(by_id["Cn-09"]["vedicpupil_outcome_summary_paraphrase"],"happiness")
        self.assertEqual(by_id["Sc-09"]["vedicpupil_outcome_summary_paraphrase"],"happiness and prosperity")
        self.assertEqual(by_id["Pi-07"]["vedicpupil_outcome_summary_paraphrase"],"opposition from women")
        self.assertEqual(by_id["Pi-09"]["vedicpupil_outcome_summary_paraphrase"],"all good fortune")

    def test_source_numbering_variant_is_explicit(self):
        n = DATA["source_numbering_concordance"]
        self.assertEqual(n["Goud_Subhakrishna_Vol_II"]["printed_chapter_for_kalachakra_antardasha"], "64")
        self.assertEqual(n["Goud_Subhakrishna_Vol_II"]["printed_chapter_for_rasi_dasha_in_amsa"], "65")
        self.assertEqual(n["VedicPupil"]["chapter_label"], "64")
        self.assertEqual(n["Pramana_indike"]["chapter_label"], "65")
        self.assertIn("not Goud Volume II Chapter 65", n["Pramana_indike"]["content_identity"])
        pr = n["Pramana_indike"]
        variants = {x["verse"]:x for x in pr["outcome_text_variants"]}
        self.assertEqual(variants[25]["pramana_reading"], "budha (Mercury)")
        self.assertEqual(variants[41]["status"], "REPEATED_SATURN_OCCURRENCE_UNRESOLVED")
        self.assertEqual(variants[44]["status"], "REPEATED_SATURN_OCCURRENCE_UNRESOLVED")
        self.assertEqual(variants[38]["status"], "COMPOUND_TRANSLATION_VARIANT")


if __name__ == "__main__":
    unittest.main()
