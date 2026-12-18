"""Synthetic regressions for source-separated Zi Wei placement and overlays."""
from __future__ import annotations

import sys
import unittest
from datetime import date, datetime
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from ziwei_annual_stars import calculate_annual_star_branches
from ziwei_calendar import BEIJING, YearBoundary, calendar_coordinates
from ziwei_natal_core import (
    MAIN_STARS, TARGET_STARS, effective_month, element_bureau, natal_core,
    palace_stem, principal_star_branches,
)
from ziwei_transit_stars import (
    KUI_YUE_TABLES, TRANSFORMATION_TABLES, annual_jie_shen, annual_chang_qu_contact_geometry,
    bind_transformations, mobile_branches, monthly_transformation_stem,
    period_overlay, subperiod_geometry, transformation_row, transit_snapshot,
)


class AnnualChangQuContactGeometryTests(unittest.TestCase):
    def test_no_double_same_palace_or_opposition_on_modern_map(self):
        for stem in range(10):
            rows=[annual_chang_qu_contact_geometry(stem, anchor) for anchor in range(12)]
            self.assertTrue(all(not r["pair_same_palace"] and not r["pair_opposite"] for r in rows))
            self.assertEqual(sum(r["either_at_anchor"] for r in rows),2)
            self.assertTrue(all(not r["both_at_anchor"] for r in rows))
            self.assertEqual(rows[0]["pair_trine"], stem in (0,3,5,6,9))
            self.assertTrue(all(r["selected_encounter_predicate"] is None and r["score"] is None
                                and r["historical_qu_placement"] is None for r in rows))
            for r in rows:
                expected=all((b-r["anchor_branch"])%12 in (0,4,6,8)
                             for b in (r["chang_branch"],r["qu_branch"]))
                self.assertEqual(r["both_in_anchor_trine_opposition"],expected)


