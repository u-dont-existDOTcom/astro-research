#!/usr/bin/env python3
"""Build a source-bound model-feature/question coverage and overlap audit.

This is a design audit only: it never scores a person or assigns a split.
"""
from __future__ import annotations
import hashlib, json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
R = ROOT / "tools/astrohd/reference/research"
BANK = R / "life_patterns_comprehensive_question_bank_v02.json"
HD_MAP = R / "life_patterns_interview_observable_construct_crosswalk_v01.json"
HD_SPECIFIC = R / "hd_specific_observable_block_v01.json"
HD_ARCHETYPE = R / "hd_complete_archetype_observable_v01.json"
PTOLEMY = R / "ptolemy_iii13_planet_character_operational_v01.json"
LILLY = R / "lilly_cviii_planet_character_operational_v01.json"
OUT = R / "life_patterns_model_feature_question_crosswalk_v01.json"

# Direct = the prompt asks for the behavior itself, albeit still unvalidated.
# Adjacent = a related response that cannot be treated as the target construct.
SHARED_MAP = {
    "inquiry": ([], ["TF1-G01", "TF1-G04", "EP-EVIDENCE-REASON", "MYSTERY"], "Problem-solving and curiosity are related but do not establish a sustained tendency to investigate beyond immediate necessity.", "When a question genuinely interests you and there is no immediate practical need, how often do you actively seek explanations or investigate it further?"),
    "invention": ([], ["TF1-G04", "S02", "ART"], "Troubleshooting, self-initiation and creative production do not by themselves establish a recurrent tendency to devise new methods rather than follow instructions.", "When an existing method is adequate but you see a possible alternative, how often do you devise and try a new method?"),
    "learning": (["LEARNING_HISTORY"], ["S01", "TF1-G01"], "The optional life-history item captures actual learning, but not a stable rate of sustained study in a fixed recent period.", "Over the past six months, how often have you deliberately pursued learning or study beyond what immediate tasks required?"),
    "detail": ([], ["TF1-D0", "S01", "TF1-G17"], "Refining a practiced skill and correcting an error are not the same as checking precise details or working painstakingly on important tasks.", "When a task has important small details, what do you normally do to check them before considering it finished?"),
    "practical": ([], ["TF1-G04", "S02", "S03", "EP-PROJECT-FOLLOWTHROUGH"], "Troubleshooting and project initiation do not establish a repeated tendency to organize practical affairs and implement plans.", "Think of a recent ordinary task with several steps. How did you organize the steps and carry them through?"),
    "work": ([], ["S15", "S12", "S13", "VOCATION", "TF1-G16"], "Persistence on a valued project and recovery after heavy workload do not establish ordinary sustained effort across meaningful tasks.", "In an ordinary recent month, how often did you sustain effort on meaningful tasks even when the work itself was not especially enjoyable?"),
    "firmness": ([], ["BELIEF_CHANGE", "S20", "S03"], "Stable beliefs or priorities do not establish maintaining a settled position or purpose despite ordinary opposition.", "When someone you respect challenges a settled view or purpose, what usually determines whether you maintain it or revise it?"),
    "change_mind": (["BELIEF_CHANGE"], ["S20", "TF1-G01"], "The optional item directly asks about belief change, but does not cover changes in practical purposes or a bounded frequency period.", "Over the past year, how often have you changed a settled view or purpose after new information, and in what kinds of situations?"),
    "deliberation": ([], ["S03", "TF1-G01", "S17"], "Choosing whether to accept responsibility or make a fair allocation is not a direct measure of considering consequences before consequential decisions.", "Before a decision with meaningful consequences, how often do you deliberately consider likely outcomes before acting?"),
    "discussion": ([], ["TF1-G02", "EP-EVIDENCE-REASON", "MYSTERY"], "Explaining or arguing about facts is not the same as regularly engaging in reasoned intellectual discussion.", "How often do you seek out or take part in reasoned discussions about ideas, even when no decision depends on them?"),
    "eloquence": ([], ["TF1-G02", "S08", "TF1-G05"], "Tailoring an explanation and reported persuasion outcomes do not independently measure fluent, effective communication.", "When you explain an idea aloud to someone unfamiliar with it, how often do you feel able to express it clearly and fluently?"),
    "talk": ([], [], "The current bank does not ask how much the participant typically speaks in ordinary interactions.", "In ordinary social settings, how much do you tend to speak compared with the amount of time you listen?"),
    "aspiration": ([], ["TF1-G16", "VOCATION", "STATUS", "TF1-STATUS"], "Meaningful effort, occupation and public responsibility do not establish recurrent pursuit of far-reaching achievement or recognition.", "Across the past few years, what long-range achievements or forms of recognition, if any, have you actively pursued?"),
    "faith_practice": (["BELIEF"], ["RENUNCIATION", "MYSTERY"], "The optional item directly identifies practices but combines several types and does not quantify frequency or duration.", "During a typical month, how often do you engage in religious, spiritual or contemplative practices, if any?"),
    "reflection": (["EP-CHOSEN-REFLECTION"], ["MYSTERY", "BELIEF"], "Chosen time alone for contemplation is direct but combines contemplation with studying and enjoyable activities; actual sustained reflection is not isolated.", "In an ordinary week, how often do you deliberately spend time reflecting on important or abstract questions?"),
    "leadership": ([], ["EP-LEADERSHIP-HISTORY", "S09", "S10", "TF1-G06"], "Coordination and informal influence do not necessarily mean taking command when a group needs direction.", "When a group needs someone to set direction and no role has been assigned, how often do you step into that directing role?"),
    "confrontation": ([], [], "Reasoned disagreement and error correction do not measure initiating or sustaining confrontations or quarrels.", "When a disagreement becomes tense, how often do you actively continue the confrontation rather than pause, de-escalate or leave it?"),
    "anger": ([], ["ANGER_REPAIR", "S18", "S19"], "Grievance duration and responses to distress do not establish how often anger arises or how quickly it becomes overt.", "In ordinary frustrating situations, how often do you become visibly angry quickly, if at all?"),
    "harshness": ([], [], "Correcting errors or feeling anger does not establish a tendency to treat other people sternly or harshly.", "When someone makes a mistake that affects you, how do you usually speak to them about it?"),
    "compassion": ([], ["S18", "S19", "RECIPROCITY", "PARENTING"], "Emotional resonance, helping and caregiving are related but do not establish recurrent concrete assistance or consideration in response to distress.", "When someone is distressed and you are able to help, how often do you take a practical step to support them?"),
    "generosity": ([], ["RECIPROCITY", "TF1-G19", "S17"], "Helping and fair contribution do not establish giving time or resources beyond immediate obligation.", "In an ordinary month, how often do you voluntarily give time or resources to others beyond what you are required to do?"),
    "sociability": (["TF1-A0"], ["TF1-G18", "HOME", "BONDS"], "The core item directly asks whether free time is protected or spent with company, but does not quantify seeking or engaging in friendly company across contexts.", "When you have a genuine choice, how often do you actively seek friendly company rather than spend the time alone?"),
    "solitude": (["TF1-A0"], ["EP-CHOSEN-REFLECTION", "HOME"], "The core item directly asks whether free time is protected or spent with company, but does not isolate preference for solitude from opportunity or activity choice.", "When both company and time alone are equally available, how often do you choose to spend the time alone?"),
    "trust_caution": ([], [], "The current bank does not ask how readily a person suspects possible misconduct before clear evidence; do not infer suspicion from evidence-seeking.", "When an explanation seems inconsistent, how do you balance assuming good faith, considering possible misconduct and seeking more evidence?"),
    "frankness": ([], ["TF1-F0", "S08", "PRIVACY"], "Audience adaptation and privacy do not establish direct, open communication of intentions or opinions.", "When you disagree or have a preference, how directly do you usually state it to the other person?"),
    "self_restraint": ([], [], "Keeping commitments and balancing requests do not establish restraint of strong immediate desires when they conflict with commitments.", "When an immediate desire conflicts with a commitment you have made, what do you usually do?"),
    "pleasure": (["SENSORY_ENJOYMENT"], ["PLAY", "CONTENTMENT"], "The optional item identifies sensory pleasures but not whether enjoyable experiences are regularly prioritized over other considerations.", "When you have free time and resources, how often do you choose an enjoyable or sensory experience even when another practical activity is available?"),
    "aesthetic": (["ART"], ["SENSORY_ENJOYMENT"], "The optional item directly separates making art from appreciating beauty, but has no bounded frequency for aesthetic engagement.", "Over the past month, how often have you deliberately sought out art, music, beauty or aesthetic experiences for their own sake?"),
    "lavish_spending": ([], ["RESOURCES", "TF1-G20"], "Resource circumstances and desired uses do not measure actual spending beyond planned practical limits; avoid requesting amounts or account details.", "Without giving amounts, how often do you spend more than you had planned on enjoyable or status-related purchases?"),
    "boasting": ([], [], "Recognition preferences and actual status do not establish how often someone boasts about achievements.", "In ordinary conversations, how often do you bring up your own achievements or status when nobody has asked?"),
    "faultfinding": ([], [], "Correcting factual errors is not equivalent to criticizing faults in other people or their conduct.", "When you notice a fault in another person that has no practical consequence, how often do you point it out?"),
    "deception": ([], [], "Intentional misrepresentation for advantage is not suitable for self-report scoring without independent, ethically obtained corroboration; do not infer it from suspicion, error or privacy.", None),
    "reliability": (["TF1-M03"], ["EP-PROJECT-FOLLOWTHROUGH", "RECIPROCITY"], "Small voluntary commitments are directly relevant but do not establish a general rate of keeping agreements when inconvenient.", "In the past six months, how often have you kept an important promise even when doing so became inconvenient?"),
    "modesty": ([], [], "Recognition preference and disclosure do not establish avoiding status display or claims of superiority.", "When describing an achievement, how do you usually present your own contribution: emphasize it, downplay it, or describe it matter-of-factly?"),
    "risk": ([], ["S02", "TF1-ROUTINE-CHANGE"], "Starting projects and choosing novelty do not establish choosing ventures with meaningful uncertainty or potential loss.", "When a safer option and a riskier option are both viable, how often do you choose the option with meaningful uncertainty or potential loss?"),
    "cheerfulness": ([], ["PLAY"], "Playfulness is not equivalent to ordinary cheerful expression or mood; the awe item is not used as a proxy.", "During ordinary interactions over the past month, how often would you describe yourself as cheerful or upbeat?"),
    "timidity": ([], [], "The current bank does not ask whether fear or lack of confidence commonly inhibits action; avoid inferring this from quietness or solitude.", "When you want to act in an ordinary situation, how often do fear or lack of confidence cause you to hesitate?")
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_inputs():
    bank = json.loads(BANK.read_text())
    hd_map = json.loads(HD_MAP.read_text())
    hd_specific = json.loads(HD_SPECIFIC.read_text())
    hd_archetype = json.loads(HD_ARCHETYPE.read_text())
    ptolemy = json.loads(PTOLEMY.read_text())
    lilly = json.loads(LILLY.read_text())
    return bank, hd_map, hd_specific, hd_archetype, ptolemy, lilly


def build():
    bank, hd_map, hd_specific, hd_archetype, ptolemy, lilly = load_inputs()
    questions = {q["id"]: q for group in bank["questions"].values() for q in group}
    if len(questions) != 83:
        raise ValueError("Question-bank item count drift")
    optional_ids = {q["id"] for q in bank["questions"]["optional_topics"]}
    experience_ids = {q["id"] for q in bank["questions"]["experience_and_meaning"]}
    probe_ids = {q["id"] for q in bank["questions"]["conditional_microprobes"]}

    ptolemy_features = set().union(*(set(v) for v in ptolemy["domains"].values()))
    lilly_features = set().union(*(set(r.get(k, {})) for r in lilly["profiles"] for k in ("strong", "weak")))
    hd_direct = set().union(*(set(r["direct"]) for r in hd_archetype["rules"]))
    hd_proxy = set().union(*(set(r["proxy"]) for r in hd_archetype["rules"]))
    hd_archetype_features = hd_direct | hd_proxy
    hd_specific_ids = {x["id"] for x in hd_specific["items"]}
    if (len(ptolemy_features), len(hd_archetype_features), len(hd_specific_ids)) != (37, 26, 22):
        raise ValueError("Model-feature vocabulary drift")
    if not lilly_features <= ptolemy_features or not hd_archetype_features <= ptolemy_features:
        raise ValueError("Shared vocabulary drift")

    shared_features = []
    for feature in sorted(ptolemy_features):
        used = []
        used_pt = any(feature in r.get(k, {}) for r in ptolemy["profiles"] for k in ("dignified", "opposite"))
        if used_pt:
            used.extend(["western_fixed", "western_conditioned"])
        if feature in lilly_features:
            used.append("western_lilly")
        if feature in hd_archetype_features:
            used.append("hd_archetype")
        direct, adjacent, limit, proposal = SHARED_MAP[feature]
        for qid in direct + adjacent:
            if qid not in questions:
                raise ValueError(f"Unknown question {qid} for {feature}")
        if feature == "deception":
            status = "NOT_ADMISSIBLE_FROM_SELF_REPORT"
        elif direct:
            status = "DIRECT_BUT_LIMITED"
        elif adjacent:
            status = "PARTIAL_OR_ADJACENT"
        else:
            status = "NOT_COVERED"
        modules = lambda ids: {qid: ("optional" if qid in optional_ids else "conditional" if qid in probe_ids else "experience" if qid in experience_ids else "core_or_supplemental") for qid in ids}
        shared_features.append({
            "feature_id": feature,
            "source_definition": next(ptolemy["domains"][d][feature] for d in ptolemy["domains"] if feature in ptolemy["domains"][d]),
            "source_domains": [d for d in ptolemy["domains"] if feature in ptolemy["domains"][d]],
            "model_families": used,
            "direct_question_ids": direct,
            "adjacent_question_ids": adjacent,
            "direct_question_modules": modules(direct),
            "adjacent_question_modules": modules(adjacent),
            "coverage_status": status,
            "measurement_limit": limit,
            "candidate_new_question_not_validated": proposal,
            "scoring_status": "NO_SCORING_FROM_THIS_CROSSWALK"
        })

    hd_cross = {x["id"]: x for x in hd_map["items"]}
    if set(hd_cross) != hd_specific_ids:
        raise ValueError("HD-specific crosswalk drift")
    additions = {
        "reciprocal_support": (["RECIPROCITY", "S17"], []),
        "selective_disclosure": (["PRIVACY"], []),
        "notice_needs": ([], ["S19", "RECIPROCITY"]),
        "mood_social_expression": ([], ["S18", "S19"]),
    }
    hd_features = []
    for item in hd_specific["items"]:
        old = hd_cross[item["id"]]
        direct = list(old["direct_question_ids"])
        adjacent = list(old["adjacent_question_ids"])
        add_direct, add_adjacent = additions.get(item["id"], ([], []))
        direct += add_direct
        adjacent += add_adjacent
        direct = list(dict.fromkeys(direct))
        adjacent = list(dict.fromkeys(q for q in adjacent if q not in direct))
        for qid in direct + adjacent:
            if qid not in questions:
                raise ValueError(f"Unknown question {qid} for HD feature {item['id']}")
        hd_features.append({
            "feature_id": item["id"], "source_domain": item["domain"],
            "source_definition": item["definition"], "model_families": ["hd_specific"],
            "direct_question_ids": direct, "adjacent_question_ids": adjacent,
            "coverage_status": "DIRECT_BUT_LIMITED" if direct else old["coverage_status"],
            "existing_crosswalk_status": old["coverage_status"],
            "measurement_limit": old["missing_distinction"],
            "candidate_new_question_not_validated": None,
            "scoring_status": "NO_SCORING_FROM_THIS_CROSSWALK"
        })
        # Specific candidate prompts for gaps, based on the feature definition and old crosswalk.
        hd_features[-1]["candidate_new_question_not_validated"] = {
            "persuasion_capacity": "What, if anything, later indicated that your explanation changed the other person's understanding or action? Keep the answer self-reported unless independently verified.",
            "persuasion_use": "Over the past month, when you wanted to change someone's view, how often did you deliberately use persuasive framing rather than simply provide information?",
            "narrative_expression": "When explaining an important lesson, how often do you use a personal experience or story rather than only abstract explanation?",
            "projection_expectations": "What practical problems do people repeatedly bring to you to solve, even when you have not offered to take them on?",
            "unsolicited_recognition": "Have people independently identified a particular aptitude of yours and sought your help with it before you offered?",
            "verbal_group_guidance": "In groups where you have no formal authority, how often do people adopt your suggestions and act on them?",
            "practice_perfection": "After you become basically competent at a skill, how often do you repeat it specifically to improve precision or execution?",
            "mastery_as_end": "After a practical goal is already met, how often do you continue refining a skill simply because mastery itself matters to you?",
            "regular_rhythm": "In an ordinary week, which self-chosen daily or weekly rhythms do you actually maintain, and how consistently?",
            "burst_rest": "Over the past three months, has your activity tended to alternate between unusually intense bursts and substantially reduced activity, or followed another pattern?",
            "completion_pull": "When an unfinished project has no deadline or external consequence, how much does it remain mentally active and pull you toward completion?",
            "experiential_revision": "When a method does not work as expected, how often do you try it, observe the result, and deliberately adapt your next attempt based on what happened?",
            "novelty_motive": "When two options are equally useful and practical, how often do you choose the unfamiliar one simply because it is new?",
            "status_ladder": "Across the past few years, how much have you actively pursued advancement in rank, formal responsibility or material position?",
            "competition_win": "When competing with another person, how much does outperforming them matter apart from improving your own performance or reaching a shared goal?",
            "meaningful_struggle": "What kinds of substantial difficulty do you willingly accept because the aim matters to you, even when progress is slow?",
            "resource_control": "When a group or project has shared resources, how much do you prefer to decide how those resources are allocated?",
            "low_consequence_correction": None,
            "reciprocal_support": "In ongoing relationships, how do you balance giving and receiving support when there is no immediate exchange?",
            "selective_disclosure": "How do you decide which personal experiences to share with different people, and how much do trust and the relationship affect that choice?",
            "notice_needs": "How often do you notice another person's practical or emotional need before they ask, and what do you usually do with that observation?",
            "mood_social_expression": "In otherwise similar social settings, how much does your willingness to talk or engage change depending on your mood?"
        }.get(item["id"])
        hd_features[-1]["direct_question_modules"] = modules(direct)
        hd_features[-1]["adjacent_question_modules"] = modules(adjacent)

    all_features = {x["feature_id"]: x for x in shared_features + hd_features}
    question_to_features: dict[str, set[str]] = defaultdict(set)
    for feature in all_features.values():
        for qid in feature["direct_question_ids"] + feature["adjacent_question_ids"]:
            question_to_features[qid].add(feature["feature_id"])

    # Direct-only overlap is the scoring graph. Direct+adjacent overlap is a
    # conservative contamination graph: adjacent answers are not scoreable,
    # but can reveal a construct that the other form intended to hold out.
    def make_components(include_adjacent: bool):
        qmap = defaultdict(set)
        for feature in all_features.values():
            ids = feature["direct_question_ids"]
            if include_adjacent:
                ids = ids + feature["adjacent_question_ids"]
            for qid in ids:
                qmap[qid].add(feature["feature_id"])
        parent = {k: k for k in all_features}
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(a, b):
            a, b = find(a), find(b)
            if a != b:
                parent[b] = a
        for features in qmap.values():
            fs = sorted(features)
            for f in fs[1:]:
                union(fs[0], f)
        groups = defaultdict(set)
        for feature_id in all_features:
            groups[find(feature_id)].add(feature_id)
        records = []
        for i, features in enumerate(sorted(groups.values(), key=lambda x: (-len(x), sorted(x)[0])), 1):
            qids = sorted({q for f in features for q in (all_features[f]["direct_question_ids"] + (all_features[f]["adjacent_question_ids"] if include_adjacent else []))})
            records.append({"component_id": f"{'ALL' if include_adjacent else 'DIR'}-{i:02d}", "feature_ids": sorted(features), "question_ids": qids, "feature_count": len(features), "question_count": len(qids)})
        return qmap, records
    direct_question_to_features, direct_components = make_components(False)
    all_question_to_features, all_components = make_components(True)
    direct_feature_ids = {x["feature_id"] for x in all_features.values() if x["coverage_status"] == "DIRECT_BUT_LIMITED"}
    direct_components_with_evidence = [c for c in direct_components if direct_feature_ids.intersection(c["feature_ids"])]

    def summarize(items):
        return {
            "total": len(items),
            "direct_but_limited": sum(x["coverage_status"] == "DIRECT_BUT_LIMITED" for x in items),
            "partial_or_adjacent": sum(x["coverage_status"] == "PARTIAL_OR_ADJACENT" for x in items),
            "not_covered": sum(x["coverage_status"] == "NOT_COVERED" for x in items),
            "not_admissible_from_self_report": sum(x["coverage_status"] == "NOT_ADMISSIBLE_FROM_SELF_REPORT" for x in items)
        }
    shared_summary = summarize(shared_features)
    hd_summary = summarize(hd_features)
    all_direct = shared_features + hd_features
    direct_module_counts = defaultdict(int)
    for feature in all_direct:
        if feature["coverage_status"] == "DIRECT_BUT_LIMITED":
            modules = set(feature["direct_question_modules"].values())
            if "core_or_supplemental" in modules:
                direct_module_counts["has_core_or_supplemental_direct_item"] += 1
            if "optional" in modules:
                direct_module_counts["requires_optional_topic_for_direct_coverage"] += 1
            if "conditional" in modules:
                direct_module_counts["requires_conditional_probe_for_direct_coverage"] += 1

    model_registry = [
        {"family": "HD contextual/structural baseline", "selector_count": 1, "primary_behavior_model": False, "uses_same_59_feature_bank": False, "split_eligibility": "SEPARATE_BASELINE_UNTIL_OLD_QUESTION_PACKET_IS_HARMONIZED", "note": "The selector receives a special contextual/structural baseline from a separate earlier question packet, not from the same v2 feature bank."},
        {"family": "HD archetype", "selector_count": 40, "primary_behavior_model": True, "feature_registry": "shared_37", "split_eligibility": "NOT_READY_PENDING_DIRECT_COVERAGE_AND_BLINDED_CODING"},
        {"family": "HD specific observables", "selector_count": 80, "primary_behavior_model": True, "feature_registry": "hd_specific_22", "split_eligibility": "NOT_READY_PENDING_DIRECT_COVERAGE_AND_BLINDED_CODING"},
        {"family": "Western direct-sign baseline", "selector_count": 1, "primary_behavior_model": False, "uses_same_59_feature_bank": False, "split_eligibility": "NONBEHAVIORAL_BASELINE_CONTROL"},
        {"family": "Western fixed Ptolemy", "selector_count": 64, "primary_behavior_model": True, "feature_registry": "shared_37", "split_eligibility": "NOT_READY_PENDING_DIRECT_COVERAGE_AND_BLINDED_CODING"},
        {"family": "Western conditioned Ptolemy", "selector_count": 128, "primary_behavior_model": True, "feature_registry": "shared_37", "split_eligibility": "NOT_READY_PENDING_DIRECT_COVERAGE_AND_BLINDED_CODING"},
        {"family": "Western Lilly", "selector_count": 960, "primary_behavior_model": True, "feature_registry": "shared_37", "split_eligibility": "NOT_READY_PENDING_DIRECT_COVERAGE_AND_BLINDED_CODING"}
    ]

    obj = {
        "schema": "astrohd-model-feature-question-crosswalk-v01",
        "date_utc": "2026-12-06",
        "status": "FEATURE_COVERAGE_AUDIT_NOT_VALIDATED_NOT_SPLIT_READY",
        "purpose": "Identify whether the exact observable features used by the current person-specific HD/Western selector are measured by the v2 chart-blind question bank, and identify question-induced overlap that must constrain any later development/held-out split.",
        "question_bank": {"path": "tools/astrohd/reference/research/life_patterns_comprehensive_question_bank_v02.json", "sha256": sha(BANK), "item_count": 83},
        "model_sources": {
            "hd_specific": {"path": str(HD_SPECIFIC.relative_to(ROOT)), "sha256": sha(HD_SPECIFIC), "feature_count": len(hd_specific_ids), "source_status": hd_specific["status"]},
            "hd_archetype": {"path": str(HD_ARCHETYPE.relative_to(ROOT)), "sha256": sha(HD_ARCHETYPE), "feature_count": len(hd_archetype_features), "source_status": hd_archetype["status"]},
            "western_ptolemy": {"path": str(PTOLEMY.relative_to(ROOT)), "sha256": sha(PTOLEMY), "feature_count": len(ptolemy_features), "source_status": ptolemy["status"]},
            "western_lilly": {"path": str(LILLY.relative_to(ROOT)), "sha256": sha(LILLY), "feature_count": len(lilly_features), "source_status": lilly["status"]}
        },
        "current_selector_registry": {"HD_total": 121, "Western_total": 1153, "models": model_registry, "note": "The 121/1,153 totals include baseline/control and special-evidence arms; they are not all equally eligible behavioral hypotheses."},
        "coverage_summary": {"shared_37": shared_summary, "hd_specific_22": hd_summary, "all_59": summarize(all_direct), "direct_feature_module_counts": dict(direct_module_counts)},
        "shared_features": shared_features,
        "hd_specific_features": hd_features,
        "question_overlap": {
            "direct_scoring_question_to_feature_ids": {k: sorted(v) for k, v in sorted(direct_question_to_features.items())},
            "direct_scoring_indivisible_components": direct_components,
            "direct_scoring_component_count_including_unmeasured_singletons": len(direct_components),
            "direct_scoring_components_with_at_least_one_directly_measured_feature": len(direct_components_with_evidence),
            "directly_measured_feature_count": len(direct_feature_ids),
            "all_current_question_to_feature_ids": {k: sorted(v) for k, v in sorted(all_question_to_features.items())},
            "potential_contamination_components": all_components,
            "potential_contamination_component_count": len(all_components),
            "rule": "If one response is used to code multiple model features, those features cannot be placed in different partitions. If a response could substantively elicit a feature assigned to the other partition, narrow the question, suppress that coding or mark the held-out feature contaminated. Direct-only and potential-contamination graphs are reported separately; adjacent items are not scoring evidence."
        },
        "partition_status": {
            "assigned": False,
            "status": "NOT_SPLIT_READY",
            "reasons": [
                "The current bank has mostly partial/adjacent rather than direct coverage for the model feature vocabulary.",
                "Several features have no adequate question; intentional deception is not admissible from self-report alone.",
                "The selector includes a special contextual baseline built from a different earlier question packet.",
                "No predeclared response-to-feature coding rubric exists for new participants.",
                "Question-overlap components must be balanced by source domain, not raw item count."
            ],
            "next_gates": [
                "Independent review of this feature crosswalk without access to participant charts or prior fit results.",
                "Add neutral candidate questions only for material uncovered distinctions; run chart-blind cognitive pretests.",
                "Freeze source-specific response coding criteria, including positive/negative/unknown/mixed and opportunity denominators.",
                "Build a two-form, construct-disjoint assignment balanced across model domains; test feasibility against overlap components.",
                "Run synthetic selector tests and freeze model IDs, denominators, tie tolerance and abstention policy."
            ]
        },
        "limits": [
            "This is a human-authored development crosswalk, not content validity, response-process validity or predictive validation.",
            "Direct-but-limited is not the same as validated or objectively verified.",
            "Partial/adjacent items must not be promoted to direct merely because a participant gives a detailed answer.",
            "Unknown, skipped, no opportunity, mixed and refusal are not negative evidence.",
            "The current feature maps were developed after prior case exposure; a new cohort can test a frozen prospective operationalization, not retroactively restore blinding to historical derivation."
        ]
    }
    OUT.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"out": str(OUT), "shared": shared_summary, "hd_specific": hd_summary, "direct_component_count": len(direct_components), "potential_contamination_component_count": len(all_components)}, indent=2))
    for c in all_components:
        print(c["component_id"], "features", c["feature_count"], c["feature_ids"], "questions", c["question_ids"])


if __name__ == "__main__":
    build()
