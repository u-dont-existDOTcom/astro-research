#!/usr/bin/env python3
"""Build the revised, researcher-only Life Patterns candidate item bank v04."""

from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RESEARCH = ROOT / "tools" / "astrohd" / "reference" / "research"
BASE_PATH = RESEARCH / "life_patterns_model_feature_candidate_items_v03.json"
REVISION_PATH = RESEARCH / "life_patterns_candidate_item_revisions_v04.json"
AUDIT_PATH = RESEARCH / "life_patterns_source_feature_semantic_equivalence_audit_v03.json"
OUTPUT_PATH = RESEARCH / "life_patterns_model_feature_candidate_items_v04.json"

RESPONSE_SCALES = {
    "COUNT_4W": {"type": "COUNT_BANDS", "options": ["0", "1", "2–3", "4–7", "8 or more"]},
    "COUNT_3M": {"type": "COUNT_BANDS", "options": ["0", "1", "2–3", "4–11", "12 or more"]},
    "COUNT_6M": {"type": "COUNT_BANDS", "options": ["0", "1", "2–3", "4–11", "12 or more"]},
    "COUNT_12M": {"type": "COUNT_BANDS", "options": ["0", "1", "2–3", "4–11", "12 or more"]},
    "COUNT_3Y": {"type": "COUNT_BANDS", "options": ["0", "1", "2–3", "4–9", "10 or more"]},
    "COUNT_CURRENT": {"type": "CURRENT_COUNT_BANDS", "options": ["0", "1", "2–3", "4–7", "8 or more"]},
    "DAYS_4W": {"type": "DAY_COUNT_BANDS", "options": ["0", "1–3", "4–10", "11–20", "21–28"]},
    "OPPORTUNITY_PROPORTION": {
        "type": "PROPORTION_OF_OPPORTUNITIES",
        "options": ["None", "A few", "About half", "Most", "All or nearly all"],
        "denominator_required": True,
    },
    "OPPORTUNITY_RATING_5": {
        "type": "INTENSITY_RATING_5",
        "options": ["Not at all", "A little", "Moderately", "Quite a lot", "Very strongly"],
        "denominator_required": True,
    },
    "RATING_5": {
        "type": "INTENSITY_OR_IMPORTANCE_RATING_5",
        "options": ["Not at all", "A little", "Moderately", "Quite a lot", "Very strongly"],
    },
    "BLIND_RATER_5": {
        "type": "BLIND_RATER_RUBRIC",
        "options": ["1", "2", "3", "4", "5"],
        "anchors": "NOT_YET_DEVELOPED",
        "scored_by": "independent blinded raters",
    },
    "CATEGORICAL": {"type": "ITEM_DEFINED_CATEGORIES", "options": "defined in the question wording"},
    "INFORMANT_CATEGORICAL": {"type": "INFORMANT_CATEGORIES", "options": "defined in the question wording"},
    "INFORMANT_CATEGORICAL_5": {"type": "INFORMANT_ORDERED_CATEGORIES", "options": "defined in the question wording"},
    "INFORMANT_RATING_5": {"type": "INFORMANT_ORDERED_RATING", "options": ["Gentle", "Neutral", "Firm", "Stern", "Harsh"]},
    "OPPORTUNITY_CATEGORICAL": {"type": "OPPORTUNITY_OUTCOME_COUNTS", "options": "separate outcome counts defined in the question wording"},
    "COUNT_AND_CATEGORICAL": {"type": "COUNT_PLUS_CATEGORICAL_STATUS", "options": "count bands plus item-defined category"},
    "COUNT_AND_PROPORTION": {"type": "COUNT_PLUS_PROPORTION", "options": "count bands plus opportunity proportion"},
    "COUNT_AND_RATING": {"type": "COUNT_PLUS_RATING", "options": "count bands plus intensity rating"},
    "COUNT_3M_AND_CATEGORICAL": {"type": "COUNT_PLUS_CATEGORICAL_STATUS", "options": "count bands plus confirmed/disproved/unresolved"},
    "COUNT_3Y_AND_CATEGORICAL": {"type": "COUNT_PLUS_CATEGORICAL_REASON", "options": "count bands plus item-defined reason"},
    "TWO_COUNTS_3Y": {"type": "TWO_SEPARATE_COUNT_FIELDS", "options": "two count bands; do not combine"},
    "ROUTINE_WEEKS_PROPORTION": {"type": "ROUTINE_COUNT_PLUS_WEEKS_PROPORTION", "options": "routine count plus proportion of weeks maintained"},
    "WEEKS_AND_HOURS": {"type": "WEEKS_PLUS_HOURS_PER_WEEK", "options": "week count and hours-per-week bands"},
}