class NatalCoreTests(unittest.TestCase):
    def test_source_examples(self):
        # Generic Jia/first-month/day-one/Zi-hour example in Quanshu II §1.
        n = natal_core(0, 0, 1, 1, 0, leap_policy="next")
        self.assertEqual((n.life_branch, n.body_branch, n.bureau), (2, 2, 6))
        self.assertEqual(dict(n.star_branches)["Zi Wei"], 9)
        self.assertEqual(dict(n.star_branches)["Tian Fu"], 7)
        self.assertEqual(n.palace_branches, (2, 1, 0, 11, 10, 9, 8, 7, 6, 5, 4, 3))
        self.assertEqual(tuple(dict(n.star_branches)[s] for s in ("Wen Chang", "Wen Qu", "Zuo Fu", "You Bi")),
                         (10, 4, 4, 10))
        # NCC arithmetic examples (bureau, lunar day, expected Zi Wei).
        for bureau, day, expected in ((3, 27, 10), (6, 13, 11), (5, 6, 7)):
            self.assertEqual(dict(principal_star_branches(bureau, day))["Zi Wei"], expected)

    def test_bureau_matches_all_sixty_nayin_pairs(self):
        # Independently retained ordered Na Yin sequence from AstroHD.
        nayin = "金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
        lookup = {"水":2,"木":3,"金":4,"土":5,"火":6}
        for n in range(60):
            self.assertEqual(element_bureau(n % 10, n % 12), lookup[nayin[n // 2]])
        for stem in range(10):
            for branch in range(12):
                self.assertEqual(palace_stem(stem, branch) % 2, branch % 2)
            self.assertEqual(palace_stem(stem, 2), (2 * (stem % 5 + 1)) % 10)
            self.assertEqual(palace_stem(stem, 0), palace_stem(stem, 2))

    def test_all_bureaus_days_and_star_families(self):
        for bureau, day in product(range(2, 7), range(1, 31)):
            stars = dict(principal_star_branches(bureau, day))
            self.assertEqual(tuple(stars), MAIN_STARS)
            self.assertTrue(all(0 <= b < 12 for b in stars.values()))
            self.assertEqual((stars["Zi Wei"] + stars["Tian Fu"]) % 12, 4)
            self.assertEqual((stars["Zi Wei"] - stars["Lian Zhen"]) % 12, 8)
            self.assertEqual((stars["Po Jun"] - stars["Tian Fu"]) % 12, 10)

    def test_leap_arms_and_coordinate_coherence(self):
        for m, day, hour in product(range(1, 13), (15, 16), range(12)):
            same, nxt, split = (natal_core(0, 0, -m, day, hour, leap_policy=p)
                                for p in ("same", "next", "split15"))
            self.assertEqual(same.placement_month, m)
            self.assertEqual(nxt.placement_month, m % 12 + 1)
            self.assertEqual(split.star_branches, (same if day == 15 else nxt).star_branches)
            self.assertEqual((nxt.life_branch - same.life_branch) % 12, 1)
            for n in (same, nxt, split):
                self.assertEqual(tuple(dict(n.star_branches)), TARGET_STARS)
                self.assertEqual(n.palace_branches[0], n.life_branch)
                self.assertEqual(n.bureau, element_bureau(palace_stem(n.year_stem, n.life_branch),
                                                         n.life_branch))
                self.assertEqual((n.body_branch - n.life_branch) % 12, 2 * hour % 12)

    def test_invalid_inputs(self):
        for args in ((0, 1, 1, 1, 0), (0, 0, 0, 1, 0),
                     (0, 0, 1, 31, 0), (0, 0, 1, 1, True)):
            with self.assertRaises(ValueError):
                natal_core(*args, leap_policy="same")
        with self.assertRaises(ValueError):
            effective_month(-4, 15, "unknown")


class TransitStarTests(unittest.TestCase):
    def test_complete_witness_tables(self):
        # Independent compact per-stem fixture in Lu, Quan, Ke, Ji order.
        chars = dict(zip("廉破武陽機梁紫陰同昌巨貪弼曲府輔相",
                         ("Lian Zhen","Po Jun","Wu Qu","Tai Yang","Tian Ji","Tian Liang",
                          "Zi Wei","Tai Yin","Tian Tong","Wen Chang","Ju Men","Tan Lang",
                          "You Bi","Wen Qu","Tian Fu","Zuo Fu","Tian Xiang")))
        base = ("廉破武陽","機梁紫陰","同機昌廉","陰同機巨","貪陰弼機",
                "武貪梁曲","陽武陰同","巨陽曲昌","梁紫府武","破巨陰貪")
        changes = {
            "quanshu_vol2_transcription": {},
            "iztro_southern_manual": {8: "梁紫輔武"},
            "ncc_manual": {4: "貪陰陽機", 6: "陽武府同"},
            "nanyang_7vol_transcription_provisional": {6: "陽武同相"},
        }
        self.assertEqual(set(TRANSFORMATION_TABLES), set(changes))
        for witness, replacements in changes.items():
            for stem, row in enumerate(base):
                self.assertEqual(transformation_row(stem, witness),
                                 tuple(chars[c] for c in replacements.get(stem, row)))
        self.assertEqual(len(set(TRANSFORMATION_TABLES.values())), 4)

    def test_transformations_tag_natal_and_rotated_palaces(self):
        n = natal_core(0, 0, 2, 17, 3, leap_policy="same")
        stars = dict(n.star_branches)
        for stem, witness, annual_branch in product(range(10), TRANSFORMATION_TABLES, range(12)):
            rows = bind_transformations(stem, witness, natal_stars=stars,
                                        palace_branches=n.palace_branches,
                                        period_life_branch=annual_branch)
            self.assertEqual(tuple(r.kind for r in rows), ("lu", "quan", "ke", "ji"))
            for r in rows:
                self.assertEqual(r.branch, stars[r.natal_star])
                self.assertEqual(n.palace_branches[r.natal_palace], r.branch)
                self.assertEqual((annual_branch-r.period_palace) % 12, r.branch)
        partial = bind_transformations(0, "quanshu_vol2_transcription",
                                       natal_stars={"Lian Zhen": 0},
                                       palace_branches=n.palace_branches, period_life_branch=0)
        self.assertEqual(partial[0].branch, 0)
        self.assertIsNone(partial[1].natal_palace)

    def test_mobile_tables_and_scope_all_sexagenary_pairs(self):
        chang = (5, 6, 8, 9, 8, 9, 11, 0, 2, 3)
        qu = (9, 8, 6, 5, 6, 5, 3, 2, 0, 11)
        n = natal_core(0, 0, 1, 1, 0, leap_policy="same")
        for k, witness, flow_qu in product(range(60), KUI_YUE_TABLES, (False, True)):
            stem, branch = k % 10, k % 12
            m = dict(mobile_branches(stem, branch, kui_yue_witness=witness,
                                     include_flow_qu=flow_qu))
            old = calculate_annual_star_branches(branch, 0, current_year_stem=stem)
            self.assertEqual((m["lu_cun"], m["qing_yang"], m["tuo_luo"]),
                             (old.liu_lu, old.liu_yang, old.liu_tuo))
            self.assertEqual(m["wen_chang"], chang[stem])
            self.assertEqual(m.get("wen_qu"), qu[stem] if flow_qu else None)
            horse = {0:2, 4:2, 8:2, 2:8, 6:8, 10:8,
                     1:11, 5:11, 9:11, 3:5, 7:5, 11:5}[branch]
            self.assertEqual(m["tian_ma"], horse)
            modern = witness == "iztro_ncc_manual"
            expected = ((1,7),(0,8),(11,9 if modern else 10),(11,9 if modern else 10),
                        (1,7),(0,8),(1,7),(6,2) if modern else (2,6),(3,5),(3,5))
            self.assertEqual((m["tian_kui"], m["tian_yue"]), expected[stem])
            overlay = period_overlay("annual", stem, branch, period_life_branch=branch,
                        natal_stars=dict(n.star_branches), palace_branches=n.palace_branches,
                        transformation_witness="quanshu_vol2_transcription",
                        kui_yue_witness=witness, include_flow_qu=flow_qu)
            for s in overlay.mobile:
                self.assertEqual(n.palace_branches[s.natal_palace], s.branch)
                self.assertEqual((branch-s.period_palace)%12,s.branch)

    def test_annual_jie_shen_not_legacy_birth_coordinate(self):
        for branch in range(12):
            self.assertEqual(annual_jie_shen(branch), (10 - branch) % 12)
        self.assertNotEqual(annual_jie_shen(4), calculate_annual_star_branches(4, 0).jie_shen)

    def test_coherent_calendar_snapshot_and_decade_stem(self):
        records = {
            y: YearBoundary(y, date(y,2,10), datetime(y,2,4,10,tzinfo=BEIJING), "fixture")
            for y in (1984, 2004)
        }
        b = datetime(1984,6,1,tzinfo=BEIJING)
        t = datetime(2004,6,1,tzinfo=BEIJING)
        coords = calendar_coordinates(b,t,records,age_mode="lunar_new_year",
                    birth_ganzhi_mode="lunar_new_year",annual_ganzhi_mode="lunar_new_year",
                    civil_zone=BEIJING)
        n = natal_core(coords.birth_stem, coords.birth_branch, 4, 19, 7, leap_policy="same")
        args = dict(gender="male", decade_start_variant="suanqiu_ziwei_chart_0_1_0",
                    transformation_witness="ncc_manual",kui_yue_witness="iztro_ncc_manual",
                    include_flow_qu=True)
        snap = transit_snapshot(coords,n,**args)
        self.assertEqual(snap.annual.branch,coords.current_branch)
        self.assertEqual(snap.annual.stem,coords.current_stem)
        self.assertEqual(snap.decade.branch,snap.cycles.decade_palace_branch)
        self.assertEqual(snap.decade.stem,palace_stem(n.year_stem,snap.decade.branch))
        same_year = calendar_coordinates(b,b,records,age_mode="lunar_new_year",
                    birth_ganzhi_mode="lunar_new_year",annual_ganzhi_mode="lunar_new_year",
                    civil_zone=BEIJING)
        self.assertIsNone(transit_snapshot(same_year,n,**args).decade)
        with self.assertRaises(ValueError):
            transit_snapshot(coords,natal_core(2,2,4,19,7,leap_policy="same"),**args)

    def test_month_day_hour_geometry_and_stem_arms(self):
        n = natal_core(0,0,3,1,6,leap_policy="same")
        for annual,m,d,h in product(range(12),range(1,13),(1,12,13,30),range(12)):
            g = subperiod_geometry(annual,n,effective_target_month=m,lunar_day=d,hour_branch=h)
            self.assertEqual(g.dou_jun,calculate_annual_star_branches(annual,0,
                             birth_lunar_month=3,birth_hour_branch=6).dou_jun)
            self.assertEqual((g.month_life_branch-g.dou_jun)%12,m-1)
            self.assertEqual((g.day_life_branch-g.month_life_branch)%12,(d-1)%12)
            self.assertEqual((g.hour_life_branch-g.day_life_branch)%12,h)
        g = subperiod_geometry(2,n,effective_target_month=1,lunar_day=1,hour_branch=0)
        self.assertEqual(monthly_transformation_stem(2,n,effective_target_month=1,
                        month_life_branch=g.month_life_branch,mode="five_tigers"),6)
        self.assertEqual(monthly_transformation_stem(2,n,effective_target_month=1,
                        month_life_branch=g.month_life_branch,mode="natal_palace_stem"),
                        palace_stem(n.year_stem,g.month_life_branch))

    def test_invalid_placements(self):
        with self.assertRaises(ValueError):
            transformation_row(True,"ncc_manual")
        with self.assertRaises(ValueError):
            transformation_row(0,"hybrid")
        with self.assertRaises(ValueError):
            mobile_branches(0,1,kui_yue_witness="iztro_ncc_manual",include_flow_qu=True)
        with self.assertRaises(ValueError):
            mobile_branches(0,0,kui_yue_witness="iztro_ncc_manual",include_flow_qu=1)
        with self.assertRaises(ValueError):
            bind_transformations(0,"ncc_manual",natal_stars={"Lian Zhen": True},
                                 palace_branches=tuple(range(12)),period_life_branch=0)
        with self.assertRaises(ValueError):
            bind_transformations(0,"ncc_manual",natal_stars={},
                                 palace_branches=(0,)*12,period_life_branch=0)


if __name__ == "__main__":
    unittest.main()
