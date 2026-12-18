from __future__ import annotations

import unittest

from tools.timing_tests.china_historical_civil_time import (
    dst_overlays_for_region,
    dst_overlays_for_date,
    load_registry,
    rules_for_region,
    rules_for_date,
    manchukuo_official_transition_diagnostic,
)


class ChinaHistoricalCivilTimeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = load_registry()
        self.rules = {row["rule_id"]: row for row in self.registry["rules"]}
        self.overlays = {
            row["overlay_id"]: row for row in self.registry["dst_overlays"]
        }

    def test_xian_followups_do_not_imply_fixed_local_clock(self):
        source_ids = self.registry["sources"]
        self.assertIn("XianWestCapitalDaily19360404", source_ids)
        self.assertIn("still being prepared", source_ids["XianWestCapitalDaily19360404"]["supports"][0])
        row = next(r for r in self.registry["relative_time_relations"]
                   if r["relation_id"] == "xian-radio-standard-vs-local-19361003")
        self.assertEqual(row["relative_offset_seconds"], 2700)
        self.assertEqual(row["direction"], "clock_a_ahead_of_clock_b")
        self.assertIsNone(row["absolute_utc_offsets"])
        self.assertIn(row["source_id"], source_ids)

    def test_radio_source_differences_preserve_approximation_and_clock_context(self):
        rows = {r["relation_id"]:r for r in self.registry["relative_time_relations"]}
        for date,seconds in (("19360801",3600),("19360805",3000)):
            r = rows["xian-radio-nanjing-vs-local-"+date]
            self.assertEqual(r["relative_offset_seconds"],seconds)
            self.assertIn("approximate",r["relative_offset_precision"])
            self.assertIsNone(r["absolute_utc_offsets"])
        s=self.registry["sources"]
        self.assertIn("120°E",s["XianWestCapitalDaily19360728"]["supports"][0])
        self.assertIn("investigate",s["XianWestCapitalDaily19360515"]["supports"][0])
        self.assertFalse(self.rules["xian-1936-120e-standard"]["default_eligible"])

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
        self.assertIn(26_400, offsets_1938)  # 110E source documented in June 1938
        self.assertIn(28_800, offsets_1938)  # year-level Zhongyuan candidate
        local_110 = self.rules["guangxi-local-standard-110e-1933-1942"]
        self.assertEqual(local_110["start_date"], "1933-09-15")
        self.assertNotIn("start_not_before",local_110)
        self.assertFalse(any(r["rule_id"]==local_110["rule_id"] for r in rules_for_date("guangxi","1933-09-14")))
        matched=next(r for r in rules_for_date("guangxi","1933-09-15") if r["rule_id"]==local_110["rule_id"])
        self.assertEqual(matched["start_date_resolution"],"exact_day")
        self.assertEqual(local_110["policy_approval_date"], "1933-09-01")
        self.assertEqual(local_110["candidate_first_use_notation"], "二二、九、十五")
        self.assertIn("no exact time", local_110["start_boundary_status"])
        self.assertEqual(local_110["end_year_max"], 1938)
        self.assertFalse(local_110["default_eligible"])

        rows_1939 = rules_for_region("guangxi", 1939)
        self.assertIn(25_200, {r["offset_seconds"] for r in rows_1939})  # Longshu candidate
        longshu = self.rules["guangxi-longshu-wartime-1939"]
        self.assertIn("guangxi-longshu-wartime-1939", {r["rule_id"] for r in rows_1939})
        self.assertIn("year-level candidate", longshu["start_boundary_status"])
        self.assertIsNone(longshu["end_date"])
        self.assertEqual(longshu["candidate_end_date"], "1942-10-31")
        self.assertIn("not a hard boundary", longshu["end_boundary_status"])
        offsets_oct = {r["offset_seconds"] for r in rules_for_date("guangxi", "1942-10-31")}
        offsets_nov = {r["offset_seconds"] for r in rules_for_date("guangxi", "1942-11-01")}
        self.assertIn(25_200, offsets_oct)
        self.assertIn(25_200, offsets_nov)  # uncertain Longshu end remains a candidate
        self.assertIn(28_800, offsets_nov)  # handwritten 120E candidate also remains

    def test_guangxi_1933_and_1942_source_provenance_is_not_overstated(self) -> None:
        original = self.registry["sources"]["Guangxi_StandardTime_1933_Report"]
        self.assertIn("1933-09-01", original["supports"][0])
        self.assertEqual(original["reported_implementation_date"],"1933-09-15")
        self.assertIn("exact hour", original["limitations"][0])
        annotation = self.registry["sources"]["Guangxi_1942_HandwrittenAnnotation"]
        self.assertIn("undated", annotation["source_type"])
        self.assertIn("not the 1942 provincial order", annotation["limitations"][1])
        rule = self.rules["guangxi-local-standard-120e-from-1942-11-01"]
        self.assertIn("Guangxi_1942_HandwrittenAnnotation", rule["source_ids"])
        self.assertFalse(rule["default_eligible"])

    def test_guangxi_gazette_holdings_are_acquisition_leads_not_clock_evidence(self) -> None:
        sources = self.registry["sources"]
        nccu_id = "Guangxi_Gazette_NCCU_A0154"
        nii_id = "Guangxi_Gazette_NII_AA12806367"
        nccu = sources[nccu_id]["catalogue_metadata"]
        nii = sources[nii_id]["catalogue_metadata"]
        self.assertEqual(nccu["acquisition_item_id"], "A0154")
        self.assertEqual((nccu["coverage_start_month"], nccu["coverage_end_month"]),
                         ("1942-10", "1942-12"))
        self.assertEqual((nccu["issue_start"], nccu["issue_end"]), (1500, 1576))
        self.assertEqual(nii["catalogue_record_id"], "AA12806367")
        reprint_id="Guangxi_Gazette_NLCPress_2021_91vol"
        self.assertEqual(sources[reprint_id]["catalogue_metadata"]["volume_count"],91)
        self.assertEqual(sources[reprint_id]["catalogue_metadata"]["target_volumes"][3]["issue_start"],1496)
        for row in self.rules.values():
            self.assertTrue({nccu_id, nii_id,reprint_id}.isdisjoint(row["source_ids"]))
        rows = rules_for_date("guangxi", "1942-11-01")
        self.assertTrue({25_200, 28_800} <= {row["offset_seconds"] for row in rows})
        self.assertFalse(self.rules["guangxi-local-standard-120e-from-1942-11-01"]["default_eligible"])

    def test_1935_railway_report_scopes_calibration_and_station_clocks(self):
        sid="RailwayMagazine1935V1No4_MinistryAugustReport"
        self.assertEqual(self.registry["sources"][sid]["reported_implementation_date"],"1935-07-25")
        for token in ("pingdiquan_station","tongguan_station"):
            self.assertFalse(any(r["rule_id"].startswith("railway-1935-") for r in rules_for_date(token,"1935-07-24")))
            rows=[r for r in rules_for_date(token,"1935-07-25") if r["rule_id"].startswith("railway-1935-")]
            self.assertEqual({r["offset_seconds"] for r in rows},{25200,28800})
            self.assertTrue(all(not r["default_eligible"] and r["source_ids"]==[sid] for r in rows))
        for token in ("national_railways_non_northeast","ping_sui_railway","longhai_railway"):
            self.assertEqual([r["offset_seconds"] for r in rules_for_date(token,"1935-07-25") if r["rule_id"].startswith("railway-1935-")],[28800])
        for token in ("xian","guangxi","harbin","zone_zhongyuan"):
            self.assertFalse(any(r["rule_id"].startswith("railway-1935-") for r in rules_for_date(token,"1935-07-25")))

    def test_original_1945_gazette_distinguishes_approval_from_local_use(self):
        key = "NationalGovernmentGazette_1945_Yu945_p6"
        source = self.registry["sources"][key]
        reprint = self.registry["sources"]["ResourceCommitteeGazette_1946_V10_p27"]
        self.assertEqual(source["prior_policy_approval_date"], "1939-05-11")
        self.assertEqual(source["revision_date"], "1945-11-26")
        self.assertEqual(source["executive_yuan_revision_approval_not_later_than"], "1945-11-26")
        self.assertEqual(source["publication_date"], "1945-12-29")
        self.assertIsNone(source["revision_approval_exact_date"])
        self.assertIsNone(source["local_implementation_exact_date"])
        self.assertEqual(source["institutional_clock_calibration"], "daily")
        self.assertEqual({(r["zone_name"], r["derived_offset_seconds"]) for r in source["zone_scheme_as_printed"]},
                         {(r["zone_name"], r["derived_offset_seconds"]) for r in reprint["zone_scheme_as_printed"]})
        self.assertIn("崑崙區 (Kunlun)", {r["zone_name"] for r in source["zone_scheme_as_printed"]})
        rule = self.rules["postwar-five-zone-restoration"]
        self.assertIsNone(rule["start_date"])
        self.assertFalse(rule["default_eligible"])
        self.assertIn(key, rule["source_ids"])
        for zone in ("kunlun","huizang","longshu","zhongyuan","changbai"):
            rid = "postwar-five-zone-"+zone
            self.assertNotIn(rid, {r["rule_id"] for r in rules_for_date("zone_"+zone, "1945-11-25")})
            row = next(r for r in rules_for_date("zone_"+zone, "1945-11-26") if r["rule_id"] == rid)
            self.assertFalse(row["default_eligible"])
            self.assertEqual(row["start_date_resolution"], "not_before_day")
            self.assertIn(key, row["source_ids"])
        self.assertEqual(self.rules["1939-national-longshu-temporary"]["start_date"], "1939-06-01")
        self.assertEqual(self.rules["1939-national-longshu-temporary"]["prior_policy_authorization_date"], "1939-05-11")

    def test_1948_boundary_revision_is_a_separate_approved_map_variant(self) -> None:
        source = self.registry["sources"]["RoadBulletin_1948_V11_Issues24_25_p14_15"]
        rule = self.rules["postwar-five-zone-boundary-revision-1948"]
        self.assertEqual(source["circular_date"], "1948-04-13")
        self.assertEqual(source["cited_interior_ministry_letter"]["date"], "1948-03-03")
        self.assertEqual(source["cited_transport_ministry_order"]["date"], "1948-03-30")
        self.assertEqual(source["publication_date"], "1948-04-30")
        self.assertEqual(source["revision_approval_not_later_than"], "1948-03-03")
        self.assertIsNone(source["revision_approval_exact_date"])
        self.assertIn("Executive Yuan approval", source["approval_status"])
        self.assertEqual(rule["start_year_min"], 1948)
        self.assertIsNone(rule["offset_seconds"])
        self.assertFalse(rule["default_eligible"])
        self.assertEqual(
            [(r["ordinal"],r["zone_label"],r["meridian_deg_east"],r["derived_offset_seconds"])
             for r in source["printed_zone_text_as_seen"]],
            [("甲","長白區",127.5,30600),("乙","中原區",120,28800),
             ("丙","隴蜀區",105,25200),("丁","新藏區",90,21600),
             ("戊","崑崙區",82.5,19800)])
        self.assertIn("has not been georeferenced", source["limitations"][1])
        self.assertNotIn("zone_kashi", rule["region_scope"])

    def test_1948_telegraph_method_distinguishes_regional_clocks_and_common_reference(self):
        postal_id = "TaiwanPostalTelegraphGazette_1948_V4_No1_p10"
        source = self.registry["sources"][postal_id]
        road = self.registry["sources"]["RoadBulletin_1948_V11_Issues24_25_p14_15"]
        self.assertEqual(source["circular_date"],"1948-06-12")
        self.assertEqual(source["issue_cover_nominal_date"],"1948-06-01")
        self.assertIsNone(source["publication_exact_date"])
        self.assertEqual(source["policy_effective_date"],"1948-07-01")
        self.assertEqual(
            {(r["zone_label"],r["derived_offset_seconds"]) for r in source["zone_scheme_as_printed"]},
            {(r["zone_label"],r["derived_offset_seconds"]) for r in road["printed_zone_text_as_seen"]})
        self.assertEqual(
            [r["corresponding_zone_time_at_zhongyuan_noon"] for r in source["zone_scheme_as_printed"]],
            ["12:00","11:00","10:00","09:30","12:30"])
        for region in ("guangxi","xian","chengdu","xinjiang","tibet","taiwan"):
            previous = rules_for_date(region,"1948-06-30")
            self.assertFalse(any(r["rule_id"].startswith("postwar-1948-telegraph-") for r in previous))
            rows = [r for r in rules_for_date(region,"1948-07-01")
                    if r["rule_id"].startswith("postwar-1948-telegraph-")]
            self.assertTrue(rows)
            self.assertTrue(all(not r["default_eligible"] for r in rows))
            self.assertTrue(all(r["start_date_resolution"]=="exact_day" for r in rows))
            self.assertTrue(all(postal_id in r["source_ids"] for r in rows))
        for region in ("guangxi","xian","chengdu"):
            self.assertEqual({r["offset_seconds"] for r in rules_for_date(region,"1948-07-01")
                              if r["rule_id"].startswith("postwar-1948-telegraph-")}, {25200,28800})
        for region in ("xinjiang","tibet"):
            self.assertEqual({r["offset_seconds"] for r in rules_for_date(region,"1948-07-01")
                              if r["rule_id"].startswith("postwar-1948-telegraph-")}, {19800,21600,28800})
        self.assertEqual(self.rules["postwar-1948-telegraph-common-zhongyuan-signal-reference"]["clock_context"],
                         ["telecom","signal-reference","institutional-calibration"])
        self.assertEqual(self.rules["xinjiang-local-time-utc6"]["start_year_min"],1954)
        self.assertNotIn(postal_id,self.rules["xinjiang-local-time-utc6"]["source_ids"])

    def test_1948_cross_zone_railway_time_is_not_a_civil_clock_rule(self) -> None:
        rule = self.rules["postwar-cross-zone-railway-time-1948"]
        self.assertIsNone(rule["offset_seconds"])
        self.assertEqual(rule["clock_context"], ["railway", "inter-zone", "station-time-change"])
        self.assertIn("FengLei_2020_TimeZonePolitics", rule["source_ids"])
        self.assertIn("original Traffic Gazette issue has not yet been retrieved", rule["adoption_status"])
        self.assertFalse(rule["default_eligible"])

    def test_pingjin_1948_train_order_distinguishes_office_clock_and_national_rule(self):
        sid = "PingjinRailwayGazette_1948_V3_No42_p2"
        source = self.registry["sources"][sid]
        self.assertEqual(source["order_date"], "1948-05-04")
        self.assertEqual(source["publication_date"], "1948-05-04")
        self.assertIn("PDF p149", source["source_locator"])
        for token in ("ping_sui_railway","pingjin_railway_administration"):
            self.assertFalse(any(r["rule_id"].startswith("pingjin-1948-")
                for r in rules_for_date(token,"1948-05-03")))
            rows = {r["rule_id"]:r for r in rules_for_date(token,"1948-05-04") if r["rule_id"].startswith("pingjin-1948-")}
            self.assertEqual(len(rows),2)
            train = rows["pingjin-1948-zhongyuan-train-operations"]
            office = rows["pingjin-1948-regional-office-clock-permission"]
            self.assertEqual(train["offset_seconds"],28800)
            self.assertIsNone(office["offset_seconds"])
            self.assertEqual(train["clock_context"],["railway","train-operations"])
            self.assertIn("administrative-office", office["clock_context"])
            self.assertTrue(all(r["start_date_resolution"] == "not_before_day" and not r["default_eligible"] for r in rows.values()))
        for token in ("xian","zone_zhongyuan","railway_cross_zone","longhai_railway"):
            self.assertFalse(any(r["rule_id"].startswith("pingjin-1948-")
                for r in rules_for_date(token,"1948-05-04")))
        self.assertIsNone(self.rules["postwar-cross-zone-railway-time-1948"]["offset_seconds"])

    def test_1954_almanac_and_newspaper_keep_official_claim_and_direct_witness_separate(self) -> None:
        almanac = self.registry["sources"]["ChinaAstronomicalAlmanac_1954"]
        newspaper = self.registry["sources"]["PeopleDaily_1954_06_22_SolarEclipse"]
        self.assertEqual(almanac["catalogue_metadata"]["catalogue_record_id"], "10253517")
        self.assertTrue(any("temporarily used the 120°E" in item for item in almanac["supports"]))
        self.assertTrue(any("not yet been directly inspected" in item for item in almanac["limitations"]))
        self.assertTrue(any("Xinjiang and Tibet use 90°E" in item for item in newspaper["supports"]))
        self.assertTrue(any("does not prove that every household" in item for item in newspaper["limitations"]))

    def test_tibet_xinjiang_1962_exception_is_observation_not_conversion(self):
        from tools.timing_tests.china_historical_civil_time import clock_adoption_observations_for_region
        sid = "XinHunanBao_1962_08_18_TimeService"
        rows = clock_adoption_observations_for_region("tibet")
        self.assertEqual(rows, clock_adoption_observations_for_region("xinjiang"))
        self.assertEqual({r["publication_date"] for r in rows}, {"1957-12-29", "1962-08-18"})
        direct = next(r for r in rows if r["source_id"] == sid)
        self.assertEqual(direct["evidence_status"], "direct_original_print_scan_of_reprint")
        self.assertEqual(direct["reference_offset_seconds"], 28800)
        self.assertIsNone(direct["local_offset_seconds"])
        self.assertFalse(direct["reported_general_reference_adoption"])
        self.assertFalse(direct["default_eligible"])
        self.assertIn(sid, self.rules["tibet-beijing-time-after-1959"]["conflicting_source_ids"])
        self.assertEqual(clock_adoption_observations_for_region("guangxi"), [])
        for region in ("tibet", "xinjiang"):
            self.assertFalse(any(r.get("source_id") == sid or sid in r["source_ids"]
                                 for r in rules_for_date(region, "1962-08-18")))

    def test_1954_regional_time_table_confirms_xinjiang_and_tibet_utc6(self) -> None:
        xinjiang = rules_for_date("xinjiang", "1954-06-22")
        tibet = rules_for_date("tibet", "1954-06-22")
        self.assertIn(21_600, {r["offset_seconds"] for r in xinjiang})
        self.assertIn(21_600, {r["offset_seconds"] for r in tibet})
        self.assertIn(
            "PeopleDaily_1954_06_22_SolarEclipse",
            self.rules["tibet-utc6-until-1959"]["source_ids"],
        )
        self.assertIn(
            "PeopleDaily_1954_06_22_SolarEclipse",
            self.rules["beijing-time-utc8-general"]["source_ids"],
        )

    def test_xinjiang_policy_milestones_are_distinct(self) -> None:
        beijing = self.rules["xinjiang-beijing-time"]
        self.assertEqual(beijing["start_date"], "1969-07-01")
        work_1975 = self.rules["xinjiang-urumqi-work-schedule-1975"]
        self.assertEqual(work_1975["start_date"], "1975-05-01")
        provincewide = self.rules["xinjiang-urumqi-provincewide-from-1986-02-01"]
        self.assertEqual(provincewide["start_date"], "1986-02-01")
        local = self.rules["xinjiang-local-time-utc6"]
        self.assertEqual(local["start_year_min"], 1954)
        self.assertIn("PeopleDaily_1954_06_22_SolarEclipse", local["source_ids"])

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

    def test_tibet_transition_preserves_1959_and_late_1960_beijing_time_candidates(self) -> None:
        before = rules_for_region("tibet", 1955)
        transition_1959 = rules_for_region("tibet", 1959)
        transition_1960 = rules_for_region("tibet", 1960)
        self.assertIn(21_600, {r["offset_seconds"] for r in before})
        self.assertIn(21_600, {r["offset_seconds"] for r in transition_1959})
        self.assertIn(28_800, {r["offset_seconds"] for r in transition_1959})
        self.assertEqual({r["offset_seconds"] for r in transition_1960}, {21_600,28_800})
        self.assertIn(
            "conjectures a second-half-1959 switch",
            self.rules["tibet-utc6-until-1959"]["notes"],
        )
        self.assertIn(
            "latter half of 1960",
            self.rules["tibet-beijing-time-after-1959"]["notes"],
        )
        self.assertFalse(self.rules["tibet-beijing-time-1959-candidate"]["default_eligible"])
        self.assertFalse(self.rules["tibet-beijing-time-after-1959"]["default_eligible"])
        self.assertNotIn(
            "tibet-beijing-time-after-1959",
            {r["rule_id"] for r in rules_for_date("tibet", "1960-06-30")},
        )
        late_1960 = next(
            r for r in rules_for_date("tibet", "1960-07-01")
            if r["rule_id"] == "tibet-beijing-time-after-1959"
        )
        self.assertEqual(late_1960["start_date_resolution"], "not_before_day")
        early_1959 = next(
            r for r in rules_for_date("tibet", "1959-01-01")
            if r["rule_id"] == "tibet-beijing-time-1959-candidate"
        )
        self.assertEqual(early_1959["start_date_resolution"], "year_only")
        self.assertIn("TubtenKhetsun_2008_AkesterIntro", self.rules["tibet-utc6-until-1959"]["source_ids"])

    def test_macau_1942_gazette_start_is_confirmed_but_end_month_is_ambiguous(self) -> None:
        overlay = self.overlays["macau-summer-time-1942-1943"]
        self.assertNotIn("1942", overlay["dates_by_year"])
        dates = overlay["candidate_dates_by_year"]["1942"]
        self.assertEqual(dates["start"], "1942-04-30T23:00")
        self.assertEqual(dates["end_status"], "month_not_stated_in_primary_text")
        end_dates = {row["date"] for row in dates["end_candidates"]}
        self.assertEqual(end_dates, {"1942-10-17T23:00", "1942-11-17T23:00"})
        start_source = self.registry["sources"]["Macau_DIL764_1942_Gazette"]
        self.assertIn("23:00 on 1942-04-30", start_source["supports"][0])
        end_source = self.registry["sources"]["Macau_DIL781_1942_Gazette"]
        self.assertIn("does not name the month", end_source["limitations"][0])
        result = dst_overlays_for_date("macau", "1942-05-01")
        self.assertEqual(result[0]["date_status"], "possible_overlay_but_exact_dates_not_in_registry")

    def test_macau_1943_original_portarias_and_date_lookup(self):
        overlay = self.overlays["macau-summer-time-1942-1943"]
        dates = overlay["candidate_dates_by_year"]["1943"]
        self.assertEqual(dates["status"], "both_primary_gazette_confirmed")
        self.assertEqual((dates["start"], dates["end"]),
                         ("1943-04-30T23:00", "1943-09-30T23:00"))
        for day, expected in (("1943-04-30", "transition_date_requires_time_of_day"),
                              ("1943-06-01", "within_published_dst_interval"),
                              ("1943-09-30", "transition_date_requires_time_of_day")):
            row = dst_overlays_for_date("macau", day)[0]
            self.assertEqual(row["date_status"], expected)
        self.assertFalse(dst_overlays_for_date("macau", "1943-04-29"))
        self.assertFalse(dst_overlays_for_date("macau", "1943-10-01"))
        for key in ("start_source_id", "end_source_id"):
            self.assertIn(dates[key], overlay["source_ids"])
            self.assertEqual(self.registry["sources"][dates[key]]["source_type"],
                             "primary official gazette scan")

    def test_macau_1943_relative_gap_fold_and_optional_absolute_basis(self):
        from tools.timing_tests.china_historical_civil_time import macau_wartime_transition_hypothesis as diagnose
        opts = dict(assume_prechange_label=True, assume_compiled_offsets=True)
        for local, labels, offsets in (
            ("1943-04-30T22:59:59", ("prechange",), (32400,)),
            ("1943-04-30T23:00", (), ()),
            ("1943-04-30T23:59:59", (), ()),
            ("1943-05-01T00:00", ("postchange",), (36000,)),
            ("1943-09-30T21:59:59", ("prechange",), (36000,)),
            ("1943-09-30T22:00", ("prechange", "postchange"), (36000, 32400)),
            ("1943-09-30T22:59:59", ("prechange", "postchange"), (36000, 32400)),
            ("1943-09-30T23:00", ("postchange",), (32400,)),
        ):
            r = diagnose(local, **opts)
            self.assertEqual(r["relative_clock_labels"], labels)
            self.assertEqual(r["conditional_gap"], not labels)
            self.assertEqual(r["conditional_fold"], len(labels) == 2)
            self.assertEqual(tuple(c["offset_seconds"] for c in r["conditional_utc_candidates"]), offsets)
            self.assertIsNone(r["actual_record_clock_basis"])
            self.assertFalse(r["default_eligible"])
        r = diagnose("1943-09-30T22:00", **opts)
        self.assertEqual([x["utc"].isoformat() for x in r["conditional_utc_candidates"]],
                         ["1943-09-30T12:00:00+00:00", "1943-09-30T13:00:00+00:00"])
        r = diagnose("1943-09-30T22:00", assume_prechange_label=True, assume_compiled_offsets=False)
        self.assertTrue(r["conditional_fold"])
        self.assertIsNone(r["conditional_utc_candidates"])
        r = diagnose("1943-09-30T22:00", assume_prechange_label=False, assume_compiled_offsets=True)
        self.assertIsNone(r["conditional_fold"])
        self.assertIsNone(r["relative_clock_labels"])
        self.assertIsNone(r["conditional_utc_candidates"])
        for invalid in ("1943-09-30", "1943-09-30T22:00+08:00", "1943-06-01T12:00"):
            with self.assertRaises(ValueError):
                diagnose(invalid, **opts)

    def test_macau_1941_relative_primary_order_and_conditional_gap(self):
        from tools.timing_tests.china_historical_civil_time import macau_wartime_transition_hypothesis as diagnose
        opts = dict(assume_prechange_label=True, assume_compiled_offsets=True)
        rule = self.rules["macau-japanese-time-1941-1945"]
        self.assertIn("Macau_DIL732_1941_Gazette", rule["source_ids"])
        self.assertFalse(rule["default_eligible"])
        self.assertEqual(diagnose("1941-12-21T22:59", **opts)["conditional_utc_candidates"][0]["offset_seconds"], 28800)
        self.assertTrue(diagnose("1941-12-21T23:00", **opts)["conditional_gap"])
        result = diagnose("1941-12-22T00:00", **opts)
        self.assertEqual(result["conditional_utc_candidates"][0]["utc"].isoformat(), "1941-12-21T15:00:00+00:00")
        self.assertEqual(result["conditional_utc_candidates"][0]["offset_seconds"], 32400)
        self.assertIsNone(result["actual_record_clock_basis"])

    def test_macau_1904_numeric_reference_and_1945_conditional_midnight(self):
        from tools.timing_tests.china_historical_civil_time import macau_wartime_transition_hypothesis as diagnose
        relation = next(r for r in self.registry["relative_time_relations"]
                        if r["relation_id"] == "macau-1904-10-30-fortress-mean-to-zone")
        self.assertEqual(relation["relative_offset_seconds"], 25*60+50)
        self.assertEqual(relation["absolute_utc_offsets"], {"clock_a": 28800, "clock_b": 27250})
        self.assertIn("Macau_Portaria204_1904_Gazette", self.rules["macau-gmt8-from-1904"]["source_ids"])
        self.assertIn("Macau_Portaria3843_1945_Gazette", self.rules["macau-gmt8-after-1945"]["source_ids"])
        opts = dict(assume_prechange_label=True, assume_compiled_offsets=True)
        for time, offsets in (("1945-09-30T22:59:59", (32400,)),
                              ("1945-09-30T23:00", (32400, 28800)),
                              ("1945-09-30T23:59:59", (32400, 28800)),
                              ("1945-10-01T00:00", (28800,))):
            r = diagnose(time, **opts)
            self.assertEqual(tuple(x["offset_seconds"] for x in r["conditional_utc_candidates"]), offsets)
            self.assertEqual(r["conditional_fold"], len(offsets) == 2)
        r = diagnose("1945-09-30T23:00", **opts)
        self.assertEqual(tuple(x["utc"].isoformat() for x in r["conditional_utc_candidates"]),
                         ("1945-09-30T14:00:00+00:00", "1945-09-30T15:00:00+00:00"))

    def test_macau_spring_office_hour_orders_are_not_clock_adjustments(self):
        for year, order in ((1944, 3595), (1945, 3777)):
            sid = f"Macau_Portaria{order}_{year}_Gazette"
            source = self.registry["sources"][sid]
            self.assertIn("no explicit clock adjustment", source["supports"][1])
            self.assertTrue(all(sid not in overlay["source_ids"] for overlay in self.overlays.values()))
            self.assertTrue(all(sid not in row["source_ids"] for row in
                                self.registry["conditional_clock_transition_candidates"]))
        self.assertIn("issue_summary_url", self.registry["sources"]["Macau_DIL781_1942_Gazette"])

    def test_xian_1949_exact_issue_manifests_not_clock_evidence(self):
        sid = "ModernHistory_XianQunzhongDaily1949_Nov01_03"
        source = self.registry["sources"][sid]
        self.assertEqual([m["canvases"] for m in source["issue_manifests"]],
                         [[227179456, 227179457], [227179458, 227179459], [227179460, 227179461]])
        self.assertIn("No targeted", source["limitations"][0])
        self.assertTrue(all(sid not in r["source_ids"] for r in self.rules.values()))

    def test_tibet_1960_conditional_continuation_is_not_a_default(self):
        candidate = self.rules["tibet-utc6-1960-later-transition-candidate"]
        self.assertEqual(candidate["offset_seconds"], 21600)
        self.assertFalse(candidate["default_eligible"])
        self.assertIn("conditional", candidate["evidence_grade"])
        self.assertIn(candidate["rule_id"], {r["rule_id"] for r in rules_for_date("tibet", "1960-01-01")})
        self.assertEqual({r["offset_seconds"] for r in rules_for_date("tibet", "1960-01-01")}, {21_600,28_800})
        self.assertIn(candidate["rule_id"], {r["rule_id"] for r in rules_for_date("tibet", "1960-12-31")})
        self.assertNotIn(candidate["rule_id"], {r["rule_id"] for r in rules_for_date("tibet", "1961-01-01")})
        self.assertIn("directly inspected", self.rules["tibet-beijing-time-1959-candidate"]["evidence_grade"].replace("_"," "))

    def test_xian_concurrent_1936_source_not_proposed_offset(self):
        candidates=rules_for_date("xian","1936-03-26")
        actual=[r for r in candidates if r["rule_id"].startswith("xian-1936-")]
        self.assertEqual(len(actual),3)
        self.assertEqual({r["offset_seconds"] for r in actual},{None,28800})
        self.assertTrue(all(not r["default_eligible"] for r in actual))
        self.assertTrue(all("XiJingRiBao_1936_03_26_StandardClockProposal" in r["source_ids"] for r in actual))
        self.assertTrue(all("proposed" in r["notes"] for r in actual))
        self.assertEqual(sum(r["offset_seconds"] is None for r in actual),2)

    def test_xian_and_chengdu_local_notice_provenance_remains_visible(self) -> None:
        xian = self.rules["xian-beijing-time-from-1949-11-03"]
        chengdu = self.rules["chengdu-beijing-time-from-1950-01-06"]
        self.assertIn("Xinhua_2015_fivezone", xian["source_ids"])
        self.assertIn("original signed notice", xian["notes"])
        self.assertIn("IANA_MailingList_2014", chengdu["source_ids"])
        self.assertIn("1950-01-06", chengdu["notes"])
        self.assertIn("IANA_MailingList_2010_ChinaTime", chengdu["conflicting_source_ids"])
        self.assertIn("identified that date as Chengdu’s liberation", chengdu["notes"])

    def test_xian_1949_reel_catalogue_is_acquisition_lead_not_clock_evidence(self) -> None:
        source_id = "NDL_XianQunzhongDaily1949_Reel4"
        source = self.registry["sources"][source_id]
        catalog = source["catalogue_metadata"]
        self.assertEqual(catalog["catalogue_record_id"], "a0000054201")
        self.assertEqual(catalog["item_id"], "i25319882")
        self.assertEqual(catalog["call_number"], "YB-AC28")
        self.assertEqual(catalog["reel_number"], 4)
        self.assertEqual((catalog["coverage_start_date"], catalog["coverage_end_date"]),
                         ("1949-08-09", "1949-12-31"))
        self.assertEqual(catalog["target_issue_dates"], ["1949-11-01", "1949-11-02", "1949-11-03"])
        self.assertIn("unverified", source["limitations"][0])
        for row in [*self.rules.values(), *self.overlays.values()]:
            self.assertNotIn(source_id, row.get("source_ids", []))
        for row in self.registry["relative_time_relations"]:
            self.assertNotEqual(row.get("source_id"), source_id)
        self.assertFalse(self.rules["xian-beijing-time-from-1949-11-03"]["default_eligible"])

    def test_1949_beijing_time_transition_keeps_dispute_visible(self) -> None:
        rows = rules_for_region("beijing", 1949)
        ids = {r["rule_id"] for r in rows}
        self.assertIn("beijing-time-first-broadcast-label-1949", ids)
        self.assertIn("beijing-apparent-solar-time-disputed-1949-1950", ids)
        self.assertEqual(self.rules["beijing-apparent-solar-time-disputed-1949-1950"]["offset_seconds"], 28_560)
        beijing = self.rules["beijing-time-utc8-general"]
        self.assertEqual(beijing["start_year_min"], 1954)
        self.assertIsNone(beijing["start_date"])
        self.assertEqual(beijing["start_date_precision"], "year_only")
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

    def test_1918_restoration_marginal_comparison_is_a_narrow_derived_candidate(self) -> None:
        key = "harbin-cer-restored-0823-derived-candidate-1918-01"
        relation = self.relations["harbin-cer-restoration-vs-japan-1918-minus-37m"]
        self.assertEqual(relation["relative_offset_seconds"], -37 * 60)
        self.assertEqual(relation["derived_absolute_offset_candidate_seconds"],
                         9 * 3600 + relation["relative_offset_seconds"])
        self.assertEqual(relation["derived_prior_clock_offset_candidate_seconds"],
                         relation["derived_absolute_offset_candidate_seconds"] + 3600)
        self.assertIsNone(relation["absolute_utc_offsets"])
        self.assertIn("0328", relation["source_locator"])
        self.assertEqual(relation["source_statement"], "午前十一時二十三分＝日本時刻正午")
        for when in ("1918-01-11", "1918-01-12"):
            row = next(r for r in rules_for_date("harbin", when) if r["rule_id"] == key)
            self.assertEqual(row["offset_seconds"], 8 * 3600 + 23 * 60)
            self.assertFalse(row["default_eligible"])
            self.assertIn("Japan_1886_Standard_Time_Ordinance51", row["source_ids"])
            self.assertIn("Harbin_1918_JACAR", row["source_ids"])
            self.assertIn("not cessation", row["end_date_precision"])
        for when in ("1917-08-01", "1918-01-10", "1918-01-13", "1918-12-31"):
            self.assertNotIn(key, {r["rule_id"] for r in rules_for_date("harbin", when)})
        self.assertNotIn(key, {r["rule_id"] for r in rules_for_date("mainland_general", "1918-01-11")})
        overlay = dst_overlays_for_date("harbin", "1918-01-11")[0]
        self.assertIsNone(overlay["clock_change_local_time"])
        self.assertEqual(overlay["date_status"], "transition_date_requires_time_of_day")
        self.assertEqual(dst_overlays_for_date("harbin", "1918-01-12"), [])
        self.assertIsNone(self.rules["harbin-chinese-eastern-railway-time"]["offset_seconds"])

    def test_1919_harbin_irkutsk_relation_is_not_misclassified_as_dst(self) -> None:
        relation = self.relations["harbin-cer-vs-irkutsk-1919-plus-90m"]
        self.assertEqual(relation["relative_offset_seconds"], 90 * 60)
        self.assertIsNone(relation["absolute_utc_offsets"])
        self.assertEqual(relation["source_id"], "Harbin_1919_JACAR")
        self.assertEqual(dst_overlays_for_date("harbin", "1919-07-01"), [])

    def test_1922_march_guide_candidate_is_edition_bounded_and_1927_relation_is_relative(self) -> None:
        key = "harbin-cer-0823-march-1922-guide-derived-candidate"
        for when in ("1922-03-01", "1922-03-31"):
            row = next(r for r in rules_for_date("harbin", when) if r["rule_id"] == key)
            self.assertEqual(row["offset_seconds"], 8 * 3600 + 23 * 60)
            self.assertFalse(row["default_eligible"])
            self.assertIn("not cessation", row["end_date_precision"])
            self.assertIn("Harbin_1922_National_Rail_Guide", row["source_ids"])
        for when in ("1922-02-28", "1922-04-01", "1924-03-01", "1927-06-01"):
            self.assertNotIn(key, {r["rule_id"] for r in rules_for_date("harbin", when)})
        self.assertNotIn(key, {r["rule_id"] for r in rules_for_date("mainland_general", "1922-03-01")})
        relation = self.relations["harbin-cer-vs-japan-1922-guide-minus-37m"]
        self.assertEqual(relation["derived_absolute_offset_candidate_seconds"],
                         9 * 3600 + relation["relative_offset_seconds"])
        for rel_id in ("harbin-cer-vs-smr-1922-national-guide-plus-23m",
                       "harbin-cer-vs-smr-1927-pamphlet-plus-23m"):
            relation = self.relations[rel_id]
            self.assertEqual(relation["relative_offset_seconds"], 23 * 60)
            self.assertIsNone(relation["absolute_utc_offsets"])
            self.assertNotIn("derived_absolute_offset_candidate_seconds", relation)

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

    def test_late_harbin_guide_editions_are_narrow_nondefault_candidates(self) -> None:
        for year in range(1928, 1933):
            key = f"harbin-cer-0826-{year}-jtb-guide-derived-candidate"
            start = f"{year}-01-01" if year != 1932 else "1932-08-20"
            end = f"{year}-12-31" if year != 1932 else "1932-08-20"
            for when in (start, end):
                row = next(r for r in rules_for_date("harbin", when) if r["rule_id"] == key)
                self.assertEqual(row["offset_seconds"], 8 * 3600 + 26 * 60)
                self.assertFalse(row["default_eligible"])
                self.assertIn("not effective", row["start_date_precision"])
                self.assertIn("not cessation", row["end_date_precision"])
                self.assertIn("Japan_1886_Standard_Time_Ordinance51", row["source_ids"])
                self.assertNotIn(key, {r["rule_id"] for r in rules_for_date("mainland_general", when)})
            relation = self.relations[f"harbin-cer-vs-japan-{year}-jtb-minus-34m"]
            self.assertEqual(relation["relative_offset_seconds"], -34 * 60)
            self.assertEqual(relation["derived_absolute_offset_candidate_seconds"], 9 * 3600 - 34 * 60)
            self.assertIsNone(relation["absolute_utc_offsets"])
            for when in ("1927-06-01", "1932-11-17", "1933-01-01"):
                self.assertNotIn(key, {r["rule_id"] for r in rules_for_date("harbin", when)})
        last = "harbin-cer-0826-1932-jtb-guide-derived-candidate"
        for when in ("1932-08-19", "1932-08-21"):
            self.assertNotIn(last, {r["rule_id"] for r in rules_for_date("harbin", when)})
        self.assertIn("Harbin_1929_SMR_Guide", self.rules["harbin-cer-0826-1929-jtb-guide-derived-candidate"]["source_ids"])
        self.assertIn("Harbin_1930_SMR_Guide", self.rules["harbin-cer-0826-1930-jtb-guide-derived-candidate"]["source_ids"])
        self.assertIn("Harbin_1932_JTB_Guide", self.rules[last]["source_ids"])
        legacy = self.rules["harbin-legacy-database-0830-candidate"]
        self.assertEqual(legacy["offset_seconds"], 8 * 3600 + 30 * 60)
        self.assertFalse(legacy["default_eligible"])
        self.assertIn("legacy_database_low_confidence", legacy["evidence_grade"])

    def test_1919_and_1929_railway_passenger_instructions_remain_relative(self) -> None:
        for year, minutes in [(1919, 20), (1929, 26)]:
            relation = self.relations[f"harbin-cer-vs-smr-{year}-guide-plus-{minutes}m"]
            self.assertEqual(relation["relative_offset_seconds"], minutes * 60)
            self.assertIsNone(relation["absolute_utc_offsets"])
            self.assertNotIn("derived_absolute_offset_candidate_seconds", relation)
        self.assertEqual(dst_overlays_for_date("harbin", "1919-07-01"), [])
        self.assertIsNone(self.rules["harbin-chinese-eastern-railway-time"]["offset_seconds"])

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

    def test_manchukuo_direct_notice_exact_clock_gap(self):
        for value,offset,utc in (
            ("1936-12-31T22:59:59",28800,"1936-12-31T14:59:59+00:00"),
            ("1936-12-31T23:00:00",None,None),
            ("1936-12-31T23:59:59",None,None),
            ("1937-01-01T00:00:00",32400,"1936-12-31T15:00:00+00:00"),
            ("1937-01-01T00:00:01",32400,"1936-12-31T15:00:01+00:00")):
            r=manchukuo_official_transition_diagnostic(value)
            self.assertEqual(r["candidate_offset_seconds"],offset)
            self.assertEqual(r["official_standard_gap"],offset is None)
            self.assertEqual(None if r["candidate_utc"] is None else r["candidate_utc"].isoformat(),utc)
            self.assertFalse(r["default_eligible"])
            self.assertIsNone(r["actual_record_clock_basis"])
        for value in ("1937-01-02T00:00:00","1936-12-31T23:30:00+08:00","1937-01-01","1936-12-31T23"):
            with self.assertRaises(ValueError):manchukuo_official_transition_diagnostic(value)
        old=self.rules["manchukuo-120e-1932-1936"]
        new=self.rules["manchukuo-135e-1937-1945"]
        self.assertEqual(old["end_local_exclusive"],"1936-12-31T23:00:00")
        self.assertEqual(new["start_local_inclusive"],"1937-01-01T00:00:00")
        self.assertIn("Manchukuo_1936_Aug_Gazette_133",new["source_ids"])
        self.assertIn("Manchukuo_1936_Dec_Gazette_3",old["source_ids"])

    def test_harbin_clock_candidates_never_select_an_automatic_default(self) -> None:
        for when in ("1917-08-01", "1925-06-01", "1926-06-01", "1930-06-01", "1932-06-01", "1937-01-01"):
            for row in rules_for_date("harbin", when):
                self.assertFalse(row["default_eligible"], (when, row["rule_id"]))




