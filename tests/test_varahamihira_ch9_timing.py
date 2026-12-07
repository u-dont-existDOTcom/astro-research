"""Synthetic integrity tests for Varahamihira Bṛhat Jātaka Chapter IX rules."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from varahamihira_ch9_timing import RULES, get_rule, validate_registry  # noqa: E402


class VarahamihiraChapterNineRegistryTests(unittest.TestCase):
    def test_registry_validates_and_rule_ids_are_unique(self):
        validate_registry()
        ids = [rule.rule_id for rule in RULES]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 20)

    def test_sun_father_rule_uses_reduced_total_and_raw_house_value(self):
        rule = get_rule("sun_father_saturn_nakshatra")
        self.assertEqual(rule.source_bav_planet, "Sun")
        self.assertEqual(rule.house_from_source, 9)
        self.assertEqual(rule.value_layer, "raw_bav")
        self.assertEqual(rule.total_layer, "reduced_bav")
        self.assertEqual(rule.divisor, 27)
        self.assertEqual(rule.transit_body, "Saturn")
        self.assertTrue(rule.trines_included)
        self.assertEqual(rule.dasha_gate, "malefic_dasha")

    def test_sun_death_month_is_not_a_death_year_predictor(self):
        rule = get_rule("sun_death_month_remainder")
        self.assertEqual(rule.house_from_source, 8)
        self.assertEqual(rule.divisor, 12)
        self.assertEqual(rule.timing_unit, "month_in_death_year")
        self.assertEqual(rule.transit_body, "Sun")
        self.assertIn("already identified death year", rule.notes)

    def test_moon_maternal_and_quarrel_rules_have_distinct_triggers(self):
        mother = get_rule("moon_mother_saturn_nakshatra")
        quarrel = get_rule("moon_quarrel_moon_nakshatra")
        self.assertEqual(mother.house_from_source, 4)
        self.assertEqual(mother.transit_body, "Saturn")
        self.assertEqual(mother.divisor, 27)
        self.assertTrue(mother.trines_included)
        self.assertEqual(quarrel.house_from_source, 8)
        self.assertEqual(quarrel.transit_body, "Moon")
        self.assertEqual(quarrel.divisor, 27)
        self.assertEqual(quarrel.event_domain, "quarrel, anger and grief")

    def test_mars_and_mercury_zero_sign_rules_use_saturn_as_trigger(self):
        mars = get_rule("mars_saturn_zero_rekha")
        mercury = get_rule("mercury_saturn_zero_rekha")
        self.assertEqual(mars.source_bav_planet, "Mars")
        self.assertEqual(mercury.source_bav_planet, "Mercury")
        self.assertEqual(mars.transit_body, "Saturn")
        self.assertEqual(mercury.transit_body, "Saturn")
        self.assertIn("if Mars is powerful", mars.notes)
        self.assertIn("weak", mars.notes)

    def test_venus_maximum_rule_uses_reduced_bav_and_preserves_ties(self):
        rule = get_rule("venus_transit_largest_rekha")
        self.assertEqual(rule.value_layer, "reduced_bav")
        self.assertEqual(rule.transit_body, "Venus")
        self.assertIn("Preserve ties", rule.notes)

    def test_saturn_and_mars_path_sums_are_age_years_not_transit_dates(self):
        saturn = get_rule("saturn_age_years")
        mars = get_rule("mars_age_years")
        self.assertEqual(saturn.timing_unit, "age_year")
        self.assertEqual(mars.timing_unit, "age_year")
        self.assertEqual(saturn.source_bav_planet, "Saturn")
        self.assertEqual(mars.source_bav_planet, "Mars")
        self.assertIn("inclusive/exclusive", saturn.notes)

    def test_sav_thresholds_are_explicit(self):
        rule = get_rule("sav_transit_threshold")
        self.assertEqual(rule.value_layer, "sav")
        self.assertIn("more than 30", rule.calculation)
        self.assertIn("25–30", rule.calculation)
        self.assertIn("fewer than 25", rule.calculation)

    def test_sav_age_year_sums_are_separate_domains(self):
        disease = get_rule("sav_year_disease_saturn_lagna_mars")
        poison = get_rule("sav_year_poison_rahu_mars_saturn")
        benefic = get_rule("sav_year_benefic_occupants")
        self.assertEqual(disease.timing_unit, "age_year")
        self.assertEqual(poison.timing_unit, "age_year")
        self.assertEqual(benefic.timing_unit, "age_year")
        self.assertNotEqual(disease.rule_id, poison.rule_id)

    def test_sav_death_month_is_within_an_already_known_death_year(self):
        rule = get_rule("sav_death_month")
        self.assertEqual(rule.divisor, 12)
        self.assertEqual(rule.timing_unit, "month_in_death_year")
        self.assertIsNone(rule.house_from_source)
        self.assertEqual(rule.value_layer, "sav")
        self.assertEqual(rule.total_layer, "raw_bav")
        self.assertIn("8th house from Lagna", rule.notes)
        self.assertIn("already identified death year", rule.notes)

    def test_ashtakavarga_lifespan_formula_is_distinct_from_bphs_ch71(self):
        rule = get_rule("ashtakavarga_planetary_lifespan")
        self.assertEqual(rule.value_layer, "raw_bav")
        self.assertEqual(rule.total_layer, "weighted_bav")
        self.assertEqual(rule.divisor, 27)
        self.assertEqual(rule.timing_unit, "lifespan_estimate")
        self.assertIn("multiply by 7", rule.calculation)
        self.assertIn("3/4", rule.calculation)
        self.assertIn("one of four", rule.notes)
        self.assertIn("Do not merge", rule.notes)

    def test_saturn_specific_lifespan_uses_eighth_from_lagna_not_saturn(self):
        rule = get_rule("ashtakavarga_saturn_specific_lifespan")
        self.assertEqual(rule.source_bav_planet, "Saturn")
        self.assertIsNone(rule.house_from_source)
        self.assertIn("8th from Lagna", rule.calculation)
        self.assertEqual(rule.divisor, 27)
        self.assertEqual(rule.dasha_gate, "malefic_dasha_for_death")
        self.assertEqual(rule.timing_unit, "lifespan_estimate")
        self.assertIn("8th from Lagna", rule.notes)


if __name__ == "__main__":
    unittest.main()
