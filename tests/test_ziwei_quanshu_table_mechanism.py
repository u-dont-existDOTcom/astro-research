"""Textual-overlap diagnostics, not a natal or outcome predictor."""
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))
from ziwei_quanshu_table_mechanism import (  # noqa: E402
    ALIAS_POLICIES, CONTACT_OFFSETS, REGISTRY_PATH, TRANSFORMATION_TABLES,
    audit_table, mechanism_check,
)


def audit(witness="quanshu_vol2_transcription", contact="same_trines_opposition",
          alias="candidate_lian_zhen"):
    return audit_table(transformation_witness=witness, contact_model=contact, alias_policy=alias)


class QuanshuMechanismTests(unittest.TestCase):
    def test_natal_stem_components_are_separate(self):
        # Direct Vol II anchor: Gui Lu Cun at Zi, Yang at Chou, Tuo at Hai.
        r = mechanism_check("子", "癸", ("破军", "七杀"), "favorable",
                            transformation_witness="quanshu_vol2_transcription",
                            contact_model="same_palace_only", alias_policy="literal_unresolved")
        self.assertEqual(r["natal_auxiliary_star_branches"],
                         {"lu_cun": "子", "qing_yang": "丑", "tuo_luo": "亥"})
        self.assertEqual(r["star_checks"][0]["transformation_tags"], ("lu",))
        self.assertEqual(r["star_checks"][1]["transformation_tags"], ())
        self.assertTrue(r["same_direction_contact"])
        self.assertTrue(r["same_direction_all_named_stars"])
        self.assertFalse(r["opposite_direction_any_named_star"])

    def test_direct_four_transformation_and_contact_hypotheses(self):
        # Jia Sun Hua Ji; Jia Lu in Yin, opposing Shen, not co-located.
        for contact, expected in (("same_palace_only", False), ("same_trines_opposition", True)):
            r = mechanism_check("申", "甲", ("太阳",), "favorable",
                                transformation_witness="quanshu_vol2_transcription",
                                contact_model=contact, alias_policy="literal_unresolved")
            self.assertEqual(r["same_direction_any_named_star"], expected)
            self.assertTrue(r["opposite_direction_any_named_star"])
            self.assertEqual(r["star_checks"][0]["transformation_tags"], ("ji",))

    def test_literal_variant_is_not_silently_normalized(self):
        for alias, expected in (("literal_unresolved", None), ("candidate_lian_zhen", True)):
            r = mechanism_check("申", "甲", ("廉侦",), "favorable",
                                transformation_witness="quanshu_vol2_transcription",
                                contact_model="same_palace_only", alias_policy=alias)
            self.assertIs(r["same_direction_any_named_star"], expected)

    def test_complete_explicit_groups_and_regression_for_omitted_you_token(self):
        r = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        for clause in r["branch_table_clauses"]:
            self.assertEqual({x["raw"] for x in clause["source_star_tokens"]},
                             {s for g in clause["source_groups"] for s in g["stars_raw"]})
        c = next(c for c in r["branch_table_clauses"] if
                 c["clause_id"] == "v3-酉-coincident_tai_sui_small_limit_adverse_heading")
        self.assertEqual(c["source_groups"][0]["stars_raw"], ["太阳", "天同"])
        self.assertEqual(c["source_groups"][0]["birth_year_stems"], ["甲", "乙"])

    def test_counts_include_nonheading_direction_and_exclude_unbound_filters(self):
        r = audit()
        f, a = (r["counts"][d] for d in ("favorable", "adverse"))
        self.assertEqual((f["groups"], a["groups"]), (33, 38))
        self.assertEqual((f["listed_group_stems"], a["listed_group_stems"]), (89, 75))
        self.assertEqual((f["listed_star_stems"], a["listed_star_stems"]), (224, 101))
        self.assertEqual(len(r["rows"]), 710)
        self.assertEqual(len(r["excluded"]), 14)  # 12 annual lists plus neutral/no-stem groups
        self.assertEqual(len(r["unassigned_source_filters"]), 4)
        self.assertEqual(sum(x["listed_in_group"] and x["source_direction"] == "adverse"
                             and "favorable_heading" in x["source_heading"] for x in r["rows"]), 4)
        self.assertEqual(f["union_any"], 83)
        self.assertEqual(a["union_any"], 58)
        self.assertEqual((f["contact_only_test"], a["contact_only_test"]), (71, 39))
        self.assertEqual((f["direct_any_test"], a["direct_any_test"]), (46, 35))
        self.assertEqual((f["union_all"], a["union_all"]), (80, 54))
        self.assertEqual((f["supported_star_stems"], a["supported_star_stems"]), (211, 72))
        self.assertEqual((f["generated_unlisted_group_stems"], a["generated_unlisted_group_stems"]), (107, 157))
        self.assertEqual((f["simultaneous_any_on_listed"], a["simultaneous_any_on_listed"]), (14, 24))
        self.assertEqual(set(r["source_expanded_double_direction_tokens"]), {
            ("丑", "丙", "天机"), ("丑", "辛", "天机"), ("丑", "戊", "太阴"),
            ("辰", "癸", "贪狼"), ("辰", "庚", "天同"), ("巳", "丙", "巨门"),
        })
        self.assertEqual(r["scoring_status"], "not admitted")

    def test_broad_contact_unlisted_atoms_and_witness_sensitivity(self):
        narrow = audit(contact="same_palace_only")
        self.assertEqual((narrow["counts"]["favorable"]["union_any"],
                          narrow["counts"]["adverse"]["union_any"]), (51, 45))
        provisional = audit(witness="nanyang_7vol_transcription_provisional")
        self.assertEqual((provisional["counts"]["favorable"]["union_any"],
                          provisional["counts"]["adverse"]["union_any"]), (82, 55))
        for witness in TRANSFORMATION_TABLES:
            for contact in CONTACT_OFFSETS:
                for alias in ALIAS_POLICIES:
                    r = audit(witness, contact, alias)
                    for c in r["counts"].values():
                        self.assertEqual(c["generated_group_stems"], c["union_any"] + c["generated_unlisted_group_stems"])
                        self.assertGreater(c["generated_unlisted_group_stems"], 0)
                        self.assertLessEqual(c["union_all"], c["union_any"])

    def test_unexplained_named_groups_are_not_erased(self):
        r = audit()
        misses = {(x["branch"], x["birth_year_stem"], x["stars_raw"]) for x in r["rows"]
                  if x["listed_in_group"] and x["same_direction_any_named_star"] is False}
        self.assertEqual(len(misses), 23)
        self.assertIn(("亥", "丁", ("天相",)), misses)
        self.assertIn(("申", "甲", ("天同",)), misses)
        # One explicit positive and negative mechanism on same token is not a tie-break.
        self.assertTrue(any(x["listed_in_group"] and x["same_direction_any_named_star"] is True
                            and x["opposite_direction_any_named_star"] is True for x in r["rows"]))

    def test_explicit_witness_and_no_default_or_neutral(self):
        with self.assertRaises(TypeError):
            audit_table()
        with self.assertRaises(ValueError):
            audit(witness="unknown")
        with self.assertRaises(ValueError):
            audit(contact="automatic")
        with self.assertRaises(ValueError):
            mechanism_check("子", "癸", ("紫微",), "neutral",
                            transformation_witness="quanshu_vol2_transcription",
                            contact_model="same_palace_only", alias_policy="literal_unresolved")


if __name__ == "__main__":
    unittest.main()
