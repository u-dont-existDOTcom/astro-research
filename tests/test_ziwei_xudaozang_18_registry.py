from __future__ import annotations
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "tools" / "timing_tests" / "ziwei_xudaozang_18_flying_stars.json"

class Xudaozang18RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_auxiliary_stars_and_age_palm_source_constraints(self):
        placement = self.data["placement_rules"]
        month = placement["auxiliary_month_day_stars"]
        self.assertEqual(month["birth_lunar_month_anchor"], {"三台": "戌", "八座": "辰"})
        self.assertIsNone(month["day_count_direction"])
        self.assertEqual(month["pdf_pages_1_based"], [38, 39])
        self.assertEqual(placement["auxiliary_hour_stars"]["directions"],
                         {"龙池": "forward", "凤阁": "reverse"})
        palm = self.data["timing_systems"]["birth_year_age_palm_method"]
        self.assertEqual(palm["age_anchors"], {"甲戌":10,"甲子":20,"甲寅":30,"甲辰":40,"甲午":50,"甲申":60})
        self.assertIsNone(palm["absolute_age"])
        self.assertIsNone(palm["current_year_anchor"])

    def test_primary_contact_anchors_and_temporal_layer_distinctions(self):
        new = self.data["contact_geometry_evidence"]["internal_sanfang_sanhe_candidates"]
        self.assertEqual([x["raw_line"] for x in new["anchors"]], [2933, 2997, 3013])
        self.assertIn("generic 拱 or 照 equivalence", new["unresolved"])
        rows = {r["id"]:r for r in self.data["layer_binding_source_evidence"]["rows"]}
        self.assertEqual(rows["birth-actor-first-limit"]["temporal_context"], "initial limit")
        self.assertEqual(rows["cry-body-life"]["target"], "Body/Life")
        self.assertEqual(rows["separate-limit-contact"]["target"], "limit")
        self.assertIn("placement layer", rows["cry-body-life"]["unresolved"])
        self.assertIn("natal-auxiliary-star-contact", rows)
        self.assertIn("annual adverse encounter", rows["cry-limit-annual-adverse"]["temporal_context"])
        self.assertEqual(rows["cry-decade-window"]["temporal_context"], "ten-year window")
        square = self.data["contact_geometry_evidence"]["internal_sizheng_house_group"]
        self.assertEqual(square["verse_pdf_page_1_based"], 27)
        self.assertEqual([h["number"] for h in square["source_houses"]], [1,4,7,10])

    def test_internal_zodiac_table_is_distinct_from_transcription_and_external_comparator(self):
        geometry = self.data["contact_geometry_evidence"]
        table = geometry["internal_zodiac_table_witness"]
        self.assertEqual(table["pdf_pages_1_based"], [26,27])
        self.assertIsNone(table["raw_wikitext_line_1_based"])
        self.assertEqual(table["heading"], "樂廟旺之圖式")
        self.assertEqual("".join(row["branch"] for row in table["rows"]),
                         "子丑寅卯辰巳午未申酉戌亥")
        self.assertEqual(len({row["printed_zodiac"] for row in table["rows"]}),12)
        self.assertEqual(table["rows"][1]["printed_zodiac"], "磨蝎")
        self.assertEqual(table["rows"][3]["printed_zodiac"], "天堨")
        self.assertEqual(table["rows"][4]["printed_zodiac"], "天枰")
        self.assertEqual(table["competing_heading"]["short_anchor"], "祿到金牛")
        self.assertIsNone(table["functional_house_allocation_direction"])
        self.assertIsNone(table["prediction_default"])
        self.assertEqual(table["generic_contact_equivalence"], "NOT_ESTABLISHED")
        self.assertIn("古今律厯考", geometry["historical_comparators"][0]["work"])

    def test_natal_prose_dignity_source_anchors(self):
        rows = self.data["natal_prose_dignity_checks"]["rows"]
        self.assertEqual(len(rows), 17)
        known = {r["star"]: r for r in rows}
        self.assertEqual(known["天福"]["explicit_branch_statuses"]["樂"], ["巳"])
        self.assertEqual(known["天刑"]["explicit_branch_statuses"]["廟"], ["寅", "戌"])
        self.assertNotIn("樂", known["天杖"]["explicit_branch_statuses"])
        self.assertNotIn("旺", known["天异"]["explicit_branch_statuses"])
        self.assertEqual(known["天福"]["pdf_page_1_based"], 12)
        self.assertTrue(all(r["source_id"] in {"nlc_xudaozang_vol168", "nlc_xudaozang_vol169"} for r in rows))

    def test_combined_prose_and_preferred_place_witness_stay_distinct(self):
        rows = {r["star"]: r for r in self.data["natal_prose_dignity_checks"]["rows"]}
        self.assertEqual(rows["文昌"]["explicit_branch_statuses"], {})
        self.assertEqual(rows["文昌"]["combined_status_groups"][0]["branches"], ["午","戌"])
        self.assertEqual(rows["文昌"]["combined_status_groups"][0]["status_labels"], ["旺","樂"])
        preferred = {r["row_id"]: r for r in self.data["preferred_place_summary_witness"]["rows"]}
        self.assertEqual(len(preferred),16)
        self.assertEqual(preferred["wen-chang"]["selected_normalized_branch_groups"], [list("寅午戌")])
        self.assertEqual(preferred["tian-xu"]["unresolved_printed_glyphs"], ["五"])
        self.assertEqual(preferred["tian-xing"]["selected_normalized_branch_groups"], [list("寅酉戌")])
        self.assertEqual(rows["天刑"]["explicit_branch_statuses"]["樂"], ["午"])
        self.assertEqual(preferred["tian-ku"]["source_group"], "天哭")
        self.assertNotIn("天哭", rows)
        self.assertEqual(self.data["natal_prose_dignity_checks"]["verse_label_anomaly"]["scan_label_sequence"], ["子","五","一","卯"])

    def test_all_birth_hour_opening_anchors_and_pin_exact_occurrences(self):
        rows = self.data["birth_hour_segment_outcomes"]
        checked = self.data["source_collation"]["opening_anchor_coverage"]
        self.assertEqual((checked["source_occurrences"],checked["distinct_slots"]),(37,36))
        self.assertEqual(len(self.data["source_collation"]["confirmed_transcription_variants"]),7)
        for row in rows:
            c = row["source_verification"]["opening_anchor_check"]
            self.assertEqual(c["scan_reading_normalized"], row["source_anchor"])
            self.assertIn(c["pdf_page_1_based"],row["source_locator"]["primary_scan_pdf_pages_1_based"])
            self.assertGreaterEqual(row["source_locator"]["raw_wikitext_line_1_based"],93)
            self.assertLessEqual(row["source_locator"]["raw_wikitext_line_1_based"],185)
        dup = [r["source_locator"]["raw_wikitext_line_1_based"] for r in rows if r["slot_id"]=="亥-upper"]
        self.assertEqual(dup,[179,183])
        self.assertEqual(self.data["source_collation"]["heading_variant_locator"]["raw_line"],121)
        self.assertEqual(self.data["source_collation"]["heading_variant_locator"]["scan"],"天印宮")

    def test_corrected_natal_inventory_preserves_unassigned_mixed_block(self):
        rows=self.data["per_star_outcome_coverage"]
        self.assertEqual(len(rows),17)
        found={r["star"]: r["raw_wikitext_line_range_1_based"] for r in rows}
        self.assertEqual(found["贯索"],[2385,2415])
        self.assertEqual(found["毛头"],[2773,2799])
        self.assertEqual(found["天刑"],[2835,2871])
        self.assertNotIn("天哭",found)
        self.assertNotIn("天空",found)
        self.assertEqual(self.data["natal_section_inventory"]["mixed_verse_block"]["raw_wikitext_line_range_1_based"],[2879,2927])

    def test_three_primary_scan_volumes_are_present(self):
        volumes = self.data["source_witnesses"]
        self.assertEqual([x["volume"] for x in volumes], [
            "卷之一 紫微斗数", "卷之二 紫微斗数", "卷之三 紫微斗数"
        ])
        self.assertEqual([x["page_count"] for x in volumes], [112, 67, 74])
        self.assertTrue(all(x["edition"].startswith("明万历三十五年") for x in volumes))

    def test_authorship_is_not_asserted(self):
        self.assertIn("NOT_VERIFIED", self.data["authorship"]["historical_status"])
        self.assertIn("unknown", self.data["authorship"]["historical_status"])

    def test_star_taxonomies_remain_separate(self):
        axes = {x["axis"]: x for x in self.data["taxonomy_variants"]}
        self.assertIn("18-star placement sequence", axes)
        self.assertIn("Nine Yang/Nine Yin taxonomy", axes)
        self.assertIn("Nine auspicious/Nine adverse taxonomy", axes)
        self.assertIn("eight names", axes["Nine auspicious/Nine adverse taxonomy"]["witness_b"])

    def test_timing_axes_are_separate_and_not_overnormalized(self):
        timing = self.data["timing_systems"]
        self.assertEqual(timing["major_limit"]["resolution"], "10 years per palace")
        self.assertIn("fixed 申 branch", timing["major_limit"]["arms"][1]["start"])
        self.assertIn("unresolved", timing["small_fortune_xiaoyun"]["arms"][1]["status"].lower())
        self.assertIn("anchor", timing["annual_star_sequence"]["anchor_status"])
        self.assertEqual(timing["birth_hour_segments"]["clause_count"], 36)

    def test_annual_limit_outcome_coverage_is_18_located_sections(self):
        rows = self.data["annual_limit_star_outcomes"]
        self.assertEqual([x["star"] for x in rows], [
            "紫微","天虚","天贵","天印","天寿","红鸾","天库","贯索","文昌","天福","天禄",
            "天杖","天异","毛头","天刑","天刃","天姚","天哭",
        ])
        self.assertTrue(all(x["source_locator"].startswith("Wikisource lines") for x in rows))
        self.assertTrue(all(x["outcome_domains"] and x["source_trigger_anchor"] and x["condition_note"] for x in rows))
        self.assertTrue(all(x["primary_scan_id"] == "nlc_xudaozang_vol169" and "not normalized or scored" in x["status"] for x in rows))
        self.assertEqual({p for x in rows for p in x["primary_scan_pdf_pages_1_based"]}, set(range(52, 68)))
        self.assertEqual(self.data["annual_limit_section_collation"]["section_count"], 18)
        self.assertIn("天空", self.data["annual_limit_section_collation"]["explicitly_absent_section"])
        w = next(x for x in rows if x["star"] == "文昌")
        self.assertIn("天福", w["source_trigger_anchor"])
        self.assertIn("do not merge", w["condition_note"])
        self.assertEqual(rows[0]["raw_wikitext_line_range_1_based"], [2931,2933])
        self.assertEqual(rows[-1]["raw_wikitext_line_range_1_based"], [3101,3107])

    def test_construction_scan_life_example_and_variant_boundaries(self):
        col = self.data["construction_source_collation"]
        self.assertEqual(col["reviewed_primary_scan_pdf_pages_1_based"], list(range(25,35)))
        life = self.data["life_and_body_palace_rules"]["life_palace"]
        self.assertEqual(life["algorithm_status"],"SOURCE_VERSE_AND_EXPLICIT_COUNT_EXECUTABLE")
        self.assertEqual(life["source_example"], {"anchor_palace":"子","assigned_hour_label":"申","target_hour_label":"卯","result_life_palace":"未"})
        self.assertIn("印時",life["unresolved_glyph"])
        self.assertEqual(life["primary_scan_pdf_pages_1_based"], [29,31])
        year = self.data["placement_rules"]["year_based_sequence"]
        self.assertEqual(year["scan_list_p27"], year["verse_sequence"])
        self.assertEqual(year["scan_list_p27"][5], "天空")
        self.assertEqual(year["prose_sequence"][2], "实")
        timing = self.data["timing_systems"]
        self.assertIn("王 is visibly printed", timing["year_stem_polarity"]["issues"][0])
        self.assertEqual(timing["annual_star_sequence"]["primary_scan_pdf_pages_1_based"],[28,33])

    def test_birth_hour_outcomes_cover_36_slots_and_preserve_duplicate_source_occurrence(self):
        timing = self.data["timing_systems"]["birth_hour_segments"]
        rows = self.data["birth_hour_segment_outcomes"]
        self.assertEqual(timing["distinct_segment_slot_count"], 36)
        self.assertEqual(timing["transcribed_source_occurrence_count"], 37)
        self.assertEqual(timing["duplicate_slot_occurrence_count"], 1)
        self.assertEqual(len(rows), 37)
        self.assertEqual(len({row["slot_id"] for row in rows}), 36)

        expected_slots = {
            f"{branch}-{position}"
            for branch in "子丑寅卯辰巳午未申酉戌亥"
            for position in ("upper", "middle", "lower")
        }
        self.assertEqual({row["slot_id"] for row in rows}, expected_slots)

        hai_upper = [row for row in rows if row["slot_id"] == "亥-upper"]
        self.assertEqual(len(hai_upper), 2)
        self.assertEqual(
            {row["raw_heading_context"] for row in hai_upper},
            {"天貫分宮", "又天貫分宮"},
        )
        self.assertEqual(
            {row["raw_time_label"] for row in hai_upper},
            {"亥時上四刻"},
        )

    def test_birth_hour_segment_labels_are_preserved_without_modern_minute_conversion(self):
        rows = self.data["birth_hour_segment_outcomes"]
        labels = {row["raw_time_label"] for row in rows}
        for label in (
            "卯時末四刻", "巳時初四刻", "辰時末", "午時末刻",
            "申時中", "未時下刻", "亥時中刻",
        ):
            self.assertIn(label, labels)
        for row in rows:
            self.assertIn(row["segment_position"], ("upper", "middle", "lower"))
            self.assertIn("no conversion to modern minutes", row["clock_interpretation"])
            self.assertEqual(row["outcome_status"], "historical_source_claim_only; not scored or empirically validated")

    def test_birth_hour_scan_locators_and_transcription_limits_are_explicit(self):
        rows = self.data["birth_hour_segment_outcomes"]
        pages = set()
        for row in rows:
            locator = row["source_locator"]
            self.assertEqual(locator["primary_scan_id"], "nlc_xudaozang_vol167")
            self.assertEqual(locator["transcription_source_id"], "wikisource_ziwei_doushu_3_volumes")
            self.assertTrue(locator["primary_scan_pdf_pages_1_based"])
            pages.update(locator["primary_scan_pdf_pages_1_based"])
            self.assertEqual(row["source_verification"]["scan_presence"], "visually_verified_on_primary_scan")
            self.assertEqual(row["source_verification"]["glyph_level_collation"], "partial_not_complete")
            self.assertLessEqual(len(row["source_anchor"] or ""), 4)
            self.assertNotIn("raw_transcription", row)
            self.assertTrue(row["editorial_paraphrase"])
            self.assertIn("not translated into a verified mortality event", row["parental_marker_semantics"])
        self.assertTrue(set(range(11, 25)).issubset(pages))

    def test_primary_scan_collation_records_confirmed_transcription_variants(self):
        collation = self.data["source_collation"]
        self.assertEqual(collation["primary_scan_sha256"], "ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760")
        self.assertEqual(collation["reviewed_primary_scan_pdf_pages_1_based"], list(range(11, 25)))
        variants = {x["record_id"]: x for x in collation["confirmed_transcription_variants"]}
        rows = {x["record_id"]: x for x in self.data["birth_hour_segment_outcomes"]}
        yin_middle = rows["xudaozang-birth-hour-寅-middle-occurrence-1"]
        self.assertEqual(variants[yin_middle["record_id"]]["primary_scan_reading"], "輕快")
        self.assertEqual(variants[yin_middle["record_id"]]["transcription_reading"], "輕怏")
        self.assertEqual(yin_middle["source_collation"]["status"], "confirmed_scan_transcription_variant")
        wu_lower = rows["xudaozang-birth-hour-午-lower-occurrence-1"]
        self.assertEqual(wu_lower["source_anchor"], "先剋母")
        self.assertEqual(wu_lower["source_collation"]["primary_scan_reading"], "先剋母")
        self.assertEqual(wu_lower["source_collation"]["transcription_reading"], "先剋毋")
        self.assertIn("primary-scan character 母", wu_lower["editorial_paraphrase"])

    def test_xu_middle_scan_reading_corrects_wikisource_怏_variant(self):
        row = next(x for x in self.data["birth_hour_segment_outcomes"] if x["record_id"] == "xudaozang-birth-hour-戌-middle-occurrence-1")
        self.assertEqual(row["raw_time_label"], "戌時中刻")
        self.assertEqual(row["source_collation"]["primary_scan_reading"], "快樂")
        self.assertEqual(row["source_collation"]["transcription_reading"], "怏樂")
        self.assertIn(row["record_id"], {x["record_id"] for x in self.data["source_collation"]["confirmed_transcription_variants"]})
        self.assertIn("repeated transcription-level 快/怏 substitution", self.data["source_collation"]["recurrent_glyph_note"])
        glyph_search = self.data["source_collation"]["transcription_glyph_search"]["searches"]
        yang = next(x for x in glyph_search if x["glyph"] == "怏")
        self.assertEqual(yang["total_occurrences"], 2)
        self.assertEqual(yang["line_numbers_1_based"], [109, 173])
        self.assertTrue(yang["all_occurrences_in_birth_hour_passage"])
        wu = next(x for x in glyph_search if x["glyph"] == "毋")
        self.assertEqual(wu["total_occurrences"], 2)
        self.assertEqual(wu["line_numbers_1_based"], [141, 2911])
        self.assertEqual(wu["other_occurrence_scan_locator"]["primary_scan_pdf_pages_1_based"], [51])
        self.assertEqual(wu["other_occurrence_scan_locator"]["scan_reading"], "毋")
        self.assertEqual(wu["other_occurrence_scan_locator"]["classification"], "visual_agreement_not_a_transcription_variant")
        self.assertEqual(self.data["text_transcription"]["total_lines"],3111)
        ji = next(x for x in glyph_search if x["glyph"] == "績")
        self.assertEqual(ji["total_occurrences"], 1)
        self.assertEqual(ji["line_numbers_1_based"], [171])

    def test_xu_upper_scan_and_transcription_are_an_agreement_not_a_variant(self):
        row = next(x for x in self.data["birth_hour_segment_outcomes"] if x["record_id"] == "xudaozang-birth-hour-戌-upper-occurrence-1")
        self.assertEqual(row["source_anchor"], "先刻父")
        self.assertEqual(row["source_collation"]["status"], "anchor_match_with_additional_transcription_variant")
        self.assertEqual(row["source_collation"]["primary_scan_reading"], "先刻父")
        self.assertEqual(row["source_collation"]["transcription_reading"], "先刻父")
        closing = row["source_collation"]["additional_transcription_variant"]
        self.assertEqual(closing["primary_scan_reading"], "續")
        self.assertEqual(closing["transcription_reading"], "績")

    def test_duplicate_hai_upper_occurrences_are_both_visible_in_primary_scan(self):
        rows = [x for x in self.data["birth_hour_segment_outcomes"] if x["slot_id"] == "亥-upper"]
        self.assertEqual(len(rows), 2)
        self.assertEqual({x["source_collation"]["status"] for x in rows}, {"duplicate_source_occurrence_visually_confirmed"})
        self.assertEqual({x["source_collation"]["heading_in_scan"] for x in rows}, {"天貫分宮", "又天貫分宮"})
        self.assertEqual(len({x["editorial_paraphrase"] for x in rows}), 2)
        self.assertIn("not a complete character-by-character collation", self.data["source_collation"]["scope_limit"])

    def test_selected_birth_hour_editorial_coverage_all_occurrences_and_earlier_boundaries(self):
        rows = self.data["birth_hour_segment_outcomes"]
        coverage = self.data["source_collation"]["selected_editorial_review_coverage"]
        self.assertEqual(coverage["reviewed_source_occurrences"], len(rows))
        self.assertEqual(coverage["distinct_slots"], len({r["slot_id"] for r in rows}))
        self.assertEqual(coverage["reviewed_pages"], list(range(11,25)))
        self.assertIn("not a complete character-by-character", coverage["scope"])
        earlier = [r for r in rows if r["branch"] in "子丑寅卯辰巳午"]
        self.assertEqual(len(earlier), 21)
        for row in rows:
            review = row["selected_editorial_review"]
            self.assertEqual(review["source_id"], row["source_locator"]["primary_scan_id"])
            self.assertEqual(review["pdf_pages_1_based"], row["source_locator"]["primary_scan_pdf_pages_1_based"])
            self.assertIn("collation remains incomplete", review["status"])
            self.assertEqual(row["source_verification"]["glyph_level_collation"], "partial_not_complete")
            self.assertIn("not scored or empirically validated", row["outcome_status"])
        for row in earlier:
            review = row["selected_editorial_review"]
            self.assertEqual(review.get("rechecked_on", review["date"]), "2026-12-17")
        by_slot = {r["slot_id"]: r for r in earlier}
        si_upper, si_middle, si_lower = (by_slot[f"巳-{x}"] for x in ("upper","middle","lower"))
        self.assertNotIn("parents", si_upper["event_domains"])
        self.assertNotIn("parents", si_lower["event_domains"])
        self.assertIn("parents", si_middle["event_domains"])
        self.assertIn("three or four brothers/siblings", si_upper["editorial_paraphrase"])
        self.assertIn("early marital harmony", si_lower["editorial_paraphrase"])
        self.assertIn("does not establish early childbearing", si_lower["selected_editorial_review"]["interpretive_limit"])
        self.assertIn("兄弟森杖", si_middle["selected_editorial_review"]["interpretive_limit"])
        self.assertIn("siblings", si_middle["event_domains"])
        self.assertIn("temperament", by_slot["辰-upper"]["event_domains"])
        self.assertIn("family", by_slot["辰-middle"]["event_domains"])
        self.assertIn("career_or_status", by_slot["丑-lower"]["event_domains"])
        self.assertIn("若出祖成家", by_slot["寅-lower"]["selected_editorial_review"]["interpretive_limit"])
        self.assertIn("does not specify remarriage", by_slot["卯-lower"]["selected_editorial_review"]["interpretive_limit"])
        self.assertIn("uncertain and subsequently realized", by_slot["午-middle"]["editorial_paraphrase"])
        self.assertIn("initial difficulty followed by ease", by_slot["午-middle"]["editorial_paraphrase"])
        self.assertIn("not a numerical failure probability", by_slot["午-lower"]["selected_editorial_review"]["interpretive_limit"])

    def test_later_birth_hour_selected_editorial_review_preserves_attested_domains(self):
        rows = [
            row for row in self.data["birth_hour_segment_outcomes"]
            if row["branch"] in "未申酉戌亥"
        ]
        by_line = {}
        for row in rows:
            by_line.setdefault(row["source_locator"]["raw_wikitext_line_1_based"], []).append(row)
            review = row["selected_editorial_review"]
            self.assertEqual(review["source_id"], "nlc_xudaozang_vol167")
            self.assertEqual(review["pdf_pages_1_based"],
                             row["source_locator"]["primary_scan_pdf_pages_1_based"])
            self.assertIn("collation remains incomplete", review["status"])
            self.assertEqual(row["source_verification"]["glyph_level_collation"], "partial_not_complete")
        self.assertEqual(len(rows), 16)
        self.assertEqual({page for row in rows for page in
                          row["selected_editorial_review"]["pdf_pages_1_based"]}, set(range(18, 25)))
        def occurrence(line, position=None):
            return next(r for r in by_line[line] if position is None or r["segment_position"] == position)
        self.assertIn("throughout life (not specifically later life)", occurrence(151)["editorial_paraphrase"])
        self.assertIn("career_or_status", occurrence(155)["event_domains"])
        self.assertIn("marriage", occurrence(157)["event_domains"])
        self.assertIn("does not establish early childbearing", occurrence(159)["editorial_paraphrase"])
        self.assertIn("妻室早諧子桃花夾竹", occurrence(159)["selected_editorial_review"]["interpretive_limit"])
        self.assertTrue({"wealth_or_livelihood", "children"}.issubset(occurrence(165)["event_domains"]))
        self.assertIn("realized then uncertain", occurrence(171)["editorial_paraphrase"])
        self.assertIn("windfall wealth", occurrence(171)["editorial_paraphrase"])
        self.assertIn("marriage", occurrence(171)["event_domains"])
        self.assertIn("children", occurrence(173)["event_domains"])
        self.assertIn("line 173", occurrence(173)["source_collation"]["note"])
        self.assertIn("出家 remains unresolved", occurrence(175)["editorial_paraphrase"])
        self.assertIn("career_or_status", occurrence(175)["event_domains"])
        self.assertNotIn("children", occurrence(179)["event_domains"])
        self.assertIn("children", occurrence(183)["event_domains"])
        hai_middle = occurrence(185, "middle")
        self.assertTrue({"parents", "wealth_or_livelihood", "temperament"}.issubset(hai_middle["event_domains"]))
        self.assertIn("not a death-age claim", hai_middle["editorial_paraphrase"])
        self.assertIn("first marriage", occurrence(185, "lower")["editorial_paraphrase"])
        self.assertEqual(len(self.data["source_collation"]["confirmed_transcription_variants"]), 7)

    def test_selected_direct_natal_verse_witnesses_not_opening_dignity(self):
        rows={r["id"]:r for r in self.data["selected_natal_verse_checks"]["rows"]}
        self.assertEqual(len(rows),7)
        self.assertEqual(rows["ziwei-wu-wave-glyph"]["raw_variant"],"風彼險相遇")
        self.assertEqual(rows["tianxu-chen-exempt-glyph"]["short_scan_anchor"],"未免役征途")
        self.assertEqual(rows["hongluan-wu-sex-midlife"]["gender_qualifier"],"male")
        self.assertIsNone(rows["hongluan-wu-sex-midlife"]["numeric_age"])
        self.assertIsNone(rows["hongluan-shen-negation"]["positive_placement"])
        self.assertTrue(all(r["event_outcome"] is None and r["score"] is None for r in rows.values()))
        self.assertNotIn("天空",{r["star"] for r in self.data["natal_prose_dignity_checks"]["rows"]})
        self.assertEqual(len(self.data["selected_birth_hour_condition_checks"]["rows"]),3)

    def test_selected_natal_limit_context_checks(self):
        rows={r["id"]:r for r in self.data["selected_natal_limit_context_checks"]["rows"]}
        self.assertEqual(len(rows),5)
        self.assertEqual(rows["tianku-natal-xing"]["pdf_page_1_based"],61)
        self.assertEqual(rows["tianku-limit-xing-absence"]["raw_variant"],"舊發")
        self.assertEqual(rows["tianlu-natal-mixed"]["raw_variant"],"加刑喊福")
        self.assertEqual(rows["tianyin-weak-limit"]["pdf_pages_1_based"],[54,55])
        self.assertTrue(all(r["event_outcome"] is None and r["score"] is None for r in rows.values()))

    def test_death_rules_are_historical_only(self):
        rule = next(x for x in self.data["outcome_rule_families"] if x["rule_id"] == "xudaozang-limit-death-and-mourning-rule")
        self.assertIn("no personal application", rule["status"])

    def test_no_personal_evidence(self):
        serialized = json.dumps(self.data, ensure_ascii=False).lower()
        for needle in ("owner_person_name_marker", "third_party_person_name_marker", "individual event chronology", "private interview response"):
            self.assertNotIn(needle, serialized)

if __name__ == "__main__":
    unittest.main()
