"""Generic calendar and annual sequence tests; no personal birth/event data."""
import sys
import unittest
from datetime import date, datetime, timedelta, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from ziwei_annual_families import (
    YEAR_FRONT, GENERAL_FRONT, annual_families, families_to_palaces,
    pre_major_childhood_palace,
)
from ziwei_annual_stars import calculate_annual_star_branches
from ziwei_classical_cycles import ZiWeiCycleInput, calculate_cycles
from ziwei_calendar import (
    BEIJING, PINS, YearBoundary, calendar_coordinates, calendar_snapshot,
    civil_day_year_labels, ganzhi, pinned_year_boundaries, year_label,
)


def at(y, m, d, h=0, minute=0, s=0, zone=BEIJING):
    return datetime(y, m, d, h, minute, s, tzinfo=zone)


# Published HKO Feb 2018 calendar is minute-resolution; used only as a
# declared rounded reference. Synthetic 2019/2020 records test arithmetic.
BOUNDARIES = {
    2018: YearBoundary(2018, date(2018, 2, 16), at(2018, 2, 4, 5, 28), "fixture"),
    2019: YearBoundary(2019, date(2019, 2, 5), at(2019, 2, 4, 11), "fixture"),
    2020: YearBoundary(2020, date(2020, 1, 25), at(2020, 2, 4, 17), "fixture"),
}


class AnnualFamilyTests(unittest.TestCase):
    def test_all_years_and_both_sequences(self):
        for y in range(12):
            f = annual_families(y)
            self.assertEqual(tuple(n for n, _ in f.year_front), YEAR_FRONT)
            self.assertEqual(tuple(n for n, _ in f.general_front), GENERAL_FRONT)
            self.assertEqual(tuple(b for _, b in f.year_front),
                             tuple((y + k) % 12 for k in range(12)))
            start = next(seed for group, seed in (
                ((2, 6, 10), 6), ((8, 0, 4), 0),
                ((5, 9, 1), 9), ((11, 3, 7), 3)) if y in group)
            self.assertEqual(tuple(b for _, b in f.general_front),
                             tuple((start + k) % 12 for k in range(12)))

    def test_legacy_overlap_and_homograph_not_merged(self):
        for y in range(12):
            f = dict(annual_families(y).year_front)
            a = calculate_annual_star_branches(y, 0)
            self.assertEqual((f["喪門"], f["吊客"], f["白虎"], f["天德"]),
                             (a.sangmen, a.diaoke, a.baihu, a.tian_de))
            self.assertEqual(f["官符"], a.guanfu)
            self.assertNotIn("官府", f)

    def test_nonidentity_palace_permutation_and_invalid_inputs(self):
        p = tuple((7 - k) % 12 for k in range(12))
        f = annual_families(2)
        m = families_to_palaces(f, p)
        for source, mapped in ((f.year_front, m.year_front),
                               (f.general_front, m.general_front)):
            self.assertEqual(tuple((n, p.index(b)) for n, b in source), mapped)
        for v in (-1, 12, True, 2.0):
            with self.assertRaises(ValueError):
                annual_families(v)
        for v in ((0,) * 12, (False,) + tuple(range(1, 12))):
            with self.assertRaises(ValueError):
                families_to_palaces(f, v)

    def test_childhood_only_before_major_start(self):
        for bureau in range(2, 7):
            for age in range(1, 17):
                expected = (0, 4, 5, 2, 10, 8)[age - 1] if age < bureau else None
                self.assertEqual(pre_major_childhood_palace(age, bureau), expected)
        for age, bureau in ((0, 2), (1, 7), (True, 3), (1, 2.0)):
            with self.assertRaises(ValueError):
                pre_major_childhood_palace(age, bureau)


