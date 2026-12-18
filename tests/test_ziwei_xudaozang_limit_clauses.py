from __future__ import annotations
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))
from ziwei_xudaozang_limit_clauses import SamePalaceEvidence, evaluate_clause

PATH = ROOT / "tools" / "timing_tests"
REGISTRY = json.loads((PATH / "ziwei_xudaozang_limit_clauses.json").read_text())
SECTIONS = json.loads((PATH / "ziwei_xudaozang_18_flying_stars.json").read_text())
ROWS = REGISTRY["rows"]

def row(anchor):
    return next(r for r in ROWS if r["source_anchor"] == anchor)

class XudaozangLimitClausesTests(unittest.TestCase):
    def test_public_provenance_and_section_bounds(self):
        original = {r["star"]: r for r in SECTIONS["annual_limit_star_outcomes"]}
        self.assertEqual(len(ROWS), 93)
        self.assertEqual({r["section_star"] for r in ROWS}, set(original))
        self.assertEqual(len({r["id"] for r in ROWS}), len(ROWS))
        self.assertEqual(REGISTRY["raw_wikitext_sha256"],
                         SECTIONS["annual_limit_section_collation"]["raw_wikitext_snapshot_sha256"])
        self.assertEqual(REGISTRY["source_scan_sha256"],
                         SECTIONS["annual_limit_section_collation"]["primary_scan_sha256"])
        for r in ROWS:
            with self.subTest(r=r["id"]):
                s = original[r["section_star"]]
                self.assertEqual(r["source_section_pdf_pages"], s["primary_scan_pdf_pages_1_based"])
                lo, hi = s["raw_wikitext_line_range_1_based"]
                self.assertTrue(lo <= r["source_line"] <= hi)
                self.assertTrue(r["historical_domains"] and r["source_anchor"])

    def test_no_status_conversion_or_star_alias_default(self):
        self.assertEqual(row("文昌爲天福")["section_star"], "文昌")
        self.assertEqual(row("天福星供限")["section_star"], "天福")
        self.assertNotEqual(row("文昌爲天福")["conditions_all_provisional"],
                            row("天福星供限")["conditions_all_provisional"])
        self.assertNotEqual(row("天貴星拱限")["conditions_all_provisional"],
                            row("貴星入限")["conditions_all_provisional"])

    def test_selected_primary_scan_anchors_preserve_raw_discrepancies(self):
        selected = [r for r in ROWS if "selected_primary_scan_check" in r]
        self.assertEqual(len(selected), REGISTRY["selected_scan_checks_count"])
        self.assertEqual(len(selected), 10)
        for r in selected:
            self.assertIn(r["selected_primary_scan_check"]["pdf_page_1_based"],
                          r["source_section_pdf_pages"])
        self.assertEqual(row("天福星供限")["selected_primary_scan_check"]["reading"],
                         "天福星拱限")
        self.assertEqual(row("天福星供限")["conditions_all_provisional"][0]["id"],
                         "tianfu_gong_limit")
        self.assertEqual(row("天仗星拱限")["selected_primary_scan_check"]["reading"],
                         "天杖星拱限")
        self.assertEqual(row("限廟旺之地")["selected_primary_scan_check"]["reading"],
                         "主富貴")
        self.assertEqual(row("限到亥卯未宮")["selected_primary_scan_check"]["pdf_page_1_based"], 58)
        self.assertEqual(row("與吉星同宮")["selected_primary_scan_check"]["pdf_page_1_based"], 64)

    def test_all_rows_default_unknown_without_evidence(self):
        for r in ROWS:
            with self.subTest(r=r["id"]):
                result = evaluate_clause(r)
                self.assertEqual(result["condition_state"], "candidate_unknown")
                self.assertNotIn("score", result)
                self.assertNotIn("historical_domains", result)
                self.assertNotIn("direction", result)

    def test_no_annual_to_decade_collapse(self):
        annual = row("流歲紅鸾照")
        self.assertEqual(annual["timing_qualifier"], "annual_and_explicit_decade")
        self.assertEqual(row("天祿照限")["timing_qualifier"], "limit_contact")
        self.assertEqual(evaluate_clause(annual, evidence={"tianlu_palace_context":True})[
            "condition_state"], "candidate_unknown")
        self.assertEqual(evaluate_clause(annual, evidence={
            "tianlu_palace_context":True,"annual_hongluan_zhao":True})[
            "condition_state"], "candidate_matched")

    def test_branch_set_all_twelve_and_unknown_layer(self):
        clause = row("限到亥卯未宮")
        for b in range(12):
            result = evaluate_clause(clause, limit_branch=b,
                                     evidence={"wenchang_named_tianfu_gong_limit":True})
            self.assertEqual(result["condition_state"],
                "candidate_matched" if b in (3,7,11) else "candidate_not_matched")
        self.assertEqual(evaluate_clause(clause, limit_branch=3)["condition_state"],
                         "candidate_unknown")
        self.assertEqual(evaluate_clause(clause, evidence={
            "wenchang_named_tianfu_gong_limit":True})["condition_state"], "candidate_unknown")

    def test_same_palace_candidate_does_not_infer_layer_or_benefics(self):
        clause = row("與吉星同宮")
        evidence = {"tianxing_gong_limit":True}
        for xing in range(12):
            for candidate in range(12):
                r = evaluate_clause(clause, evidence=evidence,
                    same_palace=SamePalaceEvidence("explicit hypothetical layer", xing, (candidate,)))
                self.assertEqual(r["condition_state"], "candidate_matched" if xing==candidate
                                 else "candidate_not_matched")
                self.assertEqual(r["same_palace_candidate_layer"], "explicit hypothetical layer")
        self.assertEqual(evaluate_clause(clause, evidence=evidence,
            same_palace=SamePalaceEvidence("hypothesis", 3, None))["condition_state"],
            "candidate_unknown")
        self.assertEqual(evaluate_clause(clause, evidence=evidence,
            same_palace=SamePalaceEvidence("hypothesis", 3, ()))["condition_state"],
            "candidate_not_matched")
        self.assertEqual(evaluate_clause(clause,
            same_palace=SamePalaceEvidence("hypothesis", 3, (3,)))["condition_state"],
            "candidate_unknown")

    def test_explicit_absence_distinct_from_missing(self):
        clause = row("四破無侵")
        base = {"tianshou_gong_limit":True,"good_star_encounter":True}
        self.assertEqual(evaluate_clause(clause,evidence=base)["condition_state"],
                         "candidate_unknown")
        self.assertEqual(evaluate_clause(clause,evidence={**base,"four_breaks_absent":False})[
            "condition_state"], "candidate_not_matched")
        self.assertEqual(evaluate_clause(clause,evidence={**base,"four_breaks_absent":True})[
            "condition_state"], "candidate_matched")

    def test_conflicting_modifiers_remain_separate(self):
        plain = row("天異星拱限")
        mitig = row("三方有吉星")
        self.assertEqual(plain["direction"], "adverse")
        self.assertEqual(mitig["direction"], "mitigating")
        self.assertEqual(evaluate_clause(plain,evidence={"tianyi_gong_limit":True})[
            "condition_state"],"candidate_matched")
        self.assertEqual(evaluate_clause(mitig,evidence={
            "tianyi_gong_limit":True,"good_star_three_direction_presence":True})[
            "condition_state"],"candidate_matched")

    def test_invalid_and_override_inputs_refused(self):
        clause = row("限到亥卯未宮")
        for b in (-1,12,True,"亥"):
            with self.assertRaises(ValueError):
                evaluate_clause(clause,limit_branch=b)
        with self.assertRaises(ValueError):
            evaluate_clause(clause,evidence={"limit_hai_mao_wei":True})
        with self.assertRaises(ValueError):
            evaluate_clause(clause,evidence={"wenchang_named_tianfu_gong_limit":1})
        with self.assertRaises(ValueError):
            SamePalaceEvidence("",3,(3,))
        with self.assertRaises(ValueError):
            SamePalaceEvidence("layer",True,(3,))

if __name__ == "__main__":
    unittest.main()
