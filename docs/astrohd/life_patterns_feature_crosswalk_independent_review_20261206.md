# Independent review of Life Patterns model-feature coverage and two-form design

**Date:** 6 December 2026
**Status:** design audit; no scoring, no participant data, no prospective validation.

## Review scope

Claude Opus independently reviewed the public 83-item Life Patterns v2 question bank and the first-pass 59-feature question crosswalk in an isolated CLI context. The packet contained no participant answers, birth records, charts, ranks, model-fit receipts or private case information. The reviewer was asked to challenge direct-versus-adjacent classifications, cross-loading, source quality, self-report validity and split feasibility.

## Independent verdict

The existing 83-item interview bank is **not ready to serve as a construct-disjoint development/held-out instrument**. The first mapping overstated direct coverage, treated several broad or compound prompts as direct indicators, and left some model features without any adequate question. A detailed answer does not turn an adjacent question into direct evidence.

The v2 participant interview remains useful as a broad, chart-blind development interview. It is not the scoring form for the model-selection experiment.

## Corrections adopted

1. Downgraded reflection, pleasure, selective disclosure, reciprocal support and reliability from direct to adjacent in the existing bank.
2. Kept persuasion capacity direct only through TF1-G05; questions about strategy/use or recalled success are not separate direct capacity indicators.
3. Kept TF1-A0 as one bipolar sociability/solitude indicator. It cannot be counted as two independent measures.
4. Restricted ART to its appreciation subquestion and BELIEF to the practice options; the items are composite and need atomic wording before scoring.
5. Removed life-circumstance items such as household, relationship, vocation, public status, resources and parenting from personality-feature scoring. They may remain optional biography/context.
6. Removed unsupported proxies for anger, confrontation, harshness, trust caution, lavish spending, risk, boasting, faultfinding, modesty, cheerfulness, timidity, projection expectations, unsolicited recognition, status-ladder pursuit, competition winning, noticing needs and mood-dependent social expression.
7. Kept intentional deception outside self-report scoring. It is not a valid self-report target without a separate, ethically obtained independent-evidence design.
8. Added explicit accounting for question-bank items not mapped to the current executable feature registry.
9. Added a source-quality distinction for self-report about other people's behavior: a participant's recollection of praise, requests or uptake is not an independent informant report.
10. Marked the semantic equivalence of shared feature keys between the HD archetype and Western historical source maps as unadjudicated. Identical keys do not prove identical historical constructs.

## Additional measurement cautions

- Several items carry social-desirability or self-presentation risk, including compassion, generosity, reliability, modesty, boasting, harshness and some forms of self-reported influence.
- MYSTERY combines divination with scientific/philosophical investigation. It is not used as a direct indicator for inquiry or discussion in this study; it may prime astrology-related answers.
- S02/S03 and S12/S13 may describe linked episodes. They must not be counted as independent examples merely because they have separate question IDs.
- Respondents may already know their own astrology or Human Design type. Collect prior familiarity in a separate post-interview metadata form, after behavioral answers and coding are sealed; do not reveal or request chart values.
- The current selector includes baseline/control rows. The contextual HD baseline uses a different historical question packet; it must be harmonized or kept outside the primary behavioral comparison. The Western direct-sign baseline is a nonbehavioral control.

## Two validation questions that must remain distinct

**Construct-heldout validation:** select a model using one predeclared set of constructs and evaluate only that frozen selection on different constructs. This tests whether the selected model generalizes to other measured features.

**Item-level replication:** measure the same construct with a second independent indicator. This tests measurement reproducibility, not generalization to a new construct. The current one-item-per-feature candidate design does not provide item-level replication.

**Multi-person validation:** even a successful within-person construct-heldout result does not establish that people generally have person-specific best-fitting models. That requires a fresh independent cohort and a permutation control that repeats the complete model search across all candidate variants.

## Candidate two-form design

A separate researcher-only candidate bank now contains 58 code-feature-targeted question candidates (the intentional-deception feature is excluded from self-report), split into two 29-item forms. The assignment is balanced against the current code-key domains and source-profile usage, not yet against adjudicated equivalent human constructs:

- Western shared source vocabulary: 18/18
- Western Lilly feature subset: 12/12
- HD archetype feature subset: 13/13
- HD-specific feature block: 11/11
- Western rational domain: 7/8
- Western sensory/affective domain: 11/10
- Each Ptolemy and Lilly source profile has at least two features in each form.

This is a **mathematical feature-key coverage-balanced candidate**, not a construct-independent, frozen or validated split. Its prompts are new wording and have not undergone cognitive pretesting. Related-construct clusters cross forms and require review; if cognitive pretesting shows material cross-loading, move the whole cluster to one form or exclude it from the primary held-out analysis. Related-construct clusters are recorded as cross-loading risks; they are not automatically treated as identical constructs. Each feature is assigned to one form only, and any response that substantively supplies evidence for a feature in the other form must be marked contaminated rather than scored twice.

The candidate forms are not participant-facing and must not be attached to participant chats.

## Remaining gates before any prospective cohort

1. Independently adjudicate whether the HD-archetype and Western source traditions genuinely support the same human construct for each shared feature.
2. Review and cognitively pretest every candidate prompt with chart-blind participants; revise or remove leading, double-barrelled, culturally ambiguous or socially desirable items.
3. Freeze a source-specific coding manual for positive, negative, mixed, unknown, no-opportunity and refusal responses. Preserve opportunity denominators and reference periods.
4. Test the partition against full-grid HD coverage under both feature masks. Report per-candidate known-feature counts and matched-feature sensitivity; do not hide arms that become unscorable.
5. Implement partition-masked scorers that preserve model IDs, fixed denominators, tie tolerance and abstention policy. The current selector does not yet consume these forms.
6. Freeze one model (or all exact co-winners) per family on development evidence. The held-out evaluator must test only that frozen selection; it must not rerun the model search on held-out evidence.
7. Keep baseline controls distinct and predeclare the full-search permutation test for the multi-person cohort.

## Privacy and status

No participant answers, birth records, charts, individual ranks or private model-fit receipts were used in this review or added to the public repository. The question bank and two-form design are development candidates only. No new model scores or claims of predictive validity are made.

## Extension: Ptolemy/Lilly/HD source-key equivalence

The shared-key issue is not limited to HD versus Western. The candidate selector also uses Lilly CVIII profiles keyed to the Ptolemy-derived feature vocabulary. A separate [three-family semantic-equivalence register](../../tools/astrohd/reference/research/life_patterns_source_feature_semantic_equivalence_audit_v02.json) now lists every key used by Ptolemy III.13, Lilly CVIII and/or the HD archetype map. Every cross-family overlap remains explicitly **unadjudicated**. Until the exact source clauses, translations, positive/negative direction, conditions and context are compared, do not treat these identifiers as one common human construct or pool their evidence.