EVIDENCE_SOURCE_CLASSES = {
    "SELF_REPORT": "The participant's own report of their behavior or experience.",
    "PARTICIPANT_RECALLED_OTHERS_COMMENTS": "The participant's recollection of what another person said; this remains self-report and is not independent corroboration.",
    "INDEPENDENT_INFORMANT": "A separately consented person reporting their own direct observations.",
    "BLIND_OBSERVER_TASK": "A standardized task scored by observers blinded to charts, model predictions, and participant self-description.",
    "PROSPECTIVE_DIARY_EMA": "Time-stamped prospective diary or ecological momentary assessment data.",
    "RECORDS_IF_CONSENTED": "Relevant records used only with explicit consent and minimum necessary disclosure.",
    "ARTIFACT_IF_CONSENTED": "A participant-provided work product or artifact used only with explicit consent.",
    "STUDY_RECORDS_IF_CONSENTED": "Study or practice records used only with explicit consent.",
    "PRACTICE_LOG_IF_CONSENTED": "A practice log used only with explicit consent.",
    "INDEPENDENT_RECIPIENT_REPORT": "A recipient's separately collected report of what they understood; not the participant's account of success.",
}

def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def build() -> dict:
    base = load_json(BASE_PATH)
    revisions = load_json(REVISION_PATH)
    audit = load_json(AUDIT_PATH)

    base_items = {item["feature_id"]: item for item in base["items"]}
    revision_items = {item["feature_id"]: item for item in revisions["items"]}
    if len(base_items) != len(base["items"]):
        raise ValueError("v03 candidate bank contains duplicate feature_id values")
    if len(revision_items) != len(revisions["items"]):
        raise ValueError("revision specification contains duplicate feature_id values")
    if set(base_items) != set(revision_items):
        missing = sorted(set(base_items) - set(revision_items))
        extra = sorted(set(revision_items) - set(base_items))
        raise ValueError(f"revision coverage mismatch; missing={missing}; extra={extra}")

    audit_items = audit["items"]
    source_vocabulary_keys = {x["feature_id"] for x in audit_items if x.get("ptolemy_source_vocabulary_present")}
    ptolemy_profile_keys = {x["feature_id"] for x in audit_items if x.get("used_by_current_ptolemy_profiles")}
    lilly_profile_keys = {x["feature_id"] for x in audit_items if x.get("lilly_profile_indices")}
    deception = "deception"
    if deception not in ptolemy_profile_keys or deception not in lilly_profile_keys:
        raise ValueError("expected deception exclusion is not represented in the source audit")
    if deception in base_items:
        raise ValueError("deception must remain excluded from this candidate item bank")

    built_items = []
    question_part_ids = set()
    for old in base["items"]:
        feature_id = old["feature_id"]
        item = copy.deepcopy(old)
        revision = revision_items[feature_id]

        # The v03 file remains the immutable record of the rejected 29/29 split.
        # No active form, partition, or construct-cluster assignment is carried forward.
        for key in (
            "candidate_question",
            "reference_period_candidate",
            "calibration",
            "form",
            "partition_role",
            "related_construct_clusters",
            "candidate_status",
            "coding_status",
            "self_report_quality",
        ):
            item.pop(key, None)

        parts = copy.deepcopy(revision["question_parts"])
        for part in parts:
            part_id = f'{item["question_id"]}-{part["part_id"].upper()}'
            if part_id in question_part_ids:
                raise ValueError(f"duplicate question_part_id: {part_id}")
            question_part_ids.add(part_id)
            if part["response_scale_id"] not in RESPONSE_SCALES:
                raise ValueError(f"undefined response scale {part['response_scale_id']} for {feature_id}")
            part["question_part_id"] = part_id
            part["question_order"] = ["CLOSED_RESPONSE", "NARRATIVE_FOLLOW_UP"]
            part["no_opportunity_code"] = "NO_OPPORTUNITY"
            part["zero_with_opportunity_code"] = "ZERO_WITH_OPPORTUNITY"
            part["unknown_code"] = "UNKNOWN"
            part["not_applicable_code"] = "NOT_APPLICABLE"
            part["skip_code"] = "PREFER_NOT_TO_ANSWER"

            period = part["reference_period_text"].casefold()
            question = part["closed_question"].casefold()
            if part["reference_period"] == "assessment_task":
                if "at the assessment" not in question:
                    raise ValueError(f"assessment period missing from question: {feature_id}")
            elif part["reference_period"] == "current_snapshot":
                if "at the time of the assessment" not in question:
                    raise ValueError(f"current snapshot anchor missing from question: {feature_id}")
            elif period not in question:
                raise ValueError(f"fixed reference period missing from question: {feature_id}/{part['part_id']}")

        item["question_parts"] = parts
        item["evidence_plan"] = copy.deepcopy(revision["evidence_plan"])
        item["candidate_status"] = "REVISED_NOT_COGNITIVELY_TESTED"
        item["coding_status"] = "NO_FROZEN_CODING_RULES"
        item["scoring_eligibility"] = "NOT_FROZEN"
        item["participant_use"] = "NOT_PERMITTED"
        item["participant_sees_feature_id_or_partition"] = False
        item["participant_may_skip"] = True
        if "privacy_handling" in revision:
            item["privacy_handling"] = revision["privacy_handling"]
        item["revision_note"] = revision.get(
            "revision_note",
            "Reworded for a fixed reference period, explicit opportunity denominator, closed response first, and a neutral recent-example probe.",
        )
        built_items.append(item)

    shared_vocabulary_candidates = {
        x["feature_id"] for x in built_items
        if x.get("feature_definition_source_family", "").startswith("Ptolemy III.13 vocabulary key")
    }
    hd_specific_candidates = {
        x["feature_id"] for x in built_items
        if x.get("feature_definition_source_family") == "HD-specific source map"
    }
    part_count = sum(len(x["question_parts"]) for x in built_items)
    if len(built_items) != 58 or part_count != 63:
        raise ValueError(f"expected 58 feature records and 63 question parts; got {len(built_items)} and {part_count}")
    if len(shared_vocabulary_candidates) != 36 or len(hd_specific_candidates) != 22:
        raise ValueError("candidate-family counts do not reconcile to 36 shared-vocabulary plus 22 HD-specific")
    if len(ptolemy_profile_keys) != 36 or len(lilly_profile_keys) != 25 or len(source_vocabulary_keys) != 37:
        raise ValueError("source audit counts changed; re-adjudicate count reconciliation before building")
    if not all(x["evidence_plan"].get("self_report_role") for x in built_items):
        raise ValueError("every item must state the role of self-report")

    return {
        "schema": "life-patterns-model-feature-candidate-items-v04",
        "date_utc": "2026-12-06",
        "status": "REVISED_CANDIDATE_WORDING_NOT_COGNITIVELY_TESTED",
        "supersedes": "life_patterns_model_feature_candidate_items_v03.json",
        "revision_specification": "life_patterns_candidate_item_revisions_v04.json",
        "revision_basis": "The 2026-12-06 independent item review; this v04 revision has not itself received an independent review.",
        "intended_use": "Researcher-only wording candidates for later chart-blind cognitive pretesting after source-semantic review; not a participant instrument.",
        "participant_use": "NOT_PERMITTED",
        "recruitment_authorization": "NONE",
        "scoring_status": "NO_FROZEN_SCORING_OR_CODING_RULES",
        "source_semantic_status": "CROSS_FAMILY_OVERLAPS_UNADJUDICATED",
        "cross_family_admission_rule": "A shared feature key, similar wording, or common question does not establish equivalent source meaning, direction, scope, conditions, or context. Do not pool cross-family scores until exact source clauses are adjudicated.",
        "item_count": len(built_items),
        "question_part_count": part_count,
        "revision_summary": {
            "reviewed_feature_records": 58,
            "material_revision_or_split_recommended": 54,
            "minor_revision_recommended": 3,
            "self_report_not_acceptable_as_scored_evidence": 1,
            "features_split_into_separate_question_parts": ["aspiration", "completion_pull", "frankness", "low_consequence_correction", "practical"],
            "combined_scores_for_split_features": "NOT_PERMITTED_PENDING_SOURCE_AND_CONSTRUCT_REVIEW",
        },
        "count_reconciliation": {
            "ptolemy_source_vocabulary_keys": len(source_vocabulary_keys),
            "ptolemy_profile_used_keys": len(ptolemy_profile_keys),
            "lilly_profile_used_keys": len(lilly_profile_keys),
            "deception_excluded_from_candidate_items": True,
            "candidate_shared_vocabulary_features": len(shared_vocabulary_candidates),
            "candidate_hd_specific_features": len(hd_specific_candidates),
            "candidate_feature_records": len(built_items),
            "explanation": "The 37-key Ptolemy-derived vocabulary includes one key, deception, deliberately excluded from the self-report candidate bank. The remaining 36 candidate features comprise 36 shared-vocabulary records; 22 additional HD-specific records bring the bank to 58. The active Ptolemy and Lilly profile counts are 36 and 25 respectively; after excluding deception, their candidate coverage counts are 35 and 24.",
        },
        "excluded_source_features": [
            {
                "feature_id": "deception",
                "source_families": ["Ptolemy III.13 profiles", "Lilly CVIII profiles"],
                "status": "EXCLUDED_FROM_THIS_CANDIDATE_BANK",
                "reason": "The source label is moralized and stigmatizing, its scope and direction vary by source and context, and a self-report item would be highly vulnerable to social-desirability bias and accusation risk. Reconsider only as a separate source-specific criterion after ethical and source review; do not score deception in this instrument.",
            }
        ],
        "legacy_split": {
            "status": "REJECTED_AS_CONSTRUCT_HELDOUT_VALIDATION",
            "historical_artifact": "life_patterns_model_feature_candidate_items_v03.json",
            "participant_use": "PROHIBITED",
            "active_form_assignments": "NONE",
            "active_partition_assignments": "NONE",
            "reason": "The independent review found extensive cross-form overlap; the 29/29 split is not an independent construct holdout and must not be used to claim construct-heldout validation.",
        },
        "measurement_rules": {
            "fixed_reference_period_required": True,
            "allowed_non_calendar_anchors": ["assessment_task", "current_snapshot"],
            "opportunity_denominator_or_explicit_nonopportunity_anchor_required": True,
            "no_opportunity_code": "NO_OPPORTUNITY",
            "zero_with_opportunity_code": "ZERO_WITH_OPPORTUNITY",
            "unknown_code": "UNKNOWN",
            "not_applicable_code": "NOT_APPLICABLE",
            "skip_code": "PREFER_NOT_TO_ANSWER",
            "question_order": ["CLOSED_RESPONSE", "NARRATIVE_FOLLOW_UP"],
            "narrative_anchor": "Most recent actual instance; do not request the best, most flattering, or most dramatic example.",
            "exact_counts": "Do not force exact recall; use the specified bands and retain opportunity denominators.",
            "separate_evidence_classes": True,
            "participant_recalled_others_comments_are_independent": False,
            "no_trait_feedback_to_participant": True,
            "no_scoring_before_cognitive_testing_and_reliability_review": True,
            "no_cross_family_pooling_before_source_adjudication": True,
        },
        "response_scales": RESPONSE_SCALES,
        "evidence_source_classes": EVIDENCE_SOURCE_CLASSES,
        "privacy_boundary": {
            "public_repository_contains": "Generic question wording, source references, methodology, and synthetic validation fixtures only.",
            "never_publish": ["birth records", "interview responses", "informant identities", "individual model scores", "private research evidence"],
            "sensitive_items": "Optional where marked; no names, exact financial amounts, diagnoses, affiliations, or private narrative details unless a separately approved protocol requires them.",
        },
        "items": built_items,
    }

def main() -> None:
    result = build()
    OUTPUT_PATH.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH.relative_to(ROOT)}")
    print(f"Validated {result['item_count']} feature records and {result['question_part_count']} question parts")

if __name__ == "__main__":
    main()
