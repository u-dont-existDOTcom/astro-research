#!/usr/bin/env python3
"""Build a provisional source-semantic adjudication of cross-family Life Patterns keys.

This is a textual source review, not an independent source-specialist sign-off,
psychometric validation, or permission to pool scores.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RESEARCH = ROOT / "tools" / "astrohd" / "reference" / "research"
AUDIT_PATH = RESEARCH / "life_patterns_source_feature_semantic_equivalence_audit_v03.json"
PTOLEMY_PATH = RESEARCH / "ptolemy_iii13_planet_character_operational_v01.json"
LILLY_PATH = RESEARCH / "lilly_cviii_planet_character_operational_v01.json"
HD_PATH = RESEARCH / "hd_complete_archetype_observable_v01.json"
OUTPUT_PATH = RESEARCH / "life_patterns_source_feature_semantic_adjudication_v01.json"

FAMILY_NAMES = {
    "Ptolemy III.13 profiles": "PTOLEMY",
    "Lilly CVIII profiles": "LILLY",
    "HD archetype rules": "HD",
}
PAIR_NAMES = {
    ("PTOLEMY", "LILLY"): "PTOLEMY_LILLY",
    ("PTOLEMY", "HD"): "PTOLEMY_HD",
    ("LILLY", "HD"): "LILLY_HD",
}
VALID_STATUSES = {
    "SAME_OBSERVABLE_CORE",
    "NARROWER_OBSERVABLE_OVERLAP",
    "ADJACENT_DISTINCT",
    "NON_EQUIVALENT",
}

# These judgments concern observable semantics only. They do not claim that
# the traditions share an ontology, causal mechanism, direction, or validation.
JUDGMENTS = {
    "aesthetic": {
        "PTOLEMY_LILLY": ("ADJACENT_DISTINCT", "Ptolemy's Venus-related clauses emphasize love of beauty, arts, and the Muses; Lilly's Venus profile includes elegance and poetic/artistic qualities. The shared aesthetic domain is plausible, but appreciation, taste, artistic disposition, and actively pursuing aesthetic activities are not interchangeable."),
    },
    "boasting": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly describe braggarts, boasters, or boasting. The candidate item narrows this to unsolicited mention of one's own achievements, possessions, or position; the sources do not restrict boasting to those topics."),
    },
    "change_mind": {
        "PTOLEMY_LILLY": ("ADJACENT_DISTINCT", "Ptolemy explicitly describes being prone to changing one's mind in several contrary planetary mixtures. Lilly's Mercury-weak description says unconstant, a broader instability term that does not specifically establish reversal of a settled view or purpose."),
    },
    "cheerfulness": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both describe cheerfulness directly; Ptolemy also names playfulness in a Mars-Venus mixture. The candidate's ordinary-interaction expression is a narrower behavioral indicator, not a complete account of either planetary profile."),
        "PTOLEMY_HD": ("SAME_OBSERVABLE_CORE", "Ptolemy names cheerful or playful expression and the HD Gate 58 secondary description explicitly describes happy, joyful social expression. The HD theme also includes enlivening others and improvement pressure, which the item does not measure."),
        "LILLY_HD": ("SAME_OBSERVABLE_CORE", "Lilly's strong Venus description includes cheerfulness; the secondary HD Gate 58 description also centers joyful expression. Neither source makes the item a context-free or constant trait."),
    },
    "compassion": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy explicitly names compassion, kindness, and beneficence; Lilly's Venus profile includes mercy and beneficence. The proposed item measures one behavioral expression—concrete help when another person is distressed—not the full disposition."),
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy's compassion/kindness and HD care/support themes overlap, especially Gate 27 and Channel 27-50. The HD description is conditional on available capacity and appropriate recipients; distress-triggered help is a narrower indicator."),
        "LILLY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Lilly's merciful/bountiful language and HD care/support themes share a helping core. Reciprocity, family/group responsibility, and resource conditions in HD are not identical to general mercy."),
    },
    "confrontation": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both describe quarrelsomeness, strife, contentiousness, or provoking disputes. Ptolemy also places contentiousness in more than one planetary mixture and condition; the item narrows the construct to initiating or sustaining heated disagreements."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "The HD witnesses concern meaningful struggle, provocation, or eliciting emotional reactions. Those themes do not establish a recurrent tendency to quarrel or sustain interpersonal arguments."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's quarrelsome description is interpersonal conflict behavior; the HD struggle/provocation themes have different purposes and contexts. Do not score them as the same construct."),
    },
    "deception": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources contain explicit lying, deceit, or deceptive conduct. The candidate definition narrows this to knowingly misrepresenting facts for advantage, but the source language is morally loaded and appears in different planetary mixtures and conditions. This feature remains excluded from the self-report candidate bank."),
    },
    "deliberation": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy uses terms corresponding to prudence, calculation, caution, and judgement; Lilly's strong Saturn/Jupiter descriptions include advised, excogitating, or prudent qualities. The proposed item measures one specific behavior—considering options and consequences before consequential decisions."),
    },
    "detail": {
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy's accurate/painstaking descriptions and HD focus/detail themes share attention to particulars. Gate 9/52 emphasize focus and concentration; Gate 62 emphasizes precise facts in communication. Systematically checking consequential tasks is one narrower indicator and should not be conflated with verbal precision."),
    },
    "discussion": {
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy explicitly describes fondness for discussion. HD Gate 17 concerns opinions, logical frameworks, and testing ideas against criticism. A timed discussion-of-ideas item captures a narrower shared observable behavior, not every Gate 17 theme."),
    },
    "eloquence": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly use eloquence or eloquent speech in their favorable Mercury/Venus-related descriptions. A standardized explanation task measures only one observable aspect of this broad capacity."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "HD Gate 23 concerns expressing or explaining distinctive insights but explicitly allows communication difficulty; Gate 56 concerns storytelling; Gate 62 concerns factual detail. These do not jointly establish fluent, effective communication as the same construct as eloquence."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's Mercury-strong description explicitly names eloquence. HD narrative, insight, and detail themes may support communication but do not guarantee fluency or listener comprehension."),
    },
    "faith_practice": {
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "Ptolemy's mixtures include religious rites, mysteries, piety, and god-fearing descriptions. The cited HD profile witness refers indirectly to spiritual paths, not a clear recurring practice. Religious identity, interest, belief, and practice must remain distinct."),
    },
    "faultfinding": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Ptolemy explicitly uses fault-finders and censorious language; Lilly's weak Saturn description includes repining and related criticism. The item narrows this to pointing out perceived shortcomings in other people's conduct."),
        "PTOLEMY_HD": ("NON_EQUIVALENT", "HD Gate 18 concerns correcting perceived flaws in patterns or systems, with an explicitly impersonal improvement frame. Interpersonal criticism of other people is not the same behavior."),
        "LILLY_HD": ("NON_EQUIVALENT", "Lilly's faultfinding/censorious theme concerns criticism of people; HD correction is framed as impersonal repair and pattern improvement. Do not pool these."),
    },
    "firmness": {
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy names firmness, persistence, and inflexibility; selected HD gate/profile themes concern consistency with one's nature, principles, or point of view. Maintaining a settled plan under objection is a narrower indicator; it must not be coded as refusing evidence or as decision accuracy."),
    },
    "frankness": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy's outspoken descriptions and Lilly's Mars-strong open speech share plain expression. The item narrows this to directly stating a disagreement or preference in a particular social context."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "The HD 10-20 theme is expression consistent with self, not necessarily frankness, plain disclosure, or direct disagreement."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's open speech and HD self-consistent expression are related but not interchangeable; authenticity does not establish directness."),
    },
    "generosity": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly name generosity, liberality, or bounty. The proposed item measures one concrete giving behavior beyond obligation and should not be treated as the whole disposition."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "The HD Gate 8/channel 1-8 theme is individual contribution. Contribution can be creative, practical, or social and does not necessarily mean giving money, belongings, or time beyond obligation."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's liberality/bounty and HD contribution themes overlap broadly, but HD contribution is not necessarily generosity in the resource-giving sense."),
    },
    "harshness": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy describes sternness and harsh conduct; Lilly's weak Mars descriptions include cruelty and tyranny, which are broader and more severe. A rating of tone in disagreement is a narrower, less moralized indicator."),
    },
    "inquiry": {
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy describes inquisitiveness and investigation of law, custom, hidden matters, and mysteries. HD Gate 4/63 and Channel 4-63 concern explanations, questioning, and testing patterns. Curiosity-driven exploration beyond immediate necessity is a narrower shared behavior; Gate 61's esoteric-mystery theme is not by itself ordinary inquiry."),
    },
    "invention": {
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy explicitly uses inventive language. HD Gate 1/3 and related themes concern creative expression or creating new forms under constraints. Devising and actually using a new-to-self method is a narrower indicator; artistic expression and unusual ideas alone do not establish practical invention."),
    },
    "lavish_spending": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly include prodigality, lavish expenditure, or spendthrift behavior in relevant planetary descriptions. The item measures deviation from the participant's own plan, not absolute spending level or wealth."),
    },
    "leadership": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy names leadership, command, and leading; Lilly describes governors and aptitude for government. Taking charge of an unassigned group task is a narrower behavioral indicator than formal authority, status, or leadership capacity."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "HD Gate 7 and Gate 31/channel 7-31 concern role direction and accepted verbal guidance. Influence or offering a path is not necessarily taking command, assigning tasks, or exercising group authority."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's governor/government descriptions and HD accepted guidance overlap in group direction but differ in command, authority, and how leadership is enacted."),
    },
    "learning": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy describes learned, fond of learning, or intellectual qualities; Lilly's Mercury-strong profile includes studiousness and learning arts. Self-directed study beyond immediate requirements is a narrower indicator, not a measure of ability or achievement."),
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "HD line 1/profile 1-3 research and investigation support a learning/study core. Gate 16/48 and several experiential profiles instead concern skill practice, accumulated understanding, or learning by experience; these are related but not all equivalent to deliberate study."),
        "LILLY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Lilly's studiousness/learning and HD research-oriented profile themes overlap. HD skill-practice and experiential-learning proxies must remain separate from self-directed study."),
    },
    "pleasure": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly describe pleasure-loving or delight-seeking tendencies. The item should measure the priority given to immediately enjoyable options, not assume that all sensory enjoyment is excessive or that it requires spending."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "HD Gate 30 and related channels emphasize longing for new experiences; Gates 35/36 also emphasize novelty and experience. Novelty-seeking is not the same as prioritizing sensual or immediately enjoyable experiences."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's pleasure-loving descriptions and HD experience-seeking themes may co-occur but are not equivalent; novelty or emotional experience does not establish pleasure priority."),
    },
    "practical": {
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "Ptolemy explicitly uses practical, business, and capable-of-achieving-ends descriptions. The HD witnesses concern managing or directing resources, valued work, and practical problem solving in specific contexts. General planning and implementation is broader and should not be inferred from any one resource or profile theme."),
    },
    "reflection": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy describes deep thinking, philosophy, and investigation; Lilly's Saturn-strong description includes pondering profound matters. Sustained reflection on broad questions is a narrower behavioral indicator."),
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "HD Gates 24/33/47/64 and Channels 13-33/47-64 explicitly concern repeated mental examination, reviewing past experience, and making sense of impressions. The proposed item focuses on deliberate sustained reflection, not privacy, rumination, or decision authority."),
        "LILLY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Lilly's profound contemplation and HD reflection/review themes share sustained thought. The HD material also includes past-memory processing and withdrawal, which the proposed item does not fully capture."),
    },
    "reliability": {
        "PTOLEMY_LILLY": ("ADJACENT_DISTINCT", "The mapped Ptolemy terms include trustworthiness, untrustworthiness, or keeping faith in restricted contexts; Lilly's Mercury-weak language includes faithlessness. Keeping inconvenient commitments is a specific behavior, not a full measure of trustworthiness or fidelity."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "HD Gate 29 concerns commitment to an experience and Gate 42 completing cycles; these do not establish keeping promises to other people. Persistence and promise-keeping must remain separate."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's faithfulness/unfaithfulness language is broader than task persistence; HD commitment/completion themes are not equivalent to interpersonal reliability."),
    },
    "risk": {
        "PTOLEMY_LILLY": ("ADJACENT_DISTINCT", "Ptolemy and Lilly describe venturesomeness, daring, recklessness, fearlessness, or courage, often in bodily or martial contexts. Choosing an option with meaningful potential loss is related but does not establish recklessness, courage, or general risk appetite."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "HD Gate 28 links risk to existential purpose and meaningful struggle; Gate 51 concerns competitive challenges; Gates 35/36 concern new experience. These are specific motives and contexts, not generic risk-taking."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's martial courage/fearlessness and HD purpose-driven or competitive challenge themes are not interchangeable with risk acceptance across financial, health, social, or career domains."),
    },
    "sociability": {
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "Ptolemy's descriptions include being companionable, friendly, or not companionable. HD Gate 22 is mood-dependent social expression and profile/network themes concern friendship or opportunity networks; neither is a general preference for company in all free-time contexts."),
    },
    "solitude": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly describe solitary behavior or love of solitariness. Some descriptions may reflect withdrawal, sadness, or social difficulty rather than a freely chosen preference; the item must measure choice when company is available."),
        "PTOLEMY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "HD Gate 33 and profiles 2/4, 2/5, and 5/2 describe privacy, being on one's own, or withdrawing to reflect. Choosing to be alone when company is available is a narrower indicator; privacy and solitude are not identical in every context."),
        "LILLY_HD": ("NARROWER_OBSERVABLE_OVERLAP", "Lilly's solitary/love-of-solitariness descriptions and HD privacy/withdrawal themes share an observable alone-time core. The item should distinguish chosen solitude from isolation, privacy, and reflective withdrawal."),
    },
    "talk": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Ptolemy's talkative/garrulous descriptions and Lilly's taciturn/prattling descriptions concern amount or style of speech. The item should use an ordinary-conversation speaking/listening measure and retain cultural context."),
        "PTOLEMY_HD": ("NON_EQUIVALENT", "HD Gate 56 concerns storytelling and narrative stimulation, not how much a person speaks in ordinary conversation. Narrative skill is not talkativeness."),
        "LILLY_HD": ("NON_EQUIVALENT", "Lilly's talkativeness/taciturnity and HD narrative storytelling are distinct constructs. Do not use a storytelling item as a talk-volume measure."),
    },
    "timidity": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly describe cowardice, fearfulness, or timorousness in contrary/weak descriptions. The item narrows this to holding back because of concern about outcomes or evaluation; it must not be treated as a clinical diagnosis."),
    },
    "trust_caution": {
        "PTOLEMY_LILLY": ("SAME_OBSERVABLE_CORE", "Both sources explicitly use suspicious, mistrustful, or wary language. The candidate item narrows this to suspicion of misconduct before clear evidence in regular relationships. Ptolemy's Saturn-Venus example is specifically relational/marital, and the mapped trait occurs in both strong/dignified and weak/opposite descriptions in the source registers."),
        "PTOLEMY_HD": ("NON_EQUIVALENT", "The cited HD 5/1 profile witness concerns practical communication, research, and concern for reputation; it does not establish generalized suspicion that others are dishonest."),
        "LILLY_HD": ("NON_EQUIVALENT", "Lilly's mistrust/suspicion is an interpersonal attitude; the cited HD profile theme concerns reputation and practical communication, not generalized suspicion."),
    },
    "work": {
        "PTOLEMY_LILLY": ("NARROWER_OBSERVABLE_OVERLAP", "Ptolemy and Lilly both describe laboriousness, industriousness, or being fond of toil in relevant profiles. The item measures sustained effort on personally meaningful tasks when progress slows, not total work capacity or virtue."),
        "PTOLEMY_HD": ("ADJACENT_DISTINCT", "HD Gate 14 concerns directing energy/resources toward valued work; Gate 40 balances work and rest; Gates 29/42/46 concern commitment or completion of chosen experiences. These are conditional, specific themes rather than general sustained work effort."),
        "LILLY_HD": ("ADJACENT_DISTINCT", "Lilly's laboriousness/industriousness and HD resource-directed work or cycle completion are related but not interchangeable. Do not pool generic work stamina with specific HD work/commitment themes."),
    },
}

def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def canonical_pair(a: str, b: str) -> str:
    order = {"PTOLEMY": 0, "LILLY": 1, "HD": 2}
    x, y = sorted((a, b), key=order.get)
    return f"{x}_{y}"

def condition_summary(feature_id: str, pt_profiles: list, li_profiles: list, hd_witnesses: list) -> dict:
    pt_dignified = []
    pt_opposite = []
    for p in pt_profiles:
        if feature_id in p.get("dignified", {}):
            pt_dignified.append({"profile_index": p["profile_index"], "operational_map_code": p["dignified"][feature_id]})
        if feature_id in p.get("opposite", {}):
            pt_opposite.append({"profile_index": p["profile_index"], "operational_map_code": p["opposite"][feature_id]})
    li_strong = []
    li_weak = []
    for p in li_profiles:
        if feature_id in p.get("strong", {}):
            li_strong.append({"profile_index": p["profile_index"], "operational_map_code": p["strong"][feature_id]})
        if feature_id in p.get("weak", {}):
            li_weak.append({"profile_index": p["profile_index"], "operational_map_code": p["weak"][feature_id]})
    direct = [x for x in hd_witnesses if x.get("polarity") == "direct"]
    proxy = [x for x in hd_witnesses if x.get("polarity") == "proxy"]
    return {
        "ptolemy": {
            "dignified_occurrences": pt_dignified,
            "opposite_occurrences": pt_opposite,
            "appears_in_both_condition_sets": bool(pt_dignified and pt_opposite),
            "dignified_operational_codes": sorted({x["operational_map_code"] for x in pt_dignified}),
            "opposite_operational_codes": sorted({x["operational_map_code"] for x in pt_opposite}),
            "shared_operational_codes": sorted({x["operational_map_code"] for x in pt_dignified} & {x["operational_map_code"] for x in pt_opposite}),
            "coding_note": "These integer markers are the project's operational coding, not numerical values in Ptolemy's text.",
            "interpretation_limit": "Dignified/opposite planetary configurations are not a single universal positive/negative trait scale; retain the exact planetary mixture and source clause.",
        },
        "lilly": {
            "strong_occurrences": li_strong,
            "weak_occurrences": li_weak,
            "appears_in_both_condition_sets": bool(li_strong and li_weak),
            "strong_operational_codes": sorted({x["operational_map_code"] for x in li_strong}),
            "weak_operational_codes": sorted({x["operational_map_code"] for x in li_weak}),
            "shared_operational_codes": sorted({x["operational_map_code"] for x in li_strong} & {x["operational_map_code"] for x in li_weak}),
            "coding_note": "These integer markers are the project's operational coding, not numerical values in Lilly's text.",
            "interpretation_limit": "Strong/well-affected and weak/unfortunate planetary descriptions are not interchangeable with Ptolemy's dignity conditions; some mapped features occur in both Lilly condition sets.",
        },
        "hd": {
            "direct_witness_count": len(direct),
            "proxy_witness_count": len(proxy),
            "direct_rule_ids": [x["rule_id"] for x in direct],
            "proxy_rule_ids": [x["rule_id"] for x in proxy],
            "interpretation_limit": "Direct/proxy are operational mapping labels, not empirical confidence. Gate descriptions from the current secondary witness are explicitly limited to a gate in a defined center and black/conscious; the full first-party corpus and every line variant were not freshly collated.",
        },
    }

def build() -> dict:
    audit = load(AUDIT_PATH)
    pt = load(PTOLEMY_PATH)
    li = load(LILLY_PATH)
    hd = load(HD_PATH)
    pt_by = {i: {**p, "profile_index": i} for i, p in enumerate(pt["profiles"], 1)}
    li_by = {i: {**p, "profile_index": i} for i, p in enumerate(li["profiles"], 1)}

    items = []
    pair_counts = Counter()
    status_counts = Counter()
    expected_feature_ids = set(JUDGMENTS)

    for row in audit["items"]:
        if len(row["families_using_key"]) < 2:
            continue
        feature_id = row["feature_id"]
        if feature_id not in JUDGMENTS:
            raise ValueError(f"missing manual judgment for {feature_id}")

        families = [FAMILY_NAMES[x] for x in row["families_using_key"]]
        pairwise = []
        for a, b in itertools.combinations(families, 2):
            pair_key = canonical_pair(a, b)
            if pair_key not in JUDGMENTS[feature_id]:
                raise ValueError(f"missing {pair_key} judgment for {feature_id}")
            status, rationale = JUDGMENTS[feature_id][pair_key]
            if status not in VALID_STATUSES:
                raise ValueError(f"invalid status {status} for {feature_id}/{pair_key}")
            pairwise.append({
                "pair": pair_key,
                "status": status,
                "rationale": rationale,
                "shared_score_permission": "NOT_AUTHORIZED",
                "measurement_implication": (
                    "A narrow common indicator may be considered only after independent source review and cognitive testing; preserve source-specific direction and conditions."
                    if status in {"SAME_OBSERVABLE_CORE", "NARROWER_OBSERVABLE_OVERLAP"}
                    else "Use source-specific indicators or exclude this cross-family mapping; do not treat the same item as measuring both constructs."
                ),
            })
            pair_counts[pair_key] += 1
            status_counts[status] += 1

        p_profiles = [pt_by[i] for i in row["ptolemy_profile_indices"]]
        l_profiles = [li_by[i] for i in row["lilly_profile_indices"]]
        h_witnesses = row["hd_archetype_rule_witnesses"]
        sources = {
            "ptolemy": {
                "profile_indices": row["ptolemy_profile_indices"],
                "profile_witnesses": [
                    {
                        "profile_index": p["profile_index"],
                        "bodies": p["bodies"],
                        "source_relation": p["source_relation"],
                        "dignified_value": p.get("dignified", {}).get(feature_id),
                        "opposite_value": p.get("opposite", {}).get(feature_id),
                        "source_locator": p["source_locator"],
                    } for p in p_profiles
                ],
            },
            "lilly": {
                "profile_indices": row["lilly_profile_indices"],
                "profile_witnesses": [
                    {
                        "profile_index": p["profile_index"],
                        "body": p["body"],
                        "strong_value": p.get("strong", {}).get(feature_id),
                        "weak_value": p.get("weak", {}).get(feature_id),
                        "printed_page": p["printed_page"],
                    } for p in l_profiles
                ],
            },
            "hd": {
                "rule_witnesses": [
                    {
                        "rule_id": x["rule_id"],
                        "rule_kind": x["kind"],
                        "mapping_polarity": x["polarity"],
                        "operational_basis": x["basis"],
                    } for x in h_witnesses
                ],
            },
        }
        if feature_id == "deception":
            item_decision = "EXCLUDED_FROM_SELF_REPORT_CANDIDATE_BANK"
        elif any(x["status"] in {"ADJACENT_DISTINCT", "NON_EQUIVALENT"} for x in pairwise):
            item_decision = "SOURCE_SPECIFIC_MEASUREMENT_REQUIRED_FOR_AT_LEAST_ONE_FAMILY_PAIR"
        else:
            item_decision = "NARROW_COMMON_INDICATOR_CANDIDATE_ONLY_AFTER_INDEPENDENT_REVIEW_AND_COGNITIVE_TEST"

        items.append({
            "feature_id": feature_id,
            "shared_vocabulary_definition": row["ptolemy_source_vocabulary"]["definition"],
            "active_families": families,
            "source_witnesses": sources,
            "condition_summary": condition_summary(feature_id, p_profiles, l_profiles, h_witnesses),
            "pairwise_adjudications": pairwise,
            "candidate_measurement_decision": item_decision,
            "source_semantic_status": "PROVISIONAL_TEXTUAL_ADJUDICATION_PENDING_INDEPENDENT_REVIEW",
            "scoring_or_pooling": "NOT_AUTHORIZED",
            "review_note": "The adjudication is a first-pass comparison of the recorded source witnesses and operational paraphrases. It does not establish empirical validity, causal equivalence, or permission to pool model scores.",
        })

    if set(x["feature_id"] for x in items) != expected_feature_ids:
        raise ValueError("manual judgment feature set does not match active multi-family audit")
    if len(items) != 33:
        raise ValueError(f"expected 33 active multi-family features, got {len(items)}")
    non_active_vocab_crossovers = []
    for row in audit["items"]:
        if row.get("ptolemy_source_vocabulary_present") and not row.get("used_by_current_ptolemy_profiles"):
            non_active_vocab_crossovers.append({
                "feature_id": row["feature_id"],
                "ptolemy_vocabulary_definition": row.get("ptolemy_source_vocabulary", {}).get("definition"),
                "active_families": row["families_using_key"],
                "status": "NOT_AN_ACTIVE_PTOLEMY_PROFILE_COMPARISON",
                "reason": "The key exists in the Ptolemy-derived vocabulary but is not used by a current Ptolemy III.13 profile row. Do not count it as an active Ptolemy-versus-other-family model overlap.",
            })
    total_pairs = sum(pair_counts.values())
    if total_pairs != 67:
        raise ValueError(f"expected 67 pairwise comparisons, got {total_pairs}")

    return {
        "schema": "astrohd-life-patterns-source-feature-semantic-adjudication-v01",
        "date_utc": "2026-12-06",
        "status": "PROVISIONAL_TEXTUAL_ADJUDICATION_NOT_INDEPENDENTLY_REVIEWED",
        "purpose": "Compare the recorded Ptolemy III.13, Lilly CVIII, and contemporary Human Design operational meanings before deciding whether a common behavioral item is defensible.",
        "method": "Read the recorded source clauses and modern HD semantic witnesses; compare observable behavior, scope, motive, context, and source conditions; classify each active family pair separately. This is not a psychometric or predictive-validity test.",
        "source_register": {
            "ptolemy": {
                "author": "Claudius Ptolemy",
                "work": "Tetrabiblos, Book III, chapter 13",
                "translation_witness": pt["source"]["edition"],
                "read_scope": pt["source"]["read_scope"],
                "url": pt["source"]["url"],
                "source_limit": "The Greek text has not been freshly collated against a critical edition in this adjudication. Preserve the translation and the recorded paragraph/page locators.",
            },
            "lilly": {
                "author": "William Lilly",
                "work": "Christian Astrology, Book III, chapter CVIII",
                "edition": "1647 title-page retype states second edition, corrected and amended; other online metadata labels it first edition. Edition identity remains a witness conflict pending bibliographic collation.",
                "method_chapter": "Book III, chapter CVII, printed pp. 534–538: principal significator, dignity-holder, dispositor, Mercury's assumed nature, multiple occupants, and condition rules.",
                "method_chapter_text_witness_url": "https://cdn.astmd.gr/attachments/2023/11/29/williamlilly500-543.pdf#page=36",
                "operational_map_witness": li["source"]["witness"],
                "operational_map_url": li["source"]["url"],
                "operational_map_read_scope": li["source"]["read_scope"],
                "profile_chapter": "Book III, chapter CVIII, printed pp. 539–543: five planetary character descriptions, both condition clauses, luminary modifiers, and planetary-mixture examples.",
                "chapter_text_witness_url": "https://cdn.astmd.gr/attachments/2023/11/29/williamlilly500-543.pdf#page=41",
                "additional_chapter_transcription_url": "https://theemeraldtablet.com/books/lilly-christian-astrology-1647/book-3-chapter-108/",
                "title_page_witness_url": "https://oss.azoth.work/mooc/pdf/c90fde4965c388fb/Christian-Astrology-1647-Digital-Version.pdf#page=1",
                "source_method_limit": "CVIII is not a standalone natal personality algorithm. CVII first identifies the significator through the Ascendant/intercepted sign, dignity, dispositor, Mercury's conjunction or dispositor, and multiple occupants; CVIII then describes planetary manners and modifies them through luminary testimony and mixtures. The adjective list must remain attached to that selection and condition process.",
                "source_limit": "The chapter excerpt is a text transcription of printed pp. 500–543, not a fresh photographic collation. The 1647 edition label conflicts across online witnesses; do not claim first-print collation or a resolved edition identity.",
            },
            "human_design": {
                "tradition": "Contemporary Human Design",
                "mechanical_witnesses": hd["source"]["mechanical_witnesses"],
                "semantic_witnesses": hd["source"]["semantic_witnesses"],
                "read_mode": hd["source"]["read_mode"],
                "map_limitations": hd["source"]["limitations"],
                "source_limit": "The map reuses prior owner-authored catalogues and selected contemporary secondary semantic witnesses. It is not a fresh full first-party Ra Uru Hu source collation, all line variants, or an empirical behavior measure. The Human.Design gate page states that its short descriptions apply to gates in a defined center and black/conscious.",
            },
        },
        "classification_taxonomy": {
            "SAME_OBSERVABLE_CORE": "The sources describe substantially the same observable behavior or disposition. This does not imply identical full construct scope, source condition, polarity, or causal theory.",
            "NARROWER_OBSERVABLE_OVERLAP": "A measurable behavior is a defensible narrower facet of a broader source description. It cannot stand in for the whole source construct.",
            "ADJACENT_DISTINCT": "The themes are related but differ in behavior, motive, context, or unit of analysis. Separate source-specific measures are required.",
            "NON_EQUIVALENT": "The shared feature key is a false bridge; the underlying source themes are not the same construct.",
        },
        "critical_rules": [
            "A shared feature key or similar question wording is not proof of source-semantic equivalence.",
            "Ptolemy III.13 frames character judgment as a complex combination involving Mercury, the Moon, planetary configurations, rulers, signs, and other conditions; do not turn its descriptions into context-free trait labels.",
            "Lilly CVII must be read with CVIII: CVII determines the principal significator and relevant dignity/dispositor/Mercury/multiple-occupant conditions; CVIII supplies planetary manners descriptions and mixture examples. CVIII adjectives alone are not a complete natal method.",
            "Ptolemy dignified/opposite configurations and Lilly strong/weak planetary descriptions are different source condition systems. Neither is a universal positive/negative personality scale.",
            "A feature appearing in both condition sets or in different planetary mixtures must retain its exact source clause and condition; do not infer a monotonic trait direction from a modern feature key.",
            "HD gate/channel/profile themes are contemporary doctrinal hypotheses and operational paraphrases, not historical Ptolemaic or Lilly constructs.",
            "Direct/proxy labels in the HD map are mapping judgments, not empirical confidence or evidence of predictive validity.",
            "Participant-recalled comments about what another person said are not independent informant evidence.",
            "No pair in this audit authorizes shared scoring, cross-family pooling, participant administration, or recruitment.",
        ],
        "non_active_source_vocabulary_crossovers": non_active_vocab_crossovers,
        "counts": {
            "active_multi_family_feature_keys": len(items),
            "non_active_source_vocabulary_crossovers": len(non_active_vocab_crossovers),
            "pairwise_comparisons": total_pairs,
            "pair_counts": dict(pair_counts),
            "status_counts": dict(status_counts),
        },
        "items": items,
        "overall_conclusion": "The shared vocabulary is a useful indexing device but is not a defensible common construct bank as currently specified. Some pairs have a narrow observable core; many are adjacent or non-equivalent. Keep source-specific definitions and scoring separate until an independent source specialist reviews this adjudication and the revised items pass chart-blind cognitive testing.",
        "next_gates": [
            "Independent source-specialist review of all 33 feature records and 67 pairwise judgments.",
            "Correct any feature mappings that overstate directness, scope, or polarity; preserve named source alternatives.",
            "Revise the 58-feature candidate bank so adjacent/non-equivalent pairs receive distinct items or are excluded from a given model comparison.",
            "Chart-blind cognitive pretest the 63 v04 question parts only after independent source review and separate study approval.",
            "Freeze source-specific coding rules and reliability criteria before any prospective validation.",
        ],
    }

def main() -> None:
    result = build()
    OUTPUT_PATH.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH.relative_to(ROOT)}")
    print(f"Validated {result['counts']['active_multi_family_feature_keys']} features and {result['counts']['pairwise_comparisons']} pairwise comparisons")

if __name__ == "__main__":
    main()
