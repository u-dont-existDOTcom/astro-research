import unittest
from tools.timing_tests.ziwei_wang_natal_placements import (
    scanned_natal_auxiliary_positions,tian_shang_shi_direction_hypotheses,scanned_life_body_leap_candidates,METAL_FOUR_ZIWEI,scanned_annual_horse,
)


class WangNatalPlacementTests(unittest.TestCase):
    def test_scanned_jia_shen_chou_hour_fixture(self):
        p=scanned_natal_auxiliary_positions(birth_year_branch=8,effective_natal_month=1,birth_hour_branch=1)["placements"]
        self.assertEqual((p["Huo Xing"],p["Ling Xing"]),(3,11))
        self.assertEqual((p["Tian Ma"],p["Tian Yao"],p["Tian Xing"]),(2,1,9))

    def test_partial_group_and_all_branch_arithmetic(self):
        for y in range(12):
            for h in range(12):
                for m in range(1,13):
                    r=scanned_natal_auxiliary_positions(birth_year_branch=y,effective_natal_month=m,birth_hour_branch=h)
                    p=r["placements"]
                    self.assertEqual(p["Tian Ma"],(2,11,8,5)[y%4])
                    self.assertEqual(p["Hong Luan"],(3-y)%12)
                    self.assertEqual((p["Tian Xi"]-p["Hong Luan"])%12,6)
                    self.assertEqual(p["Tian Yao"],m%12)
                    self.assertEqual(p["Tian Xing"],(8+m)%12)
                    self.assertEqual(p["Huo Xing"],(2+h)%12 if y in (0,4,8) else None)
                    self.assertEqual(p["Ling Xing"],(10+h)%12 if y in (0,4,8) else None)
                    self.assertIsNone(r["calendar_or_leap_policy"])
                    self.assertIsNone(r["event_outcome"])

    def test_q18_direction_and_ambiguity(self):
        for anchor in range(12):
            f=tian_shang_shi_direction_hypotheses(life_branch=anchor,major_limit_forward=True)
            b=tian_shang_shi_direction_hypotheses(life_branch=anchor,major_limit_forward=False)
            self.assertEqual(f["candidates"]["inclusive_six_positions"]["Tian Shang"],
                             b["candidates"]["inclusive_six_positions"]["Tian Shi"])
            self.assertEqual(f["candidates"]["exclusive_six_moves"],{"Tian Shang":(anchor+6)%12,"Tian Shi":(anchor+6)%12})
            self.assertIsNone(f["selected_arm"])

    def test_life_body_scanned_examples(self):
        for h,life,body in ((0,2,2),(1,1,3),(2,0,4)):
            row=scanned_life_body_leap_candidates(signed_natal_month=1,lunar_day=1,birth_hour_branch=h)
            self.assertTrue(all((a["life_branch"],a["body_branch"])==(life,body) for a in row["candidates"].values()))

    def test_leap_day15_boundary_and_month_wrap(self):
        for day,expected in ((14,(2,1,1)),(15,(2,1,2)),(16,(2,2,2))):
            r=scanned_life_body_leap_candidates(signed_natal_month=-1,lunar_day=day,birth_hour_branch=1)
            self.assertEqual(tuple(a["effective_month"] for a in r["candidates"].values()),expected)
            self.assertIsNone(r["selected_arm"])
            self.assertIsNone(r["calendar_meridian"])
        row=scanned_life_body_leap_candidates(signed_natal_month=-12,lunar_day=15,birth_hour_branch=0)
        self.assertEqual(tuple(a["effective_month"] for a in row["candidates"].values()),(1,12,1))
        for m,d,h in ((0,1,0),(13,1,0),(-2,31,0),(-2,1,12)):
            with self.assertRaises(ValueError):
                scanned_life_body_leap_candidates(signed_natal_month=m,lunar_day=d,birth_hour_branch=h)

    def test_metal_four_all_30_original_table_rows_match_kernel(self):
        from tools.timing_tests.ziwei_natal_core import principal_star_branches
        observed=tuple(dict(principal_star_branches(4,day))["Zi Wei"] for day in range(1,31))
        self.assertEqual(observed,METAL_FOUR_ZIWEI)

    def test_annual_horse_must_use_current_year(self):
        natal=scanned_natal_auxiliary_positions(birth_year_branch=0,effective_natal_month=1,birth_hour_branch=0)
        self.assertEqual(natal["placements"]["Tian Ma"],2)
        for y in range(12):
            row=scanned_annual_horse(current_year_branch=y)
            self.assertEqual(row["annual_tian_ma_branch"],(2,11,8,5)[y%4])
            self.assertIsNone(row["event_outcome"])
        self.assertNotEqual(scanned_annual_horse(current_year_branch=1)["annual_tian_ma_branch"],natal["placements"]["Tian Ma"])

    def test_refuse_invalid_or_implicit_calendar(self):
        for y,m,h in ((True,1,0),(0,-1,0),(0,13,0),(0,1,12)):
            with self.assertRaises(ValueError):
                scanned_natal_auxiliary_positions(birth_year_branch=y,effective_natal_month=m,birth_hour_branch=h)
        with self.assertRaises(ValueError):
            tian_shang_shi_direction_hypotheses(life_branch=0,major_limit_forward=1)
