from __future__ import annotations

import unittest

from tools.timing_tests.china_historical_civil_time import (
    dst_overlays_for_region,
    dst_overlays_for_date,
    load_registry,
    rules_for_region,
    rules_for_date,
)


class ChinaHistoricalCivilTimeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = load_registry()
        self.rules = {row["rule_id"]: row for row in self.registry["rules"]}
        self.overlays = {
            row["overlay_id"]: row for row in self.registry["dst_overlays"]
        }

    def test_every_rule_has_sources_and_explicit_default_policy(self) -> None:
        source_ids = set(self.registry["sources"])
        self.assertTrue(self.rules)
        for rule in self.rules.values():
            self.assertTrue(rule["source_ids"], rule["rule_id"])
            self.assertTrue(set(rule["source_ids"]) <= source_ids, rule["rule_id"])
            self.assertIsInstance(rule["default_eligible"], bool)
            self.assertIn("clock_context", rule)
            self.assertIn("adoption_status", rule)
            self.assertTrue(set(rule.get("conflicting_source_ids", [])) <= source_ids)
        for overlay in self.registry["dst_overlays"]:
            self.assertTrue(overlay["source_ids"], overlay["overlay_id"])
            self.assertTrue(set(overlay["source_ids"]) <= source_ids, overlay["overlay_id"])

    def test_five_zone_meridians_preserve_changbai_source_variants(self) -> None:
        expected = {
            "five-zone-1918-kunlun": 19_800,
            "five-zone-1918-huizang": 21_600,
            "five-zone-1918-longshu": 25_200,
            "five-zone-1918-zhongyuan": 28_800,
            "five-zone-1918-changbai": 30_600,
            "five-zone-1919-changbai-125e": 30_600,
            "five-zone-1919-changbai-125e-arithmetic": 30_000,
        }
        for rule_id, seconds in expected.items():
            rule = self.rules[rule_id]
            self.assertEqual(rule["offset_seconds"], seconds)
            if rule_id != "five-zone-1919-changbai-125e":
                self.assertEqual(round(rule["meridian_deg_east"] * 240), seconds, rule_id)
            self.assertFalse(rule["default_eligible"], rule_id)
        printed = self.rules["five-zone-1919-changbai-125e"]
        self.assertEqual(printed["source_printed_offset_seconds"], 30_600)
        self.assertEqual(printed["meridian_derived_offset_seconds"], 30_000)
        self.assertEqual(self.rules["five-zone-1919-framework-guangxi-witness"]["start_year_min"], 1919)

    def test_coast_time_is_not_nationwide(self) -> None:
        coast = rules_for_region("mainland_coast", 1910)
        ids = {r["rule_id"] for r in coast}
        self.assertIn("china-coast-time-1902", ids)
        self.assertIn("china-customs-utc8-from-1900", ids)
        general = rules_for_region("mainland_general", 1910)
        self.assertNotIn("china-coast-time-1902", {r["rule_id"] for r in general})

    def test_wartime_longshu_and_manchukuo_are_separate(self) -> None:
        national = rules_for_region("mainland_general", 1940)
        self.assertIn(25_200, {r["offset_seconds"] for r in national})
        manchukuo = rules_for_region("manchukuo", 1936)
        self.assertIn(28_800, {r["offset_seconds"] for r in manchukuo})
        manchukuo_1938 = rules_for_region("manchukuo", 1938)
        self.assertIn(32_400, {r["offset_seconds"] for r in manchukuo_1938})

    def test_guangxi_local_standard_is_distinct_from_longshu(self) -> None:
        rows_1938 = rules_for_region("guangxi", 1938)
        offsets_1938 = {r["offset_seconds"] for r in rows_1938}
        self.assertIn(25_200, offsets_1938)  # national Longshu plan
        self.assertIn(26_400, offsets_1938)  # Guangxi 110E standard
        self.assertIn(26_400, {r["offset_seconds"] for r in rules_for_date("guangxi", "1942-10-31")})
        self.assertIn(28_800, {r["offset_seconds"] for r in rules_for_date("guangxi", "1942-11-01")})

    def test_xinjiang_policy_milestones_are_distinct(self) -> None:
        beijing = self.rules["xinjiang-beijing-time"]
        self.assertEqual(beijing["start_date"], "1969-07-01")
        work_1975 = self.rules["xinjiang-urumqi-work-schedule-1975"]
        self.assertEqual(work_1975["start_date"], "1975-05-01")
        provincewide = self.rules["xinjiang-urumqi-provincewide-from-1986-02-01"]
        self.assertEqual(provincewide["start_date"], "1986-02-01")

    def test_harbin_railway_offset_is_not_silently_assigned(self) -> None:
        rows = rules_for_region("harbin_cer", 1930)
        by_id = {r["rule_id"]: r for r in rows}
        self.assertIsNone(by_id["harbin-chinese-eastern-railway-time"]["offset_seconds"])
        provisional = by_id["harbin-legacy-database-0830-candidate"]
        self.assertEqual(provisional["offset_seconds"], 30_600)
        self.assertFalse(provisional["default_eligible"])

    def test_harbin_1926_relative_railway_offset_is_not_misused_as_absolute(self) -> None:
        relation = self.registry["relative_time_relations"][0]
        self.assertEqual(relation["relative_offset_seconds"], 4_980)
        self.assertIsNone(relation["absolute_utc_offsets"])
        self.assertEqual(relation["source_id"], "Bradshaw_1926_RailwayTime")
        self.assertEqual(self.rules["harbin-chinese-eastern-railway-time"]["offset_seconds"], None)

    def test_xinjiang_returns_both_clock_bases(self) -> None:
        rows = rules_for_region("xinjiang", 1990)
        offsets = {r["offset_seconds"] for r in rows}
        self.assertIn(21_600, offsets)
        self.assertIn(28_800, offsets)
        overlay = dst_overlays_for_region("xinjiang", 1990)
        self.assertEqual(len(overlay), 1)
        self.assertIn("conditional", overlay[0]["adoption_status"])

    def test_tibet_transition_is_year_level_not_false_precision(self) -> None:
        before = rules_for_region("tibet", 1955)
        after = rules_for_region("tibet", 1960)
        self.assertIn(21_600, {r["offset_seconds"] for r in before})
        self.assertIn(28_800, {r["offset_seconds"] for r in after})
        self.assertIn(
            "exact 1959 transition date is not established here",
            self.rules["tibet-utc6-until-1959"]["notes"],
        )

    def test_1949_beijing_time_transition_keeps_dispute_visible(self) -> None:
        rows = rules_for_region("beijing", 1949)
        ids = {r["rule_id"] for r in rows}
        self.assertIn("beijing-time-first-broadcast-label-1949", ids)
        self.assertIn("beijing-apparent-solar-time-disputed-1949-1950", ids)
        self.assertEqual(self.rules["beijing-apparent-solar-time-disputed-1949-1950"]["offset_seconds"], 28_560)
        self.assertEqual(self.rules["beijing-time-utc8-general"]["start_year_min"], 1954)
        self.assertEqual(self.rules["beijing-time-utc8-city-by-city-1950-1953"]["end_year_max"], 1953)

    def test_exact_jurisdiction_boundary_dates(self) -> None:
        hk_before = rules_for_date("hong_kong", "1904-10-29")
        hk_after = rules_for_date("hong_kong", "1904-10-30")
        self.assertIn(27_402, {r["offset_seconds"] for r in hk_before})
        self.assertIn(28_800, {r["offset_seconds"] for r in hk_after})
        self.assertNotIn(27_402, {r["offset_seconds"] for r in hk_after})

        taiwan_before = rules_for_date("taiwan", "1937-09-30")
        taiwan_after = rules_for_date("taiwan", "1937-10-01")
        self.assertIn(28_800, {r["offset_seconds"] for r in taiwan_before})
        self.assertIn(32_400, {r["offset_seconds"] for r in taiwan_after})

        macau_before = rules_for_date("macau", "1941-12-21")
        macau_after = rules_for_date("macau", "1941-12-22")
        self.assertIn(28_800, {r["offset_seconds"] for r in macau_before})
        self.assertIn(32_400, {r["offset_seconds"] for r in macau_after})

    def test_mainland_dst_dates_and_1992_stop(self) -> None:
        dst = dst_overlays_for_region("mainland_general", 1986)
        self.assertEqual(dst[0]["dates_by_year"]["1986"]["start"], "1986-05-04")
        self.assertEqual(dst[0]["dates_by_year"]["1986"]["end"], "1986-09-14")
        dst_1991 = dst_overlays_for_region("mainland_general", 1991)
        self.assertEqual(dst_1991[0]["dates_by_year"]["1991"]["start"], "1991-04-14")
        self.assertEqual(dst_1991[0]["dates_by_year"]["1991"]["end"], "1991-09-15")
        self.assertEqual(dst_overlays_for_region("mainland_general", 1992), [])

    def test_dst_date_lookup_marks_partial_transition_days(self) -> None:
        interior = dst_overlays_for_date("mainland_general", "1986-06-01")
        self.assertEqual(interior[0]["date_status"], "within_published_dst_interval")
        start = dst_overlays_for_date("mainland_general", "1986-05-04")
        self.assertEqual(start[0]["date_status"], "transition_date_requires_time_of_day")
        end = dst_overlays_for_date("mainland_general", "1986-09-14")
        self.assertEqual(end[0]["date_status"], "transition_date_requires_time_of_day")
        self.assertEqual(dst_overlays_for_date("mainland_general", "1992-06-01"), [])
        hk = dst_overlays_for_date("hong_kong", "1970-06-01")
        self.assertEqual(hk[0]["date_status"], "possible_overlay_but_exact_dates_not_in_registry")

    def test_hong_kong_macau_taiwan_have_separate_clock_histories(self) -> None:
        self.assertIn(
            32_400,
            {r["offset_seconds"] for r in rules_for_region("hong_kong", 1942)},
        )
        self.assertIn(
            28_800,
            {r["offset_seconds"] for r in rules_for_region("macau", 1940)},
        )
        self.assertIn(
            32_400,
            {r["offset_seconds"] for r in rules_for_region("taiwan", 1940)},
        )
        self.assertTrue(dst_overlays_for_region("hong_kong", 1970))
        self.assertTrue(dst_overlays_for_region("macau", 1970))
        self.assertTrue(dst_overlays_for_region("taiwan", 1979))

    def test_no_single_offset_selector_is_exposed(self) -> None:
        rows = rules_for_region("xinjiang", 1990)
        self.assertGreaterEqual(len(rows), 2)
        self.assertFalse(hasattr(
            __import__("tools.timing_tests.china_historical_civil_time", fromlist=["x"]),
            "resolve_offset",
        ))