class CalendarTests(unittest.TestCase):
    def test_both_boundary_orders_and_equality(self):
        for year in (2018, 2020):
            r = BOUNDARIES[year]
            cny = datetime.combine(r.lunar_new_year, datetime.min.time(), BEIJING)
            for mode, boundary in (("lunar_new_year", cny), ("li_chun", r.li_chun)):
                self.assertEqual(year_label(boundary - timedelta(microseconds=1),
                                           BOUNDARIES, mode=mode, civil_zone=BEIJING), year - 1)
                self.assertEqual(year_label(boundary, BOUNDARIES, mode=mode,
                                           civil_zone=BEIJING), year)
            middle = min(cny, r.li_chun) + timedelta(hours=1)
            labels = tuple(year_label(middle, BOUNDARIES, mode=mode,
                                      civil_zone=BEIJING)
                           for mode in ("lunar_new_year", "li_chun"))
            self.assertEqual(labels, (year-1, year) if year == 2018 else (year, year-1))

    def test_age_and_ganzhi_are_independent(self):
        birth, target = at(2018, 2, 10), at(2020, 2, 1)
        all_coords = {}
        for age_mode in ("lunar_new_year", "li_chun"):
            for birth_mode in ("lunar_new_year", "li_chun"):
                for annual_mode in ("lunar_new_year", "li_chun"):
                    c = calendar_coordinates(
                        birth, target, BOUNDARIES, age_mode=age_mode,
                        birth_ganzhi_mode=birth_mode, annual_ganzhi_mode=annual_mode,
                        civil_zone=BEIJING)
                    self.assertEqual(c.virtual_age, 4 if age_mode == "lunar_new_year" else 2)
                    self.assertEqual(c.birth_ganzhi_year,
                                     2017 if birth_mode == "lunar_new_year" else 2018)
                    self.assertEqual(c.target_ganzhi_year,
                                     2020 if annual_mode == "lunar_new_year" else 2019)
                    self.assertEqual((c.current_stem, c.current_branch), ganzhi(c.target_ganzhi_year))
                    all_coords[age_mode, birth_mode, annual_mode] = c
        self.assertEqual(len(set(all_coords.values())), 8)

    def test_same_instant_civil_zone_changes_only_lunar_boundary(self):
        t = at(2018, 2, 16)
        for mode, expected in (("lunar_new_year", (2018, 2017)),
                               ("li_chun", (2018, 2018))):
            self.assertEqual(tuple(year_label(t, BOUNDARIES, mode=mode, civil_zone=z)
                                   for z in (BEIJING, timezone.utc)), expected)

    def test_date_only_retains_both_possible_li_chun_labels(self):
        self.assertEqual(civil_day_year_labels(date(2018, 2, 4), BOUNDARIES,
                         mode="li_chun", civil_zone=BEIJING), (2017, 2018))
        self.assertEqual(civil_day_year_labels(date(2018, 2, 16), BOUNDARIES,
                         mode="lunar_new_year", civil_zone=BEIJING), (2018,))
        self.assertEqual(civil_day_year_labels(date(2018, 2, 3), BOUNDARIES,
                         mode="li_chun", civil_zone=BEIJING), (2017,))
        # UTC+8 Feb 4 at 05:28 is UTC Feb 3 at 21:28.
        self.assertEqual(civil_day_year_labels(date(2018, 2, 3), BOUNDARIES,
                         mode="li_chun", civil_zone=timezone.utc), (2017, 2018))

    def test_sexagenary_anchor_and_parity(self):
        self.assertEqual(ganzhi(1984), (0, 0))
        self.assertEqual(ganzhi(2018), (4, 10))
        self.assertEqual(ganzhi(2020), (6, 0))
        self.assertEqual(ganzhi(2044), (0, 0))
        self.assertTrue(all(s % 2 == b % 2 for s, b in map(ganzhi, range(1900, 2101))))

    def test_snapshot_integration(self):
        c = calendar_coordinates(at(2018, 2, 10), at(2020, 2, 1), BOUNDARIES,
                                 age_mode="lunar_new_year", birth_ganzhi_mode="li_chun", annual_ganzhi_mode="li_chun",
                                 civil_zone=BEIJING)
        p = tuple((7 - i) % 12 for i in range(12))
        cycles, stars, mapped, families, family_palaces = calendar_snapshot(
            c, natal_palace_branches=p, gender="male", five_element_bureau=4,
            decade_start_variant="classical_adjacent_palace",
            birth_lunar_month=2, birth_hour_branch=3)
        self.assertEqual(cycles.decade_index, 0)
        self.assertEqual(cycles.decade_palace_index, 11)
        self.assertEqual(cycles.tai_sui_branch, c.current_branch)
        self.assertEqual(stars.tai_sui, c.current_branch)
        self.assertEqual(mapped["tai_sui"], p.index(c.current_branch))
        self.assertEqual(dict(families.year_front)["歲建"], c.current_branch)
        self.assertEqual(dict(family_palaces.year_front)["歲建"], p.index(c.current_branch))

    def test_decade_walk_uses_branches_not_palace_index(self):
        # Traditional named palaces run backwards in branch order.
        for life in range(12):
            p = tuple((life-i) % 12 for i in range(12))
            for gender, polarity, direction in (("male", "yang", 1),
                                                ("female", "yin", 1),
                                                ("male", "yin", -1),
                                                ("female", "yang", -1)):
                for variant, initial in (("classical_adjacent_palace", 11 if direction==1 else 1),
                                         ("suanqiu_ziwei_chart_0_1_0", 0)):
                    for k in range(12):
                        r = calculate_cycles(ZiWeiCycleInput(
                            p, gender, polarity, 4, 0, 4+10*k, 0, variant))
                        self.assertEqual(r.decade_progression, "branch_order")
                        self.assertEqual(r.decade_palace_index, (initial-direction*k) % 12)
                        self.assertEqual(r.decade_palace_branch, (p[initial]+direction*k) % 12)
        p = tuple((-i) % 12 for i in range(12))
        corrected = calculate_cycles(ZiWeiCycleInput(p,"male","yang",4,0,14,0))
        legacy = calculate_cycles(ZiWeiCycleInput(
            p,"male","yang",4,0,14,0,decade_progression="legacy_palace_index"))
        self.assertEqual(corrected.decade_palace_index, 10)  # Fortune
        self.assertEqual(legacy.decade_palace_index, 0)  # erroneous Life
        self.assertEqual(legacy.decade_progression, "legacy_palace_index")
        with self.assertRaises(ValueError):
            calculate_cycles(ZiWeiCycleInput(p,"male","yang",4,0,14,0,
                                            decade_progression="unknown"))

    def test_bad_inputs_and_same_year(self):
        args = dict(age_mode="lunar_new_year", birth_ganzhi_mode="li_chun", annual_ganzhi_mode="li_chun", civil_zone=BEIJING)
        a = at(2018, 6, 1)
        self.assertEqual(calendar_coordinates(a, a, BOUNDARIES, **args).virtual_age, 1)
        for b, t in ((a, at(2018, 5, 1)), (a.replace(tzinfo=None), a),
                     (a, at(2021, 6, 1))):
            with self.assertRaises(ValueError):
                calendar_coordinates(b, t, BOUNDARIES, **args)
        mixed = dict(BOUNDARIES)
        mixed[2019] = YearBoundary(2019, date(2019, 2, 5), at(2019, 2, 4), "other")
        with self.assertRaises(ValueError):
            calendar_coordinates(a, at(2019, 6, 1), mixed, **args)
        with self.assertRaises(ValueError):
            year_label(a, BOUNDARIES, mode="unknown", civil_zone=BEIJING)

    def test_pinned_witnesses_against_hko_minute_reference(self):
        for package, expected in PINS.items():
            try:
                installed = version(package)
            except PackageNotFoundError:
                self.skipTest("optional pinned calendar witnesses not installed")
            if installed != expected:
                self.skipTest("optional pinned calendar witness version differs")
        a, b = pinned_year_boundaries(2018)
        for r in (a, b):
            self.assertEqual(r.lunar_new_year, date(2018, 2, 16))
            self.assertLess(abs((r.li_chun - BOUNDARIES[2018].li_chun).total_seconds()), 60)
        # Neither software's exact term instant may overwrite the other.
        midpoint = a.li_chun + (b.li_chun - a.li_chun) / 2
        self.assertNotEqual(
            year_label(midpoint, {2018: a}, mode="li_chun", civil_zone=BEIJING),
            year_label(midpoint, {2018: b}, mode="li_chun", civil_zone=BEIJING))


if __name__ == "__main__":
    unittest.main()