class ShanghaiBeiping1949SourceTests(unittest.TestCase):
    def test_city_order_exact_label_but_no_selected_fold(self):
        key="shanghai-1949-06-01-beiping-reference"
        self.assertNotIn(key,{r["rule_id"] for r in rules_for_date("shanghai","1949-05-31")})
        r=next(r for r in rules_for_date("shanghai","1949-06-01") if r["rule_id"]==key)
        self.assertEqual(r["effective_local_label"],"1949-06-01T00:00:00")
        self.assertEqual(r["offset_seconds"],28800)
        self.assertFalse(r["default_eligible"])
        self.assertIn("conditional",r["evidence_grade"])
        self.assertNotIn("start_local_inclusive",r)
        self.assertNotIn(key,{r["rule_id"] for r in rules_for_date("mainland_general","1949-06-01")})

    def test_direct_xinmin_rollback_and_two_unselected_midnight_labels(self):
        from tools.timing_tests.china_historical_civil_time import shanghai_1949_midnight_rollback_hypotheses as diagnose
        row = next(r for r in load_registry()["relative_time_relations"]
                   if r["relation_id"] == "shanghai-1949-06-01-reported-rollback")
        self.assertEqual(row["source_id"], "Shanghai_1949_06_01_Xinmin_Bao_p2")
        self.assertEqual(row["relative_offset_seconds"], -3600)
        self.assertIsNone(row["absolute_utc_offsets"])
        for t, folds in (("1949-05-31T22:59:59", (False, False)),
                         ("1949-05-31T23:00", (True, False)),
                         ("1949-06-01T00:00", (False, True)),
                         ("1949-06-01T00:59:59", (False, True)),
                         ("1949-06-01T01:00", (False, False))):
            result = diagnose(t, assume_nominal_beiping_continuity=True)
            self.assertEqual(tuple(a["conditional_fold"] for a in result["candidates"].values()), folds)
            self.assertIsNone(result["selected_arm"])
            self.assertFalse(result["default_eligible"])
            self.assertIsNone(result["actual_record_clock_basis"])
        r = diagnose("1949-05-31T23:00", assume_nominal_beiping_continuity=True)
        old = r["candidates"]["shanghai-1949-06-01-old_midnight-hypothesis"]
        self.assertEqual(tuple(x["utc"].isoformat() for x in old["conditional_utc_candidates"]),
                         ("1949-05-31T14:00:00+00:00", "1949-05-31T15:00:00+00:00"))
        r = diagnose("1949-06-01T00:00", assume_nominal_beiping_continuity=False)
        self.assertTrue(r["candidates"]["shanghai-1949-06-01-new_midnight-hypothesis"]["conditional_fold"])
        self.assertTrue(all(a["conditional_utc_candidates"] is None for a in r["candidates"].values()))
        with self.assertRaises(ValueError):
            diagnose("1949-06-01", assume_nominal_beiping_continuity=True)

    def test_roc_nominal_policy_not_city_specific_actual_observance(self):
        for when,status in (("1949-05-01","transition_date_requires_time_of_day"),
                            ("1949-06-01","within_published_dst_interval"),
                            ("1949-10-01","transition_date_requires_time_of_day")):
            r=dst_overlays_for_date("roc_1949_national_policy",when)[0]
            self.assertEqual(r["date_status"],status)
            self.assertEqual(r["offset_delta_seconds"],3600)
            self.assertFalse(r["default_eligible"])
            self.assertIsNone(r["clock_change_local_time"])
        self.assertEqual(dst_overlays_for_date("roc_1949_national_policy","1949-10-02"),[])
        for region in ("shanghai","mainland_general","beijing","taiwan"):
            self.assertNotIn("roc-nominal-1949-summer-policy",
                             {r["overlay_id"] for r in dst_overlays_for_date(region,"1949-06-01")})

    def test_broadcast_anchor_bounded_not_national(self):
        key="beiping-1949-07-08-xinhua-broadcast-anchor"
        for date in ("1949-07-08","1949-07-10"):
            r=next(r for r in rules_for_date("beijing",date) if r["rule_id"]==key)
            self.assertFalse(r["default_eligible"])
            self.assertEqual(r["clock_context"],["radio","broadcast-schedule"])
        for date in ("1949-07-07","1949-07-11"):
            self.assertNotIn(key,{r["rule_id"] for r in rules_for_date("beijing",date)})
        registry=load_registry()
        rel=next(r for r in registry["relative_time_relations"] if r["relation_id"]=="beiping-xinhua-schedule-vs-gmt-1949-07")
        self.assertIn("approximate",rel["relative_offset_precision"])
        self.assertIsNone(rel["absolute_utc_offsets"])
        roll=next(r for r in registry["relative_time_relations"] if r["relation_id"]=="shanghai-1949-06-01-reported-rollback")
        self.assertIn("direct contemporary newspaper",roll["status"])
        self.assertIsNone(roll["absolute_utc_offsets"])
        self.assertNotIn("utc_at_jump_derived",roll)