class HarbinHistoricalIntervalTests(unittest.TestCase):
    """Harbin railway, government and almanac clocks remain separate candidates."""

    def setUp(self) -> None:
        self.registry = load_registry()
        self.rules = {row["rule_id"]: row for row in self.registry["rules"]}
        self.relations = {
            row["relation_id"]: row for row in self.registry["relative_time_relations"]
        }

    def test_1917_1918_jacar_records_bound_a_relative_one_hour_change(self) -> None:
        base = self.rules["harbin-chinese-eastern-railway-time"]
        self.assertIsNone(base["offset_seconds"])
        self.assertIn("Harbin_1917_JACAR", base["source_ids"])
        self.assertIn("Harbin_1918_JACAR", base["source_ids"])

        start = dst_overlays_for_date("harbin", "1917-07-16")
        self.assertEqual(len(start), 1)
        self.assertEqual(start[0]["offset_delta_seconds"], 3600)
        self.assertEqual(start[0]["date_status"], "transition_date_requires_time_of_day")

        interior = dst_overlays_for_date("harbin", "1917-07-17")
        self.assertEqual(interior[0]["date_status"], "within_published_dst_interval")

        restoration = dst_overlays_for_date("harbin", "1918-01-11")
        self.assertEqual(len(restoration), 1)
        self.assertEqual(restoration[0]["date_status"], "transition_date_requires_time_of_day")
        self.assertIsNone(base["offset_seconds"])

    def test_1919_harbin_irkutsk_relation_is_not_misclassified_as_dst(self) -> None:
        relation = self.relations["harbin-cer-vs-irkutsk-1919-plus-90m"]
        self.assertEqual(relation["relative_offset_seconds"], 90 * 60)
        self.assertIsNone(relation["absolute_utc_offsets"])
        self.assertEqual(relation["source_id"], "Harbin_1919_JACAR")
        self.assertEqual(dst_overlays_for_date("harbin", "1919-07-01"), [])

    def test_1924_guide_and_1925_timetable_support_0826_for_those_editions(self) -> None:
        rule_1924 = next(
            row for row in rules_for_date("harbin", "1924-12-01")
            if row["rule_id"] == "harbin-cer-local-standard-0826-1924-1925"
        )
        rule_1925 = next(
            row for row in rules_for_date("harbin", "1925-06-01")
            if row["rule_id"] == "harbin-cer-local-standard-0826-1924-1925"
        )
        self.assertEqual(rule_1924["offset_seconds"], 8 * 3600 + 26 * 60)
        self.assertEqual(rule_1925["offset_seconds"], 8 * 3600 + 26 * 60)
        self.assertFalse(rule_1924["default_eligible"])

        guide_relation = self.relations["harbin-cer-vs-china-time-1924-plus-26m"]
        timetable_relation = self.relations["harbin-cer-vs-south-manchuria-1925-plus-26m"]
        japan_relation = self.relations["harbin-cer-vs-japan-korea-1925-minus-34m"]
        self.assertEqual(guide_relation["relative_offset_seconds"], 26 * 60)
        self.assertEqual(timetable_relation["relative_offset_seconds"], 26 * 60)
        self.assertEqual(japan_relation["relative_offset_seconds"], -34 * 60)
        self.assertEqual(japan_relation["derived_absolute_offset_candidate_seconds"], 8 * 3600 + 26 * 60)

    def test_1926_bradshaw_is_a_conditional_candidate_not_an_outlier_or_default(self) -> None:
        relation = self.relations["harbin-cer-vs-south-manchuria-railway-1926"]
        self.assertEqual(relation["relative_offset_seconds"], 83 * 60)
        self.assertEqual(relation["conditional_absolute_offset_candidate_seconds"], 9 * 3600 + 23 * 60)
        self.assertIn("not explicit", relation["conditional_assumption"].lower())

        candidate = self.rules["harbin-cer-bradshaw-0923-derived-candidate-1926"]
        self.assertEqual(candidate["offset_seconds"], 9 * 3600 + 23 * 60)
        self.assertFalse(candidate["default_eligible"])
        self.assertIn("conditional", candidate["adoption_status"])

    def test_1932_government_and_railway_implementation_dates_are_separate(self) -> None:
        april = rules_for_date("harbin", "1932-04-02")
        government = next(row for row in april if row["rule_id"] == "manchukuo-120e-1932-1936")
        self.assertEqual(government["offset_seconds"], 8 * 3600)
        self.assertIn("November 15", government["notes"])
        self.assertIn("November 17", government["notes"])

        before_railway_change = rules_for_date("harbin", "1932-11-16")
        self.assertFalse(any(
            row["rule_id"] == "harbin-cer-standard-0800-from-1932-11-17"
            for row in before_railway_change
        ))

        after_railway_change = rules_for_date("harbin", "1932-11-17")
        railway = next(
            row for row in after_railway_change
            if row["rule_id"] == "harbin-cer-standard-0800-from-1932-11-17"
        )
        self.assertEqual(railway["offset_seconds"], 8 * 3600)
        self.assertIn("Harbin_1932_JACAR", railway["source_ids"])

    def test_1937_manchukuo_135e_standard_has_almanac_witness(self) -> None:
        rule = next(
            row for row in rules_for_date("harbin", "1937-01-01")
            if row["rule_id"] == "manchukuo-135e-1937-1945"
        )
        self.assertEqual(rule["offset_seconds"], 9 * 3600)
        self.assertIn("ManchuriaAlmanacs_2019", rule["source_ids"])
        self.assertFalse(rule["default_eligible"])

    def test_harbin_clock_candidates_never_select_an_automatic_default(self) -> None:
        for when in ("1917-08-01", "1925-06-01", "1926-06-01", "1930-06-01", "1932-06-01", "1937-01-01"):
            for row in rules_for_date("harbin", when):
                self.assertFalse(row["default_eligible"], (when, row["rule_id"]))


if __name__ == "__main__":
    unittest.main()
