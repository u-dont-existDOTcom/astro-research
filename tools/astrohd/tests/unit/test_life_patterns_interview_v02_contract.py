"""Contract tests for the chart-blind Life Patterns v2 research package."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BANK_PATH = ROOT / "tools/astrohd/reference/research/life_patterns_comprehensive_question_bank_v02.json"
CROSSWALK_PATH = ROOT / "tools/astrohd/reference/research/life_patterns_cross_system_model_readiness_crosswalk_v02.json"
PARTICIPANT_PATH = ROOT / "docs/astrohd/life_patterns_comprehensive_participant_chat_v2.md"
RESEARCHER_PATH = ROOT / "docs/astrohd/person_specific_model_selection_interview_integration_20261206.md"


class LifePatternsInterviewV02ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank = json.loads(BANK_PATH.read_text())
        cls.crosswalk = json.loads(CROSSWALK_PATH.read_text())
        cls.participant = PARTICIPANT_PATH.read_text()
        cls.researcher = RESEARCHER_PATH.read_text()
        cls.groups = cls.bank["questions"]
        cls.ids = {q["id"] for group in cls.groups.values() for q in group}

    def test_question_bank_has_expected_versioned_modules_and_counts(self):
        self.assertEqual(self.bank["schema"], "life-patterns-comprehensive-question-bank-v02")
        self.assertEqual(self.bank["counts"], {
            "core": 25,
            "supplemental_development": 20,
            "optional_topics": 23,
            "experience_items": 8,
            "conditional_microprobes": 7,
        })
        self.assertEqual(sum(map(len, self.groups.values())), 83)

    def test_question_ids_are_unique_and_optional_limits_are_preserved(self):
        all_ids = [q["id"] for group in self.groups.values() for q in group]
        self.assertEqual(len(all_ids), len(set(all_ids)))
        policy = self.bank["routing_policy"]
        self.assertIn("at most five", policy["optional_topics"])
        self.assertIn("maximum two", policy["microprobes"])
        self.assertIn("separate explicit consent", policy["experience"].lower())

    def test_crosswalk_covers_53_domains_without_scoring(self):
        self.assertEqual(len(self.crosswalk["items"]), 53)
        self.assertEqual(self.crosswalk["coverage_summary"], {
            "DIRECT_BUT_LIMITED": 6,
            "PARTIAL_OR_ADJACENT": 41,
            "OUTSIDE_SCOPE_FOR_PERSONALITY_INTERVIEW": 6,
        })
        for item in self.crosswalk["items"]:
            for key in (
                "core_or_supplement_question_ids_direct_limited",
                "core_or_supplement_question_ids_adjacent",
                "optional_topic_question_ids",
                "experience_question_ids",
            ):
                self.assertTrue(set(item[key]).issubset(self.ids), (item["domain_id"], key))
            self.assertEqual(item["scoring_status"], "NO_SCORING_FROM_CROSSWALK")
            self.assertEqual(item["heldout_status"], "NOT_ASSIGNED_NOT_FROZEN")

    def test_selector_scope_is_not_misrepresented_as_all_traditions(self):
        models = {m["family"]: m for m in self.crosswalk["model_families"]}
        self.assertTrue(models["Human Design"]["currently_in_person_specific_selector"])
        self.assertEqual(models["Human Design"]["candidate_selector_count"], 121)
        self.assertTrue(models["Western traditional (Ptolemy/Lilly)"]["currently_in_person_specific_selector"])
        self.assertEqual(models["Western traditional (Ptolemy/Lilly)"]["candidate_selector_count"], 1153)
        for family in ("Chinese (BaZi/Zi Wei)", "Vedic (Saravali)", "Gene Keys", "Maya systems"):
            self.assertFalse(models[family]["currently_in_person_specific_selector"], family)

    def test_participant_export_consent_defaults_fail_closed(self):
        match = re.search(r"~~~json\n(.*?)\n~~~", self.participant, re.S)
        self.assertIsNotNone(match)
        schema = json.loads(match.group(1))
        consent = schema["consent"]
        self.assertEqual(consent["core_research_use"], None)
        self.assertEqual(consent["independent_review"], None)
        self.assertEqual(consent["share_with_named_researcher"], None)
        self.assertEqual(consent["optional_life_history"], None)
        self.assertEqual(consent["experience_and_meaning"], None)

    def test_participant_protocol_is_chart_blind_and_does_not_score(self):
        self.assertIn("will not ask for or use birth date, birth time, birthplace", self.participant)
        self.assertIn("Do not calculate a birth chart, rank models, estimate a birth time", self.participant)
        self.assertIn("not a diagnosis or a validated personality test", self.participant)
        self.assertIn("Do not search Memory", self.participant)
        self.assertIn("how often the relevant situation or opportunity actually arose", self.participant)
        self.assertIn("frequency_as_reported", self.participant)
        self.assertIn("intensity_as_reported", self.participant)
        self.assertIn("will not be posted in the public astrology repository", self.participant)
        self.assertFalse(json.loads(re.search(r"~~~json\n(.*?)\n~~~", self.participant, re.S).group(1))["collection"]["raw_source_publication"])

    def test_model_protocol_separates_both_uniqueness_axes_and_birth_time_limits(self):
        self.assertIn("Chart-position uniqueness within one model", self.researcher)
        self.assertIn("Model-selection uniqueness for one person", self.researcher)
        self.assertIn("cannot discover a person's date of birth or exact birth time by itself", self.researcher)
        self.assertIn("not yet integrated into the shared person-specific selector", self.researcher)

    def test_v2_optional_modules_are_not_forced(self):
        for text in (
            "no more than five new optional topics in one session",
            "separate explicit consent",
            "maximum two per session",
            "declining all is a complete response",
        ):
            self.assertIn(text, self.participant.lower())


if __name__ == "__main__":
    unittest.main()
