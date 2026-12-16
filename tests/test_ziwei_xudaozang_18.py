from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))
from ziwei_xudaozang_18 import (
    ANNUAL_SEQUENCE_A, ANNUAL_SEQUENCE_B, BRANCH_INDEX,
    annual_star_sequence, body_palace_branch, life_palace_branch, major_limit_branch,
    month_based_star_positions, small_fortune_contract, stem_polarity_variants,
    tian_ku_branch, year_based_star_positions, annual_star_positions,
    annual_year_branch_candidate, small_fortune_branches, opposite_branch,
    yun_limit_star_placement_contract, gong_trine_comparator_candidate,
    natal_prose_dignity_status,
)


class Xudaozang18FlyingStarsTests(unittest.TestCase):
    def test_natal_prose_dignity_known_and_unknown(self):
        checked = {
            "天贵": ("辰", "亥", "寅"),
            "天印": ("子", "辰", "卯"),
            "天寿": ("亥", "酉", "寅"),
            "天福": ("卯", "寅申", "巳"),
            "天杖": ("子申亥", "未", ""),
            "天异": ("丑未", "", "辰"),
            "毛头": ("子卯", "未戌", "寅"),
            "天刃": ("巳申", "午", "寅"),
            "天刑": ("寅戌", "酉", "午"),
            "天姚": ("卯戌", "辰", "亥"),
            "紫微": ("巳酉", "子", "申亥"),
            "天虚": ("", "丑", ""),
            "红鸾": ("丑", "", ""),
            "天库": ("午", "亥巳", "卯未"),
            "贯索": ("未", "巳", "亥卯午"),
            "天禄": ("申", "巳", "卯"),
            "文昌": ("", "", ""),
        }
        for name, groups in checked.items():
            expected = {b: status for g, status in zip(groups, ("廟", "旺", "樂")) for b in g}
            for b, idx in BRANCH_INDEX.items():
                self.assertEqual(natal_prose_dignity_status(name, idx), expected.get(b))
        self.assertIsNone(natal_prose_dignity_status("天空", 0))
        with self.assertRaises(ValueError):
            natal_prose_dignity_status("天印", 12)

    def test_year_based_sequence_uses_birth_year_branch_not_lunar_day(self):
        for year in range(12):
            verse = year_based_star_positions(year, sequence_variant="verse")
            prose = year_based_star_positions(year, sequence_variant="prose")
            self.assertEqual(len(verse), 12)
            self.assertEqual(len(prose), 12)
            self.assertEqual(len({branch for _, branch in verse}), 12)
            self.assertEqual(len({branch for _, branch in prose}), 12)
            self.assertEqual(verse[0][1], (BRANCH_INDEX["未"] + year) % 12)
            self.assertEqual(prose[0][1], verse[0][1])
            self.assertEqual(verse[2][0], "天贵")
            self.assertEqual(prose[2][0], "实")
        # Source example: Tiger-year birth -> Zi Wei at Rooster.
        self.assertEqual(dict(year_based_star_positions(2))["紫微"], BRANCH_INDEX["酉"])

    def test_month_based_stars_match_source_first_month_example(self):
        first = dict(month_based_star_positions(1))
        self.assertEqual(first, {
            "天杖": BRANCH_INDEX["子"],
            "天异": BRANCH_INDEX["亥"],
            "毛头": BRANCH_INDEX["戌"],
            "天刃": BRANCH_INDEX["酉"],
            "天刑": BRANCH_INDEX["酉"],
            "天姚": BRANCH_INDEX["丑"],
        })
        for month in range(1, 13):
            result = dict(month_based_star_positions(month))
            self.assertEqual(result["天杖"], (BRANCH_INDEX["子"] - (month - 1)) % 12)
            self.assertEqual(result["天刑"], (BRANCH_INDEX["酉"] + month - 1) % 12)
            self.assertEqual(result["天姚"], (BRANCH_INDEX["丑"] + month - 1) % 12)

    def test_tian_ku_uses_conventional_liuhe_partner(self):
        self.assertEqual(tian_ku_branch(BRANCH_INDEX["子"]), BRANCH_INDEX["丑"])
        for branch in range(12):
            self.assertEqual(tian_ku_branch(tian_ku_branch(branch)), branch)

    def test_life_palace_reproduces_primary_source_count(self):
        # First-month Tian Zhang at 子; the explicit worked example assigns
        # 申 there, proceeding to 卯 at 未. Do not identify 印 with 寅.
        start = dict(month_based_star_positions(1))["天杖"]
        self.assertEqual(life_palace_branch(start, BRANCH_INDEX["申"]), BRANCH_INDEX["未"])
        self.assertEqual(life_palace_branch(start, BRANCH_INDEX["寅"]), BRANCH_INDEX["丑"])

    def test_life_palace_all_144_pairs_match_literal_forward_count(self):
        # Independent stepwise enumeration, not a copy of modular arithmetic.
        for month in range(1, 13):
            start = dict(month_based_star_positions(month))["天杖"]
            for hour in range(12):
                labels = list(range(hour, 12)) + list(range(hour))
                palaces = list(range(start, 12)) + list(range(start))
                expected = dict(zip(labels, palaces))[BRANCH_INDEX["卯"]]
                self.assertEqual(life_palace_branch(start, hour), expected)
            self.assertEqual(life_palace_branch(start, BRANCH_INDEX["卯"]), start)
            self.assertEqual(len({life_palace_branch(start, h) for h in range(12)}), 12)

    def test_body_palace_two_and_half_day_rule_and_six_boundaries(self):
        start = BRANCH_INDEX["子"]
        for day in (3, 8, 13, 18, 23, 28):
            before = body_palace_branch(start, day, BRANCH_INDEX["午"])
            after = body_palace_branch(start, day, BRANCH_INDEX["未"])
            self.assertEqual(before, (start - (2 * (day - 1) // 5)) % 12)
            self.assertEqual(after, (before - 1) % 12)
        # Non-boundary days do not change palace at the 午/未 boundary.
        for day in (1, 2, 4, 5, 6, 7, 9, 10):
            self.assertEqual(
                body_palace_branch(start, day, BRANCH_INDEX["午"]),
                body_palace_branch(start, day, BRANCH_INDEX["未"]),
            )

    def test_major_limit_uses_life_or_fixed_shen_start(self):
        life = BRANCH_INDEX["卯"]
        self.assertEqual(major_limit_branch(life, "male", "yang", 0), life)
        self.assertEqual(major_limit_branch(life, "male", "yang", 1), (life + 1) % 12)
        self.assertEqual(major_limit_branch(life, "female", "yin", 2), (life + 2) % 12)
        self.assertEqual(major_limit_branch(life, "male", "yin", 0), BRANCH_INDEX["申"])
        self.assertEqual(major_limit_branch(life, "male", "yin", 1), BRANCH_INDEX["未"])
        self.assertEqual(major_limit_branch(life, "female", "yang", 1), BRANCH_INDEX["未"])

    def test_small_fortune_keeps_ambiguous_arm_unresolved(self):
        resolved = small_fortune_contract("male", "yang", 2, 5)
        self.assertEqual(resolved["start_branch"], BRANCH_INDEX["申"])
        self.assertEqual(resolved["direction"], -1)
        unresolved = small_fortune_contract("male", "yin", 2, 5)
        self.assertEqual(unresolved["status"], "UNRESOLVED_SOURCE_WORDING")
        self.assertIsNone(unresolved["direction"])
        self.assertEqual(unresolved["start_branch_candidates"], {"Life":2,"Body":5})

    def test_annual_star_sequence_preserves_taiyin_dayin_variant(self):
        self.assertEqual(annual_star_sequence("太阴"), ANNUAL_SEQUENCE_A)
        self.assertEqual(annual_star_sequence("大阴"), ANNUAL_SEQUENCE_B)
        self.assertEqual(len(ANNUAL_SEQUENCE_A), 12)
        self.assertEqual(len(ANNUAL_SEQUENCE_B), 12)

    def test_stem_polarity_source_variant_is_kept_separate_from_standard(self):
        jia = stem_polarity_variants(0)
        yi = stem_polarity_variants(1)
        ren = stem_polarity_variants(8)
        self.assertEqual(jia["source_literal_raw"], "yin")
        self.assertEqual(jia["conventional_standard"], "yang")
        self.assertEqual(yi["source_literal_raw"], "yang")
        self.assertEqual(yi["conventional_standard"], "yin")
        self.assertIsNone(ren["source_literal_raw"])
        self.assertEqual(ren["source_literal_if_王_is_壬"], "yin")
        self.assertEqual(ren["conventional_standard"], "yang")

    def test_annual_forward_with_explicit_anchor_two_variants(self):
        for start in range(12):
            expected = list(range(start, 12)) + list(range(start))
            for variant in ("太阴", "大阴"):
                actual = annual_star_positions(start, variant=variant)
                self.assertEqual([b for _,b in actual], expected)
                self.assertEqual(dict(actual)["岁破"], opposite_branch(start))
                self.assertEqual(actual[3][0], variant)
                candidate = annual_year_branch_candidate(start, variant=variant)
                self.assertEqual(candidate["star_positions"], actual)
                self.assertEqual(candidate["status"], "EXTERNAL_HISTORICAL_COMPARATOR_CANDIDATE")

    def test_small_fortune_source_arm_and_unselected_other_arm(self):
        for n in range(25):
            self.assertEqual(small_fortune_branches("male","yang",2,5,n),
                {"source_explicit_shen_reverse": (8-n)%12})
            other = small_fortune_branches("female","yang",2,5,n)
            self.assertEqual(other, {"hypothesis_life_forward":(2+n)%12,
                "hypothesis_life_reverse":(2-n)%12, "hypothesis_body_forward":(5+n)%12,
                "hypothesis_body_reverse":(5-n)%12})
        with self.assertRaises(ValueError):
            small_fortune_branches("male","yang",0,0,-1)

    def test_opposed_layout_does_not_select_small_limit_cycle(self):
        for b in range(12):
            self.assertEqual(opposite_branch(opposite_branch(b)),b)
            for gender,polarity,expected in [
                ("male","yang",1),("female","yin",1),
                ("male","yin",-1),("female","yang",-1)]:
                c=yun_limit_star_placement_contract(b,gender,polarity,2)
                self.assertEqual(c["named_xiaoxian_start_branch"],2)
                self.assertEqual(c["opposed_layout_start_branch"],(b+6)%12)
                self.assertEqual(c["layout_direction"],expected)
                self.assertIsNone(c["cycle_rate"])
                self.assertIsNone(c["cycle_direction"])
        self.assertEqual(opposite_branch(BRANCH_INDEX["午"]),BRANCH_INDEX["子"])
        with self.assertRaises(ValueError):
            opposite_branch(True)

    def test_trine_lexical_comparator_is_not_historical_default(self):
        groups = [{0,4,8},{1,5,9},{2,6,10},{3,7,11}]
        for a in range(12):
            group = next(g for g in groups if a in g)
            for b in range(12):
                result = gong_trine_comparator_candidate(a,b)
                self.assertEqual(result["trine_partner"],b in group-{a})
                self.assertEqual(result["source_contact_equivalence"],"NOT_ESTABLISHED_FOR_XUDAOZANG")

    def test_invalid_inputs_fail_closed(self):
        with self.assertRaises(ValueError):
            year_based_star_positions(12)
        with self.assertRaises(ValueError):
            month_based_star_positions(0)
        for a, b in ((-1, 0), (12, 0), (0, 12), (True, 0), (0, False), (1.0, 2)):
            with self.assertRaises(ValueError):
                life_palace_branch(a, b)
        with self.assertRaises(ValueError):
            body_palace_branch(0, 31, 0)
        with self.assertRaises(ValueError):
            major_limit_branch(0, "other", "yin", 0)
        with self.assertRaises(ValueError):
            annual_star_sequence("大太阴")


if __name__ == "__main__":
    unittest.main()
