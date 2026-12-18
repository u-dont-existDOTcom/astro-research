"""Invented-data-free tests for the source-bounded BPHS Ch.70 rule registry."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_ch70_rules import CHAPTER70_RULES, get_rule, validate_registry  # noqa: E402
from bphs_ashtakavarga import EVENT_HOUSE_FROM_PLANET  # noqa: E402


class Chapter70RegistryIntegrityTests(unittest.TestCase):
    def test_registry_validates_and_ids_are_unique(self):
        validate_registry()
        ids = [rule.rule_id for rule in CHAPTER70_RULES]
        self.assertEqual(len(ids), len(set(ids)))

    def test_event_house_mapping_matches_existing_generic_calculator(self):
        expected = {
            "Sun": 9,
            "Moon": 4,
            "Mars": 3,
            "Mercury": 4,
            "Jupiter": 5,
            "Venus": 7,
            "Saturn": 8,
        }
        self.assertEqual(EVENT_HOUSE_FROM_PLANET, expected)
        for planet, house in expected.items():
            matching = [
                rule for rule in CHAPTER70_RULES
                if rule.source_bav_planet == planet
                and rule.source_house_from_planet == house
            ]
            self.assertTrue(matching, planet)

    def test_general_rule_is_saturn_nakshatra_remainder_not_an_exact_day(self):
        rule = get_rule("general_bhava_saturn_nakshatra")
        self.assertEqual(rule.verses, "70.5-6")
        self.assertEqual(rule.transit_body, "Saturn")
        self.assertEqual(rule.timing_kind, "nakshatra_remainder")
        self.assertEqual(rule.divisor, 27)
        self.assertEqual(rule.pinda_input_layer,
                         "Chapter 69: fully Trikona- and Ekadhipatya-shodhita BAV")
        self.assertEqual(rule.house_phala_layer, "source_unspecified")

    def test_father_nakshatra_and_rashi_arms_remain_distinct(self):
        nak = get_rule("father_saturn_nakshatra")
        rashi = get_rule("father_saturn_rashi")
        self.assertEqual((nak.source_bav_planet, nak.source_house_from_planet),
                         ("Sun", 9))
        self.assertEqual((nak.divisor, nak.timing_kind), (27, "nakshatra_remainder"))
        self.assertTrue(nak.transit_trine_included)
        self.assertEqual((rashi.divisor, rashi.timing_kind),
                         (12, "rashi_remainder"))
        self.assertTrue(rashi.transit_trine_included)
        self.assertEqual(rashi.dasha_gate, "afflicting_dasha_for_severe_result")

    def test_father_natal_and_dasha_conditions_are_not_merged_into_transit_rule(self):
        natal = get_rule("father_natal_fourth_from_sun_malefic")
        guru = get_rule("father_saturn_guru_sthana")
        dasha = get_rule("father_fourth_lord_dasha")
        self.assertEqual(natal.timing_kind, "natal_condition")
        self.assertIsNone(natal.transit_body)
        self.assertEqual(guru.status, "partial")
        self.assertIsNone(guru.transit_body)
        self.assertEqual(guru.timing_kind, "natal_condition")
        self.assertIn("natal placement", guru.notes)
        self.assertIn("guru-sthana", guru.notes)
        self.assertIn("not Mercury", guru.notes)
        self.assertEqual(dasha.dasha_gate,
                         "fourth_lord_unfavourable_vs_favourable")
        self.assertIsNone(dasha.source_bav_planet)

    def test_santhanam_father_composite_is_a_separate_translation_variant(self):
        rule = get_rule("father_santhanam_composite_70_12_14")
        self.assertEqual(rule.source_variant, "Santhanam English translation")
        self.assertEqual(rule.transit_body, "Saturn")
        self.assertEqual(rule.timing_kind, "sign_transit")
        self.assertTrue(rule.transit_trine_included)
        self.assertEqual(rule.dasha_gate,
                         "fourth_lord_unfavourable_vs_favourable")
        self.assertIn("Do not silently merge", rule.notes)

    def test_mother_brother_and_children_rules_preserve_trigger_bodies(self):
        mother = get_rule("mother_saturn_nakshatra")
        brothers = get_rule("brothers_saturn_nakshatra")
        children = get_rule("children_saturn_nakshatra")
        self.assertEqual((mother.source_bav_planet, mother.source_house_from_planet,
                          mother.transit_body, mother.divisor),
                         ("Moon", 4, "Saturn", 27))
        self.assertTrue(mother.transit_trine_included)
        self.assertEqual((brothers.source_bav_planet, brothers.source_house_from_planet,
                          brothers.transit_body, brothers.divisor),
                         ("Mars", 3, "Saturn", 27))
        self.assertFalse(brothers.transit_trine_included)
        self.assertEqual((children.source_bav_planet, children.source_house_from_planet,
                          children.transit_body, children.divisor),
                         ("Jupiter", 5, "Saturn", 27))

    def test_sun_moon_mars_mercury_positive_rules_are_not_saturn_rules(self):
        self.assertEqual(get_rule("sun_ashtakavarga_auspicious_month_year").transit_body,
                         "Sun")
        self.assertEqual(get_rule("moon_ashtakavarga_auspicious_actions").transit_body,
                         "Moon")
        self.assertEqual(get_rule("mars_transit_low_phala").transit_body, "Mars")
        self.assertEqual(get_rule("family_mercury_high_phala").transit_body, "Mercury")

    def test_only_explicit_source_reductions_are_labelled_as_such(self):
        mars = get_rule("land_wife_brothers_trikona_high")
        mercury = get_rule("family_saturn_nakshatra")
        general = get_rule("father_saturn_nakshatra")
        self.assertEqual(mars.house_phala_layer, "trikona_shodhita")
        self.assertEqual(mercury.house_phala_layer,
                         "ashtakavarga_shodhita_unspecified_method")
        self.assertEqual(general.house_phala_layer, "source_unspecified")

    def test_damaged_enemy_verse_is_not_given_an_invented_planet(self):
        rule = get_rule("enemy_conflict_damaged_text")
        self.assertEqual(rule.status, "text_damaged")
        self.assertIsNone(rule.source_bav_planet)
        self.assertIsNone(rule.transit_body)
        self.assertEqual(rule.house_phala_layer, "damaged_source")

    def test_age_year_method_is_separate_and_has_dasha_arishta_gate(self):
        rule = get_rule("longevity_age_years")
        self.assertEqual(rule.timing_kind, "age_year")
        self.assertEqual(rule.dasha_gate, "dasha_arishta_coincidence")
        self.assertIsNone(rule.divisor)
        self.assertIsNone(rule.transit_body)

    def test_saturn_longevity_nakshatra_and_sign_arms_are_separate(self):
        nak = get_rule("longevity_saturn_nakshatra")
        rashi = get_rule("longevity_saturn_rashi")
        self.assertEqual((nak.source_bav_planet, nak.source_house_from_planet),
                         ("Saturn", 8))
        self.assertEqual((nak.divisor, nak.timing_kind), (27, "nakshatra_remainder"))
        self.assertEqual((rashi.divisor, rashi.timing_kind), (12, "rashi_remainder"))
        self.assertTrue(nak.transit_trine_included)
        self.assertTrue(rashi.transit_trine_included)

    def test_santhanam_adds_separate_rashi_remainders_not_in_sanskrit_witness(self):
        pairs = [
            ("mother_saturn_nakshatra", "mother_saturn_rashi_santhanam"),
            ("brothers_saturn_nakshatra", "brothers_saturn_rashi_santhanam"),
            ("family_saturn_nakshatra", "family_saturn_rashi_santhanam"),
            ("children_saturn_nakshatra", "children_saturn_rashi_santhanam"),
            ("wife_saturn_remainder", "wife_saturn_rashi_santhanam"),
        ]
        for sanskrit_id, santhanam_id in pairs:
            sanskrit = get_rule(sanskrit_id)
            santhanam = get_rule(santhanam_id)
            self.assertEqual(sanskrit.divisor, 27, sanskrit_id)
            self.assertEqual(santhanam.divisor, 12, santhanam_id)
            self.assertEqual(santhanam.source_variant,
                             "Santhanam English translation")
            self.assertEqual(santhanam.transit_body, "Saturn")
            self.assertEqual(santhanam.timing_kind, "rashi_remainder")

    def test_santhanam_mars_and_venus_positive_transits_are_distinct(self):
        mars_high = get_rule("mars_transit_high_rekha_santhanam")
        mars_zero = get_rule("mars_transit_zero_rekha_santhanam")
        venus_high = get_rule("wife_venus_high_rekha_santhanam")
        self.assertEqual(mars_high.transit_body, "Mars")
        self.assertEqual(mars_zero.transit_body, "Mars")
        self.assertEqual(venus_high.transit_body, "Venus")
        self.assertEqual(mars_high.source_variant,
                         "Santhanam English translation")
        self.assertIn("threshold", mars_high.notes)
        self.assertIn("zero only", mars_zero.notes)
        self.assertIn("not calibrated", venus_high.notes)

    def test_santhanam_reduction_variants_are_explicit_for_mercury(self):
        mercury = get_rule("family_saturn_nakshatra_santhanam")
        self.assertEqual(mercury.house_phala_layer, "fully_shodhita_bav")
        self.assertEqual(mercury.source_variant,
                         "Santhanam English translation")
        self.assertIn("Trikona and Ekadhipatya", mercury.notes)

    def test_chapter_70_38_to_40_does_not_guess_the_bav_source(self):
        rule = get_rule("longevity_age_years")
        self.assertIsNone(rule.source_bav_planet)
        self.assertEqual(rule.house_phala_layer, "source_unspecified")
        self.assertIn("does not name which planetary BAV", rule.notes)
        self.assertIn("inclusive sign-count", rule.notes)
        self.assertEqual(rule.dasha_gate, "dasha_arishta_coincidence")

    def test_santhanam_age_year_rule_preserves_specific_6_8_dasha_gate(self):
        rule = get_rule("longevity_age_years_santhanam")
        self.assertEqual(rule.source_variant, "Santhanam English translation")
        self.assertEqual(rule.dasha_gate, "shashtashta_dasha_coincidence")
        self.assertIsNone(rule.source_bav_planet)
        self.assertEqual(rule.timing_kind, "age_year")

    def test_chapter_70_41_pinda_identity_is_a_contextual_inference(self):
        rule = get_rule("longevity_saturn_nakshatra")
        self.assertEqual(rule.source_bav_planet, "Saturn")
        self.assertIn("context suggests Saturn's Yoga Pinda", rule.pinda_basis)
        self.assertIn("does not explicitly identify", rule.notes)


if __name__ == "__main__":
    unittest.main()