class KwantungPrimaryClockTests(unittest.TestCase):
    def test_distinct_jurisdiction_and_gap(self):
        from tools.timing_tests.china_historical_civil_time import kwantung_official_transition_diagnostic
        from datetime import datetime, timezone
        before=kwantung_official_transition_diagnostic("1936-12-31T22:59:00")
        missing=kwantung_official_transition_diagnostic("1936-12-31T23:59:59")
        after=kwantung_official_transition_diagnostic("1937-01-01T00:00:00")
        self.assertEqual(before["candidate_offset_seconds"],28800)
        self.assertTrue(missing["official_standard_gap"])
        self.assertIsNone(missing["candidate_utc"])
        self.assertEqual(after["candidate_utc"],datetime(1936,12,31,15,tzinfo=timezone.utc))
        self.assertIn("Kwantung_1936_Notice_84",after["source_ids"])
        self.assertFalse(after["default_eligible"])
        self.assertNotEqual(after["transition_id"],manchukuo_official_transition_diagnostic("1937-01-01T00:00:00")["transition_id"])
        for v in ("1937-01-01","1937-01-02T00:00"):
            with self.assertRaises(ValueError):
                kwantung_official_transition_diagnostic(v)

    def test_1907_exact_day_but_not_switch_hour(self):
        for region in ("kwantung_leased_territory","south_manchuria_railway_attached_territory","dalian"):
            key="kwantung-120e-1907-1936"
            self.assertNotIn(key,{r["rule_id"] for r in rules_for_date(region,"1907-05-15")})
            row=next(r for r in rules_for_date(region,"1907-05-16") if r["rule_id"]==key)
            self.assertEqual(row["start_date_resolution"],"exact_day")
            self.assertEqual(row["offset_seconds"],28800)
            self.assertNotIn("start_local_inclusive",row)
            self.assertFalse(row["default_eligible"])
            self.assertIn("Kwantung_1907_Notice_35",row["source_ids"])
            self.assertIn("Japan_1895_Imperial_Decree_167",row["source_ids"])

    def test_northeast_liberated_scope_and_relative_summer_shift(self):
        key="northeast-liberated-1947-shanghai-standard"
        self.assertNotIn(key,{r["rule_id"] for r in rules_for_date("northeast_liberated_areas","1947-03-31")})
        row=next(r for r in rules_for_date("northeast_liberated_areas","1947-04-01") if r["rule_id"]==key)
        self.assertEqual(row["offset_seconds"],28800)
        self.assertFalse(row["default_eligible"])
        for region in ("mainland_northeast","harbin","dalian","manchukuo"):
            self.assertNotIn(key,{r["rule_id"] for r in rules_for_date(region,"1947-05-11")})
        registry=load_registry()
        summer=next(r for r in registry["relative_time_relations"] if r["relation_id"]=="northeast-liberated-1947-05-11-summer-plus-hour")
        self.assertEqual(summer["date"],"1947-05-11")
        self.assertEqual(summer["relative_offset_seconds"],3600)
        self.assertIsNone(summer["absolute_utc_offsets"])
        self.assertEqual(summer["conditional_absolute_offset_candidate_seconds"],32400)
        self.assertEqual(dst_overlays_for_date("northeast_liberated_areas","1947-05-10"),[])
        self.assertEqual(dst_overlays_for_date("northeast_liberated_areas","1947-05-11")[0]["date_status"],
                         "transition_date_requires_time_of_day")
        self.assertEqual(dst_overlays_for_date("northeast_liberated_areas","1947-06-01")[0]["date_status"],
                         "within_published_dst_interval")
        self.assertEqual(dst_overlays_for_date("northeast_liberated_areas","1947-11-07")[0]["date_status"],
                         "transition_date_requires_time_of_day")
        self.assertEqual(dst_overlays_for_date("northeast_liberated_areas","1947-11-08"),[])
        self.assertEqual(dst_overlays_for_date("harbin","1947-06-01"),[])
        for when,status in (("1948-06-15","transition_date_requires_time_of_day"),
                            ("1948-07-01","within_published_dst_interval"),
                            ("1948-10-01","transition_date_requires_time_of_day")):
            row=dst_overlays_for_date("northeast_liberated_areas",when)[0]
            self.assertEqual(row["date_status"],status)
            self.assertIsNone(row["clock_change_local_time"])
            self.assertFalse(row["default_eligible"])
        for when in ("1948-06-14","1948-10-02"):
            self.assertEqual(dst_overlays_for_date("northeast_liberated_areas",when),[])

    def test_northeast_winter_fold_has_two_conditional_candidates(self):
        from tools.timing_tests.china_historical_civil_time import northeast_liberated_1947_winter_noon_hypothesis
        for tm, offsets in (("10:59:59",(32400,)),("11:00:00",(32400,28800)),
                            ("11:59:59",(32400,28800)),("12:00:00",(28800,))):
            r=northeast_liberated_1947_winter_noon_hypothesis("1947-11-07T"+tm)
            self.assertEqual(tuple(x["offset_seconds"] for x in r["conditional_utc_candidates"]),offsets)
            self.assertEqual(r["conditional_fold_if_change_at_noon"],len(offsets)==2)
            self.assertIsNone(r["actual_record_clock_basis"])
            self.assertFalse(r["default_eligible"])
            self.assertIn("conditional",r["absolute_offset_status"])
        r=northeast_liberated_1947_winter_noon_hypothesis("1947-11-07T11:00:00")
        self.assertEqual(tuple(x["utc"].isoformat() for x in r["conditional_utc_candidates"]),
                         ("1947-11-07T02:00:00+00:00","1947-11-07T03:00:00+00:00"))
        for bad in ("1947-11-07","1947-11-06T11:00","1947-11-07T11:00+09:00"):
            with self.assertRaises(ValueError):
                northeast_liberated_1947_winter_noon_hypothesis(bad)

    def test_smr_company_hour_is_distinct_from_territory_and_anshan(self):
        registry=load_registry()
        smr=next(r for r in registry["relative_time_relations"] if r["relation_id"]=="smr-company-1907-05-16-minus-hour")
        self.assertEqual(smr["relative_offset_seconds"],-3600)
        self.assertIsNone(smr["absolute_utc_offsets"])
        self.assertNotIn("utc_at_jump_derived",smr)
        key="anshan-1945-09-30-observed-chinese-clock-change"
        row=next(r for r in rules_for_date("anshan","1945-09-30") if r["rule_id"]==key)
        self.assertIsNone(row["offset_seconds"])
        self.assertFalse(row["default_eligible"])
        self.assertNotIn(key,{r["rule_id"] for r in rules_for_date("dalian","1945-09-30")})
        self.assertNotIn(key,{r["rule_id"] for r in rules_for_date("anshan","1945-10-01")})

    def test_yanan_catalogues_are_not_clock_evidence(self):
        registry=load_registry()
        leads={"Yanan_Liberation_Daily_NDL_Holdings","Yanan_Liberation_Daily_East_View"}
        self.assertTrue(leads <= registry["sources"].keys())
        for row in registry["rules"]+registry["dst_overlays"]:
            self.assertTrue(leads.isdisjoint(row["source_ids"]))

    def test_rules_not_extrapolated_to_harbin(self):
        for region in ("kwantung_leased_territory","south_manchuria_railway_attached_territory","dalian"):
            pre=rules_for_date(region,"1936-12-31")
            post=rules_for_date(region,"1937-01-01")
            self.assertIn("kwantung-120e-1907-1936",{r["rule_id"] for r in pre})
            self.assertIn("kwantung-135e-1937-1945",{r["rule_id"] for r in post})
            self.assertTrue(all(not r["default_eligible"] for r in pre+post if r["rule_id"].startswith("kwantung-")))
        self.assertFalse(any(r["rule_id"].startswith("kwantung-") for r in rules_for_date("harbin","1937-01-01")))
        r=next(r for r in rules_for_date("manchukuo","1932-04-01") if r["rule_id"]=="manchukuo-120e-1932-1936")
        self.assertIn("Manchukuo_1932_Apr_Gazette_4",r["source_ids"])
        self.assertIn("Manchukuo_1932_May_Gazette_473",r["source_ids"])




if __name__ == "__main__":
    unittest.main()
