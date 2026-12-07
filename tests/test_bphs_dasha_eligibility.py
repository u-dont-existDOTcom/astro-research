"""Synthetic eligibility tests for BPHS alternative Dasha systems."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_dasha_eligibility import ChartContext, evaluate_eligibility  # noqa: E402


def by_name(rows, system, variant):
    return next(x for x in rows if x.system == system and x.variant == variant)


class BPHSAlternativeDashaEligibilityTests(unittest.TestCase):
    def test_eligible_sign_condition_systems(self):
        c = ChartContext(
            lagna_sign=3,
            lagna_lord_sign=9,
            tenth_lord_sign=0,
            sun_sign=3,
            rahu_sign=0,
            lagna_navamsa_lord="Venus",
            lagna_dwadashamsa_sign=3,
            lagna_vargottama=True,
            birth_day_night="day",
            birth_paksha="krishna",
            lagna_hora_lord="Moon",
        )
        rows = evaluate_eligibility(c)
        self.assertTrue(by_name(rows, "Ashtottari", "verse_46_17_rahu_in_kendra_trikona_except_lagna").eligible)
        self.assertTrue(by_name(rows, "Ashtottari", "verse_46_23_day_night_plus_paksha").eligible)
        self.assertTrue(by_name(rows, "Shodshottari", "verse_46_24_paksha_plus_lagna_hora").eligible)
        self.assertTrue(by_name(rows, "Dwadashottari", "lagna_navamsa_lord_venus").eligible)
        self.assertTrue(by_name(rows, "Panchottari", "cancer_lagna_and_cancer_dwadashamsa").eligible)
        self.assertTrue(by_name(rows, "Shatabdika", "lagna_vargottama").eligible)
        self.assertTrue(by_name(rows, "Chaturashiti-sama", "tenth_lord_in_tenth").eligible)
        self.assertTrue(by_name(rows, "Dwisaptati-sama", "lagna_lord_in_lagna_or_seventh").eligible)
        self.assertTrue(by_name(rows, "Shasthayani", "sun_in_lagna").eligible)
        self.assertFalse(by_name(rows, "Shattrimshat-sama", "day_sun_hora_or_night_moon_hora").eligible)

    def test_shattrimshat_day_sun_hora_and_night_moon_hora(self):
        day = evaluate_eligibility(ChartContext(
            birth_day_night="day", lagna_hora_lord="Sun"
        ))
        night = evaluate_eligibility(ChartContext(
            birth_day_night="night", lagna_hora_lord="Moon"
        ))
        self.assertTrue(by_name(day, "Shattrimshat-sama", "day_sun_hora_or_night_moon_hora").eligible)
        self.assertTrue(by_name(night, "Shattrimshat-sama", "day_sun_hora_or_night_moon_hora").eligible)

    def test_missing_inputs_are_unknown_not_ineligible(self):
        rows = evaluate_eligibility(ChartContext())
        self.assertIsNone(by_name(rows, "Ashtottari", "verse_46_17_rahu_in_kendra_trikona_except_lagna").eligible)
        self.assertIsNone(by_name(rows, "Dwadashottari", "lagna_navamsa_lord_venus").eligible)
        self.assertIsNone(by_name(rows, "Chaturashiti-sama", "tenth_lord_in_tenth").eligible)
        self.assertIsNone(by_name(rows, "Kaala Dasha", "twilight_and_ghatika_rule").eligible)

    def test_ashtottari_verse_23_and_shodshottari_verse_24_are_independent(self):
        rows = evaluate_eligibility(ChartContext(
            birth_day_night="day",
            birth_paksha="krishna",
            lagna_hora_lord="Sun",
        ))
        verse_23 = by_name(rows, "Ashtottari", "verse_46_23_day_night_plus_paksha")
        verse_24 = by_name(rows, "Shodshottari", "verse_46_24_paksha_plus_lagna_hora")
        self.assertTrue(verse_23.eligible)
        self.assertFalse(verse_24.eligible)

    def test_shodshottari_verse_24_does_not_add_day_night_gate(self):
        for day_night in ("day", "night"):
            krishna = evaluate_eligibility(ChartContext(
                birth_day_night=day_night,
                birth_paksha="krishna",
                lagna_hora_lord="Moon",
            ))
            shukla = evaluate_eligibility(ChartContext(
                birth_day_night=day_night,
                birth_paksha="shukla",
                lagna_hora_lord="Sun",
            ))
            self.assertTrue(by_name(
                krishna, "Shodshottari", "verse_46_24_paksha_plus_lagna_hora"
            ).eligible)
            self.assertTrue(by_name(
                shukla, "Shodshottari", "verse_46_24_paksha_plus_lagna_hora"
            ).eligible)

    def test_ashtottari_rejects_rahu_in_lagna_or_outside_kendra_trikona(self):
        in_lagna = evaluate_eligibility(ChartContext(
            lagna_sign=0, lagna_lord_sign=1, rahu_sign=0
        ))
        self.assertFalse(by_name(
            in_lagna, "Ashtottari", "verse_46_17_rahu_in_kendra_trikona_except_lagna"
        ).eligible)
        outside = evaluate_eligibility(ChartContext(
            lagna_sign=0, lagna_lord_sign=1, rahu_sign=3
        ))
        self.assertFalse(by_name(
            outside, "Ashtottari", "verse_46_17_rahu_in_kendra_trikona_except_lagna"
        ).eligible)

    def test_ashtottari_accepts_rahu_in_kendra_or_trikona_except_lagna(self):
        for rahu_sign in (4, 5, 7, 9, 10):
            rows = evaluate_eligibility(ChartContext(
                lagna_sign=0, lagna_lord_sign=1, rahu_sign=rahu_sign
            ))
            self.assertTrue(by_name(
                rows, "Ashtottari", "verse_46_17_rahu_in_kendra_trikona_except_lagna"
            ).eligible)


    def test_invalid_sign_index_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_eligibility(ChartContext(lagna_sign=12))


if __name__ == "__main__":
    unittest.main()
