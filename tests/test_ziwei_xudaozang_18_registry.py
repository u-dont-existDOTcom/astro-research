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

    def test_annual_limit_outcome_coverage_is_12_rules(self):
        rows = self.data["annual_limit_star_outcomes"]
        self.assertEqual(len(rows), 12)
        self.assertTrue(all(x["source_locator"].startswith("Wikisource lines") for x in rows))
        self.assertTrue(all("outcome_domains" in x for x in rows))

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
        self.assertIn("has not been collated", wu["other_occurrence_status"])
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

    def test_death_rules_are_historical_only(self):
        rule = next(x for x in self.data["outcome_rule_families"] if x["rule_id"] == "xudaozang-limit-death-and-mourning-rule")
        self.assertIn("no personal application", rule["status"])

    def test_no_personal_evidence(self):
        serialized = json.dumps(self.data, ensure_ascii=False).lower()
        for needle in ("owner_person_name_marker", "third_party_person_name_marker", "individual event chronology", "private interview response"):
            self.assertNotIn(needle, serialized)

if __name__ == "__main__":
    unittest.main()
