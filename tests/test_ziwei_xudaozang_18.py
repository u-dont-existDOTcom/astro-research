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
    natal_prose_dignity_status, natal_prose_dignity_evidence,
    preferred_place_summary_evidence, longchi_fengge_positions,
    santai_bazuo_position_candidates, xudaozang_sanfang_trine_candidate,
    birth_year_age_palm_residue_candidate, xudaozang_sizheng_house_candidate,
    xudaozang_zodiac_table_evidence, xudaozang_branch_chart_layout_evidence,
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

    def test_preferred_place_summary_preserves_every_group(self):
        # Independently transcribed from the selected source rows; 16 x 12.
        groups = {
            "purple-star": ("申子巳酉亥",),
            "tian-xu": ("午未酉亥", "辰丑午"),
            "tian-gui": ("寅辰亥卯未", "寅辰亥卯"),
            "tian-yin": ("子卯辰",),
            "tian-shou": ("亥酉寅",),
            "hong-luan": ("辰丑寅卯亥",),
            "ku-gui": ("卯巳午未", "亥"),
            "wen-chang": ("寅午戌",),
            "fu-lu": ("寅卯巳午",),
            "tian-zhang": ("子申亥", "子申亥未"),
            "two-stars-mao": ("子卯未", "子卯未寅戌"),
            "tian-yi": ("丑寅辰", "丑寅辰未"),
            "tian-ren": ("申巳午寅",),
            "tian-yao": ("卯辰戌亥",),
            "tian-xing": ("寅酉戌",),
            "tian-ku": ("丑申卯午",),
        }
        for row_id, lists in groups.items():
            for branch, index in BRANCH_INDEX.items():
                result = preferred_place_summary_evidence(row_id, index)
                self.assertEqual(result["positive_mentions_by_group"],
                                 tuple(True if branch in group else None for group in lists))
                self.assertEqual(result["status"], "SELECTED_PREFERRED_GROUP_WITNESS_ONLY")
                self.assertIn(result["source_locator"]["pdf_page_1_based"], (102, 103, 104))

    def test_preferred_place_does_not_merge_or_assign_dignity(self):
        b = BRANCH_INDEX
        self.assertEqual(preferred_place_summary_evidence("tian-xu", b["丑"])["positive_mentions_by_group"], (None, True))
        self.assertEqual(preferred_place_summary_evidence("tian-xu", b["丑"])["unresolved_printed_glyphs"], ("五",))
        self.assertEqual(preferred_place_summary_evidence("fu-lu", b["寅"])["source_group"], "福祿")
        self.assertIsNone(natal_prose_dignity_status("天禄", b["寅"]))
        self.assertEqual(natal_prose_dignity_status("天刑", b["午"]), "樂")
        self.assertEqual(preferred_place_summary_evidence("tian-xing", b["午"])["positive_mentions_by_group"], (None,))
        for bad in ("天福", "天库", "毛头", "nonexistent"):
            with self.assertRaises(ValueError):
                preferred_place_summary_evidence(bad, 0)
        with self.assertRaises(ValueError):
            preferred_place_summary_evidence("wen-chang", True)

    def test_combined_status_groups_do_not_resolve_individual_dignity(self):
        for name, branch in BRANCH_INDEX.items():
            evidence = natal_prose_dignity_evidence("文昌", branch)
            self.assertIsNone(evidence["explicit_individual_status"])
            self.assertEqual(evidence["unallocated_status_groups"],
                             (("旺", "樂"),) if name in ("午", "戌") else ())
            self.assertEqual(evidence["source_locator"]["pdf_page_1_based"], 7)
        self.assertEqual(natal_prose_dignity_evidence("天刑", BRANCH_INDEX["午"])["explicit_individual_status"], "樂")
        self.assertIsNone(natal_prose_dignity_evidence("天空", 0)["source_locator"])

    def test_auxiliary_hour_stars_explicit_directions(self):
        # Enumerate from the literal starting palaces as a separate check.
        dragon = [4,5,6,7,8,9,10,11,0,1,2,3]
        phoenix = [10,9,8,7,6,5,4,3,2,1,0,11]
        for hour in range(12):
            self.assertEqual(longchi_fengge_positions(hour),
                             {"龙池": dragon[hour], "凤阁": phoenix[hour]})
        for bad in (True, -1, 12):
            with self.assertRaises(ValueError):
                longchi_fengge_positions(bad)

    def test_auxiliary_month_day_stars_preserve_direction_alternatives(self):
        # Independent list rotations, all 12 lunar months × 30 day labels.
        for month in range(1, 13):
            for day in range(1, 31):
                out = santai_bazuo_position_candidates(month, day)
                for star, first in (("三台", 10), ("八座", 4)):
                    months = list(range(first, 12)) + list(range(first))
                    start = months[month-1]
                    forward = list(range(start, 12)) + list(range(start))
                    backward = list(range(start, -1, -1)) + list(range(11, start, -1))
                    self.assertEqual(out["star_candidates"][star], {
                        "month_count_end_branch": start,
                        "inherited_forward_day": (forward * 3)[day-1],
                        "reverse_day_hypothesis": (backward * 3)[day-1]})
                self.assertEqual(out["status"], "DAY_DIRECTION_NOT_SEPARATELY_STATED")
        for month, day in ((0, 1), (13, 1), (1, 0), (1, 31), (True, 1), (1, False)):
            with self.assertRaises(ValueError):
                santai_bazuo_position_candidates(month, day)

    def test_internal_sanfang_anchor_and_generalization_not_contact_default(self):
        b = BRANCH_INDEX
        anchor = xudaozang_sanfang_trine_candidate(b["亥"], b["卯"])
        self.assertTrue(anchor["trine_partner"])
        self.assertEqual(anchor["source_locator"]["pdf_pages_1_based"], (52, 53, 57))
        trines = ({0,4,8}, {1,5,9}, {2,6,10}, {3,7,11})
        for a in range(12):
            group = next(g for g in trines if a in g)
            for z in range(12):
                result = xudaozang_sanfang_trine_candidate(a, z)
                self.assertEqual(result["trine_partner"], z in group-{a})
                self.assertEqual(result["generic_contact_equivalence"], "NOT_ESTABLISHED")
                self.assertIsNone(result["target_or_star_layer"])
        with self.assertRaises(ValueError):
            xudaozang_sanfang_trine_candidate(0, 12)

    def test_age_palm_six_literal_anchors_and_reverse_candidate(self):
        # Six decade anchors identified by actual sexagenary pairs.
        anchors = {10: 10, 0: 20, 50: 30, 40: 40, 30: 50, 20: 0}
        for idx, residue in anchors.items():
            self.assertEqual(birth_year_age_palm_residue_candidate(idx)["age_residue_mod_60"], residue)
        pairs = list(range(20, -1, -1)) + list(range(59, 20, -1))
        for residue, idx in enumerate(pairs):
            outcome = birth_year_age_palm_residue_candidate(idx)
            self.assertEqual(outcome["age_residue_mod_60"], residue)
            self.assertIsNone(outcome["absolute_age"])
            self.assertIsNone(outcome["current_year_anchor"])
            self.assertIsNone(outcome["age_convention"])
        for bad in (True, -1, 60, 1.5):
            with self.assertRaises(ValueError):
                birth_year_age_palm_residue_candidate(bad)

    def test_internal_sizheng_house_ordinals_not_modern_four_contacts(self):
        for life in range(12):
            actual = xudaozang_sizheng_house_candidate(life)
            self.assertEqual(actual["source_house_numbers"], {"命宫":1,"田宅":4,"妻妾":7,"官禄":10})
            forward = list(range(life,12)) + list(range(life))
            reverse = list(range(life,-1,-1)) + list(range(11,life,-1))
            for name, sequence in (("forward_consecutive",forward),("reverse_consecutive",reverse)):
                branch_map = actual["branch_map_candidates"][name]
                self.assertEqual(list(branch_map.values()), [sequence[i] for i in (0,3,6,9)])
                self.assertEqual(tuple(sorted(branch_map.values())), actual["common_branch_group"])
            self.assertNotEqual(set(actual["common_branch_group"]),
                                {life,(life+4)%12,(life+6)%12,(life+8)%12})
            self.assertEqual(actual["generic_contact_equivalence"], "NOT_ESTABLISHED")
        with self.assertRaises(ValueError):
            xudaozang_sizheng_house_candidate(False)

    def test_internal_zodiac_table_is_one_to_one_and_keeps_competing_heading(self):
        expected = {
            "子": ("齊", "寶瓶", "寶瓶", "Aquarius", 26),
            "丑": ("吳", "磨蝎", "摩羯", "Capricorn", 26),
            "寅": ("燕", "人馬", "人馬", "Sagittarius", 27),
            "卯": ("宋", "天堨", "天蠍", "Scorpio", 27),
            "辰": ("鄭", "天枰", "天秤", "Libra", 27),
            "巳": ("楚", "双女", "雙女", "Virgo", 27),
            "午": ("周", "獅子", "獅子", "Leo", 26),
            "未": ("秦", "巨蟹", "巨蟹", "Cancer", 26),
            "申": ("晉", "陰陽", "陰陽", "Gemini", 26),
            "酉": ("趙", "金牛", "金牛", "Taurus", 26),
            "戌": ("魯", "白羊", "白羊", "Aries", 26),
            "亥": ("衛", "双魚", "雙魚", "Pisces", 26),
        }
        labels = set()
        for branch, fixture in expected.items():
            row = xudaozang_zodiac_table_evidence(BRANCH_INDEX[branch])
            self.assertEqual(row["branch"], branch)
            self.assertEqual(tuple(row[k] for k in (
                "printed_region", "printed_zodiac", "normalized_zodiac",
                "modern_english_correspondence", "pdf_page_1_based")), fixture)
            self.assertEqual(row["source_id"], "nlc_xudaozang_vol167")
            self.assertEqual(row["status"], "DIRECT_PRIMARY_SCAN_LABELS_ONLY")
            self.assertIsNone(row["prediction_default"])
            self.assertIsNone(row["functional_house_allocation_direction"])
            self.assertEqual(row["generic_contact_equivalence"], "NOT_ESTABLISHED")
            labels.add(row["modern_english_correspondence"])
            if branch in ("丑", "酉"):
                competing = row["competing_heading"]
                self.assertEqual(competing["printed_branch"], "丑")
                self.assertEqual(competing["short_anchor"], "祿到金牛")
                self.assertEqual(competing["table_taurus_branch"], "酉")
                self.assertEqual(competing["pdf_page_1_based"], 19)
                self.assertEqual(competing["raw_wikitext_line_1_based"], 2589)
                self.assertEqual(competing["status"], "SAME_TEXT_CONTRADICTION_NOT_RESOLVED")
            else:
                self.assertIsNone(row["competing_heading"])
        self.assertEqual(len(labels), 12)
        self.assertEqual(
            xudaozang_zodiac_table_evidence(opposite_branch(BRANCH_INDEX["午"]))["printed_zodiac"],
            "寶瓶")
        for invalid in (-1, 12, False, 1.0, "子"):
            with self.assertRaises(ValueError):
                xudaozang_zodiac_table_evidence(invalid)

    def test_primary_scan_chart_rotation_is_not_functional_house_direction(self):
        evidence = xudaozang_branch_chart_layout_evidence()
        self.assertEqual(evidence["status"], "DIRECT_PRIMARY_SCAN_LAYOUT_ONLY")
        self.assertIsNone(evidence["functional_house_allocation_direction"])
        self.assertIsNone(evidence["prediction_default"])
        expected_perimeters = ["巳午未申酉戌亥子丑寅卯辰", "戌亥子丑寅卯辰巳午未申酉"]
        perim_cells = [(0,0),(0,1),(0,2),(0,3),(1,3),(2,3),(3,3),
                       (3,2),(3,1),(3,0),(2,0),(1,0)]
        self.assertEqual([layout["pdf_pages_1_based"] for layout in evidence["layouts"]],
                         [[26,27],[25]])
        for layout, expected in zip(evidence["layouts"], expected_perimeters):
            grid = layout["grid_top_to_bottom"]
            self.assertEqual("".join(grid[r][c] for r,c in perim_cells), expected)
            self.assertEqual(layout["increasing_branch_order"], "clockwise")
            for r,c in ((1,1),(1,2),(2,1),(2,2)):
                self.assertIsNone(grid[r][c])
        zodiac_grid = evidence["layouts"][0]["grid_top_to_bottom"]
        for b in range(12):
            row = xudaozang_zodiac_table_evidence(b)
            r,c = row["reconstructed_grid_cell_zero_based"]
            self.assertEqual(zodiac_grid[r][c], row["branch"])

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
