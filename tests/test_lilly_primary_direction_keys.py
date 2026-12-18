import unittest
from collections import Counter
from fractions import Fraction

from tools.timing_tests.lilly_primary_direction_keys import (
    DEGREE_YDH, MINUTE_DH, MAGINUS_CELLS, MAGINUS_UNRESOLVED,
    maginus_table_second_differences,
    directional_arc, ptolemy_nominal_age, key_age_years, maginus_annual_key,
    maginus_table_key, printed_minute_cell, printed_naibod_age,
    degree_construction_residuals, minute_construction_residuals,
    degree_nearest_hour_rate_intersection, worked_table_residuals,
    maginus_printed_example_diagnostic,
)


class LillyPrimaryDirectionKeyTests(unittest.TestCase):
    def test_ptolemy_nominal_age(self):
        self.assertEqual(ptolemy_nominal_age(715), (11,11,0))
        self.assertEqual(ptolemy_nominal_age(1192), (19,10,12))
        self.assertEqual(key_age_years(715*60,key_arcseconds=3600), Fraction(143,12))

    def test_coordinate_wrap_and_explicit_reverse(self):
        for coord in ("ra","oa","od"):
            self.assertEqual(directional_arc(359*3600,3600,coordinate=coord,direction="forward"),7200)
            self.assertEqual(directional_arc(359*3600,3600,coordinate=coord,direction="converse"),358*3600)
            self.assertEqual(directional_arc(0,0,coordinate=coord,direction="forward"),0)
        self.assertEqual(maginus_annual_key(359*3600+1800,1800),3600)
        with self.assertRaises(ValueError):
            maginus_annual_key(3600,0)

    def test_maginus_actual_and_printed_rounded_key_are_distinct(self):
        self.assertEqual(maginus_annual_key(100*3600,100*3600+54*60),3240)
        self.assertEqual(maginus_table_key(6,6*60+37,omit_seconds=False),3265)
        self.assertEqual(maginus_table_key(6,6*60+30,omit_seconds=False),3261)
        self.assertEqual(maginus_table_key(6,6*60+31,omit_seconds=True),3240)
        for sign in range(12):
            self.assertEqual(maginus_table_key(sign,1799,omit_seconds=False),
                             maginus_table_key((sign+1)%12,0,omit_seconds=False))
        self.assertEqual(len(MAGINUS_CELLS),361)
        self.assertEqual(maginus_table_key(1,7*60,omit_seconds=False),56*60+32)
        with self.assertRaises(ValueError):
            maginus_table_key(7,60,omit_seconds=False)

    def test_full_maginus_grid_and_unknown_boundaries(self):
        self.assertEqual(MAGINUS_UNRESOLVED, {
            (7,1), (9,9), (9,15), (9,17), (10,3), (10,4),
            (10,5), (10,6), (10,7), (11,5), (11,22),
        })
        self.assertEqual(set(MAGINUS_CELLS) | MAGINUS_UNRESOLVED,
                         {(s,d) for s in range(12) for d in range(31)})
        self.assertFalse(set(MAGINUS_CELLS) & MAGINUS_UNRESOLVED)
        for sign in range(12):
            for degree in range(30):
                for minute in (0, 30, 31, 59):
                    key=(sign,degree+(minute>30))
                    if key in MAGINUS_UNRESOLVED:
                        with self.assertRaises(ValueError):
                            maginus_table_key(sign,degree*60+minute,omit_seconds=False)
                    else:
                        value=MAGINUS_CELLS[key]
                        self.assertEqual(maginus_table_key(sign,degree*60+minute,omit_seconds=False),value)
                        self.assertEqual(maginus_table_key(sign,degree*60+minute,omit_seconds=True),value//60*60)

    def test_maginus_literal_anomalies_not_smoothed(self):
        fixture={(1,27):(59,48),(6,22):(56,32),(6,24):(56,2),
                 (8,6):(64,27),(8,22):(66,30),(11,23):(53,36),(11,24):(53,43)}
        for key,(minutes,seconds) in fixture.items():
            self.assertEqual(MAGINUS_CELLS[key],minutes*60+seconds)
        residual=maginus_table_second_differences()
        self.assertEqual(residual[1,27],-41)
        self.assertEqual(residual[6,22],-58)
        self.assertEqual(residual[11,25],-60)
        self.assertEqual(sum(abs(v)>5 for v in residual.values()),16)
        self.assertNotIn((7,2),residual)  # unresolved neighbor
        self.assertEqual(min(MAGINUS_CELLS.values()),3216)
        self.assertEqual(max(MAGINUS_CELLS.values()),4013)

    def test_printed_maginus_example_arithmetic_conflicts(self):
        for arc,full,actual,printed in ((715,13,13,42),(1192,22,4,48)):
            a = maginus_printed_example_diagnostic(arc)
            self.assertEqual(a["full_years"],full)
            self.assertEqual(a["actual_remaining_arcminutes"],actual)
            self.assertEqual(a["printed_table_minute_component"],printed)
            self.assertEqual(a["printed_remainder_multiplier_hours"],162*printed)
            self.assertEqual(a["corrected_same_multiplier_hours"],162*actual)

    def test_source_naibod_two_examples_and_raw_anomalies(self):
        self.assertEqual(len(DEGREE_YDH),91)
        self.assertEqual(len(MINUTE_DH),61)
        self.assertEqual(printed_naibod_age(715),(12,33,14))
        self.assertEqual(printed_naibod_age(1192),(20,57,21))
        self.assertEqual(DEGREE_YDH[80],(81,62,24))
        self.assertEqual(printed_naibod_age(80*60),(81,63,0))
        self.assertEqual(printed_minute_cell(8),(44,10))
        self.assertEqual(printed_minute_cell(30),(185,4))
        self.assertEqual(printed_minute_cell(60),(374,14))
        self.assertEqual(printed_naibod_age(60),(1,5,8))
        self.assertIsNone(printed_minute_cell(39))
        with self.assertRaises(ValueError):
            printed_naibod_age(39)

    def test_table_construction_and_nonunique_hour_fit(self):
        self.assertEqual(Counter(degree_construction_residuals(year_hours=8766)),
                         {0:73,-1:16,1:1})
        self.assertEqual(Counter(degree_construction_residuals(year_hours=8760)),
                         {0:14,1:22,2:16,3:12,4:12,5:10,6:4})
        self.assertFalse(degree_nearest_hour_rate_intersection(year_hours=8766)["possible"])
        self.assertFalse(degree_nearest_hour_rate_intersection(year_hours=8760)["possible"])
        residual = minute_construction_residuals(year_hours=8766)
        self.assertEqual(Counter(residual.values()),{0:50,-1:6,-120:1,-3:1,96:1,None:1})
        self.assertEqual({i:d for i,d in residual.items() if d is not None and abs(d)>1},
                         {8:-120,30:-3,60:96})

    def test_worked_pages_preserve_literal_mismatches(self):
        a = worked_table_residuals(767)
        f = worked_table_residuals(780)
        self.assertEqual(len(a),26)
        self.assertEqual(len(f),18)
        self.assertEqual({x[0]:x[-1] for x in a if x[-1]}, {17:3,20:-128,22:3,26:5})
        self.assertEqual({x[0]:x[-1] for x in f if x[-1]}, {1:480,12:-2,14:-2394})
        self.assertEqual(sum(x[-1]==0 for x in a+f),37)

    def test_validation(self):
        for p in (-1,True,91*60):
            with self.assertRaises(ValueError):
                printed_naibod_age(p)
        with self.assertRaises(ValueError):
            directional_arc(0,0,coordinate="longitude",direction="forward")
        with self.assertRaises(ValueError):
            directional_arc(0,0,coordinate="ra",direction="both")
        with self.assertRaises(ValueError):
            key_age_years(1,key_arcseconds=0)
        with self.assertRaises(ValueError):
            maginus_table_key(0,0,omit_seconds=None)
