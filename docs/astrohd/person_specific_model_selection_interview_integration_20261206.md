# Comprehensive Life Patterns Interview and Person-Specific Model Selection

**Date:** 6 December 2026
**Status:** design draft; no new scoring or model-library expansion
**Canonical repository:** u-dont-existDOTcom/astro-research

## Independent conception and objective

The current problem has two related but distinct outcomes:

1. **Behavioral-model fit:** determine whether an interpretation from a shared, predeclared astrology model library places a participant's independently reported birth chart unusually high in a fixed candidate birth-time grid, and whether a model selected on one part of the participant's evidence generalizes to evidence not used for selection.
2. **Birth-time precision:** use independently dated life events and a separately specified timing method to evaluate candidate birth times, while preserving the provenance and uncertainty of the reported birth record.

Do not collapse these into one score. A model that fits a behavioral profile does not verify a birth record. A timing technique that fits dated events does not independently validate a personality model.

The participant-facing interview must remain neutral and blind to birth data, charts, model names, candidate ranks and expected directions. Model selection occurs only after the source record is frozen and in a separate researcher workflow.

## Current authority and preserved results

The 5 December person-specific top-model hypothesis is distinct from universal model superiority. The question is whether different people may have different best-fitting interpretations in a common, frozen library.

The current public method defines:
- **unique #1 for a model:** the reported chart is the sole timestamp at the maximum; rank counts have higher = 0 and tied = 1, because the tie count includes the reference itself;
- **co-top:** no timestamp scores strictly higher, but the top set contains more than the reference;
- **not top:** at least one other timestamp scores strictly higher.

Keep two different uniqueness questions separate:
- **Chart-position uniqueness within one model:** the reported birth instant is the only top-ranked candidate under that model (higher = 0, tied = 1).
- **Model-selection uniqueness for one person:** exactly one eligible model variant wins the predeclared development selection rule. Several different models may each put the reported birth instant uniquely first; that is not a unique winning model. Conversely, one model may win the development selector while the chart position remains tied. Report both axes and all co-winners.

Always report the complete top tie-set size and its distribution. A broad tie plateau is not a discriminating match. Correlated model variants are not independent votes, and the fraction of variants that fit is not a probability.

The existing development selector chooses among eligible fixed point-score models by minimizing higher + tied counts first, then minimizing strictly higher counts. Preserve all exact co-winners. A deterministic lexical order may identify a display primary, but must not erase co-winners or imply a unique scientific winner. Do not introduce new weights.

The existing person-specific selector is narrower than the broader research programme: it currently enumerates 121 HD and 1,153 Western fixed point-score arms. The public repository also contains exploratory BaZi/Zi Wei and Vedic/Saravali observable maps and full-grid comparisons, but these are **not yet integrated into the shared person-specific selector**. Gene Keys and Maya do not currently have executable behavioral scorers in this pipeline. Do not describe the current selector as a complete cross-system model contest. Many observable maps feeding current candidates are explicitly post-exposure generic source hypotheses, not validated trait predictions. For new participants they can be tested prospectively only after their item mappings and scoring rules are frozen before responses; this does not retroactively make prior cases blind. Do not expand the library to rescue a disappointing result. The 25 November fixed-model transfer failure remains a result to preserve, not a reason to choose a transfer-favorable replacement. The 5 December audit read existing full-grid rank receipts only; it did not recompute scores or validate the hypothesis across people.

## Interview architecture

The participant-facing file is:

- [Life Patterns — Comprehensive Chart-Blind Chat Interview v2](life_patterns_comprehensive_participant_chat_v2.md)
- [Machine-readable comprehensive question bank v2](../../tools/astrohd/reference/research/life_patterns_comprehensive_question_bank_v02.json)

A broader coverage audit is recorded in [the 53-domain cross-system model-readiness crosswalk](../../tools/astrohd/reference/research/life_patterns_cross_system_model_readiness_crosswalk_v02.json), alongside the earlier [22-construct HD-specific crosswalk](../../tools/astrohd/reference/research/life_patterns_interview_observable_construct_crosswalk_v01.json). The model-feature-specific audit is now in [the adjudicated 59-feature question crosswalk](../../tools/astrohd/reference/research/life_patterns_model_feature_question_crosswalk_v02.json), with its [independent review and decisions](life_patterns_feature_crosswalk_independent_review_20261206.md). A separate [58-item candidate bank](../../tools/astrohd/reference/research/life_patterns_model_feature_candidate_items_v02.json) and [29/29 two-form split candidate](../../tools/astrohd/reference/research/life_patterns_two_form_split_candidate_v02.json) are researcher-only and not participant-ready. Direct, partial, adjacent, absent and outside-scope distinctions remain separate. These are measurement-coverage diagnostics and unvalidated item candidates, not scoring or validation results.

It contains:
1. **25 tendency-first core questions** — one at a time, no quota.
2. **20 supplemental development prompts** — newly drafted items for unresolved distinctions; not validated and not automatically held-out.
3. **23 participant-selected optional life topics** — inherited from the existing V3 candidate, with no more than five new topics per session and refusal allowed.
4. **Eight Experience & Meaning questions** — separate opt-in, unscored subjective-experience module.
5. **Seven conditional microprobes** — no more than two per session, only when an actual answer establishes the antecedent.
6. **Separate life-event chronology** — optional approximate dates/age ranges and source provenance; not automatically behavioral evidence.

The instrument is explicitly development-only. The 20 supplemental prompts are new candidate wording; they are not represented as a recovered or validated copy of a prior case-directed follow-up packet.

### Evidence roles

Keep separate:
- usual-pattern self-report;
- hypothetical response;
- remembered or actual event;
- exception/counterexample;
- context/boundary statement;
- sampled opportunity-level observation;
- opinion or value statement;
- participant interpretation;
- interviewer/coder inference;
- life-event chronology and date-source provenance;
- process feedback about the questions.

Specificity is not independence. A self-selected confirming example may clarify context, sequence or meaning, but it does not independently establish a recurrence rate. Preserve quantifiers, opportunity denominators, conditions and exceptions. Do not require a fixed number of anecdotes.

### Existing optional modules remain separate

Do not silently fold these into the new primary instrument or treat them as held-out validation:
- Shared Life Topics v3: optional, separately consented and unscored; its current session cap is five base topics and two conditional probes.
- Experience & Meaning v2: optional, separately consented and unscored.
- CF003 three-question module: development/secondary candidate, not the primary score and not a complete validated ten-construct target.

A module's existence does not establish that it is suitable for the current model-selection endpoint. Reuse requires a source-bound construct crosswalk and explicit versioning.

## Person-specific model selection: development versus held-out test

### Feature-specific split rejected; temporal/method holdout proposed

The existing 83-item chat bank is not a construct-disjoint scoring instrument. An independent review of the 59-key feature mapping downgraded several first-pass direct mappings, identified compound items and source-quality problems, and confirmed that the existing interview is not split-ready.

A separate researcher-only v03 bank contains 58 feature-targeted question candidates (deception excluded from self-report). Its exact 29/29 partition preserves ten first-pass related-construct components and has at least two keys from each Western source profile in each form. That mathematical property does **not** establish construct independence. A second isolated review found that 54 of the 58 items need material revision or splitting, three need minor edits, and eloquence should not be scored from self-report alone. It also identified 46 plausible cross-form overlap links; when combined with the first-pass cluster edges, all 58 candidate features form one connected semantic-leakage component. This graph is a conservative qualitative warning, not evidence that all 58 behaviors are one latent trait.

The second review also found that the forms segregate content domains, Form B has only one HD-specific relationship item, and several items measure self-image rather than behavior. The 29/29 split is therefore **rejected for construct-heldout validation** and must not be used with participants. Retain it only as a historical researcher-only code-key partition candidate. The [v03 item bank](../../tools/astrohd/reference/research/life_patterns_model_feature_candidate_items_v03.json), [split record](../../tools/astrohd/reference/research/life_patterns_two_form_split_candidate_v03.json), [independent item review](life_patterns_candidate_items_independent_review_20261206.md), [semantic-equivalence audit](../../tools/astrohd/reference/research/life_patterns_source_feature_semantic_equivalence_audit_v03.json), [construct-overlap audit](../../tools/astrohd/reference/research/life_patterns_construct_overlap_audit_v01.json) and [catalogue-level model-key coverage](../../tools/astrohd/reference/research/life_patterns_candidate_model_key_coverage_v02.json) preserve the findings.

The source-key counts are reconciled: the Ptolemy-derived vocabulary has 37 keys; current Ptolemy profile rows use 36 including deception (35 excluding it); Lilly profile rows use 25 including deception (24 excluding it). Aspiration is in the Ptolemy-derived vocabulary and HD archetype map but is not used by a current Ptolemy profile. The 58 self-report candidates are 36 shared-vocabulary keys plus 22 HD-specific keys; deception is excluded.

The catalogue-level coverage audit checks 120 HD behavioral score variants (40 archetype and 80 HD-specific/combined). Eight have fewer than two static feature keys on one form; none has zero, but Form B has only one HD-specific relationship feature. This is an upper bound from all catalogue carrier rows, not a full 3,506,400-row chart-grid calculation. Western profile coverage also has only two keys at its thinnest. Do not use the provisional two-key floor as a psychometric reliability threshold.

**Replacement design:** do not force a construct-heldout split across broad personality-like behaviors. Use temporal and measurement-method holdout instead. Select the model using a frozen baseline assessment, freeze the selected model and feature-level predictions, then test those predictions against later prospective diary/EMA behavior and separately consented informant or observed-task evidence. Keep interviewers and coders blind to birth data and selected model. Evaluate the actual chart assignment against a shuffled-chart null that repeats the complete search over all eligible variants, plus a non-astrological baseline. Validate the population claim on a fresh cohort. The detailed [prospective validation protocol](person_specific_model_selection_prospective_validation_protocol_v01.md) is a design proposal only; it is not preregistered and does not authorize recruitment.

### Distinct validation questions

- **Code-key holdout:** can protect coders and analysts from model labels; it does not establish construct independence.
- **Construct-heldout validation:** requires a defensible evidence basis that the held-out constructs are not merely alternate wordings or cross-loaded aspects of the development constructs. The present 58-feature graph does not support this claim.
- **Item-level replication:** uses alternative indicators of the same construct and tests wording/measurement reproducibility; the present one-item-per-feature bank does not provide this.
- **Temporal/method holdout:** tests a frozen baseline-selected model against later observations and independent evidence sources. This is the preferred next design, while acknowledging that the underlying behavior domains remain related.
- **Fresh-participant validation:** tests generalization to people not used for item development, model selection or protocol tuning. This is necessary for a population-level claim that people have person-specific best models.

A top-ranked model always exists in a finite library unless every candidate ties. The meaningful hypotheses are whether the winner is unique and stable, has adequate absolute fit, is person-specific beyond shuffled-chart assignment, and predicts new behavior beyond non-astrological baselines. A #1 rank alone is not evidence of any of those properties.

### Required sequence

1. **Freeze the candidate model library.** Use the existing declared library and calculation assumptions. Record exact model identities, scoring definitions, birth-grid denominator, tie tolerance, abstention policy and software/source versions. No candidate may be added because a known person's result is disappointing.
2. **Freeze the neutral item-to-construct crosswalk.** Map each question to the observable constructs it can legitimately elicit. Record direct versus proxy status, limits, required antecedents and non-equivalences. A model prediction cannot select, phrase or admit a participant question.
3. **Create matched development and held-out forms.** Stratify the split across the shared observable construct families so that every candidate model to be tested has admissible coverage in both portions. Use distinct prompts or contexts for the same intended construct where possible. Do not split solely by question count.
4. **Keep the split researcher-side.** The participant and interviewer see only the neutral interview. Do not expose model names, model-to-construct mappings, chart information, score directions or development/held-out labels. The participant-facing chat does not score or select models.
5. **Collect and freeze the development source.** Preserve exact questions, answers, conditions, exceptions, corrections, skips and provenance. Do not reveal the birth chart to the interviewer or behavioral coder.
6. **Select the model using development evidence only.** Apply the existing tie-aware selector to the fixed model library and independently sourced birth input. Preserve every co-winner and the full candidate rank distribution. If the selector cannot distinguish models, report no discriminating selection.
7. **Freeze the selected model receipt.** Record model identity, all co-winners, rank counts, tie-set size, development source/version hashes, birth-source quality stratum and calculation assumptions in the private evidence store.
8. **Evaluate the frozen selection on held-out evidence.** Apply the same selected model without changing its mapping, weights or rules. Recompute the full candidate-grid ranking from the held-out construct evidence. Do not select a replacement using the held-out result.
9. **Report the outcome honestly.** Unique #1, co-top, or not top; full tie-set size; model identity stability; evidence coverage; source uncertainty; coding sensitivity; and any abstentions. If held-out evidence is insufficient, report incomplete/indeterminate, not a low score or a win.

### Leakage controls

- The interviewer never sees the participant's birth data or chart.
- The behavioral coder never sees model identities, candidate chart ranks or expected directions.
- The researcher selecting the model sees only the development evidence and the independently sourced birth input required for the rank calculation.
- The held-out evaluator receives the frozen selected model and held-out evidence, but not permission to change the model.
- A held-out construct already substantively answered in the development interview is marked as overlapping/contaminated for that construct. This applies across TF1, the 20 supplemental prompts, optional topics, Experience & Meaning and microprobes; the same construct cannot become independent merely because it appears under a different question ID. Do not count the same statement twice or silently treat it as independent evidence.
- Follow-ups inherit the partition of the question that triggered them. Do not use a development answer to decide which held-out construct to probe.
- Prefer a separate held-out interview context or interviewer that has no access to the development transcript. The participant may remember their earlier answers; record this as a limitation rather than claiming perfect independence.
- The former two-form candidate is rejected for construct-heldout use and is not to be used with participants. Any revised instrument must be cognitively pretested and its response-coding manual frozen before use. The preferred next design is a temporally later, method-separated assessment; the selected model and predictions must be frozen before prospective data collection.
- After baseline behavioral coding is sealed, collect prior astrology/Human Design familiarity as separate metadata. Do not ask for birth/chart values or expose model mappings.

### Model-library selection and multiplicity

For each participant and each declared model family:
- compute every candidate model on the same declared chart grid and denominator;
- rank the independently reported chart under each model;
- select on development evidence by the predeclared tie-aware rule: minimize higher + tied, then higher;
- preserve all exact co-winners;
- report unique/co-top/not-top status and tie-set size for each selected model.

A full cross-system claim is not currently executable. The existing selector includes only 121 HD and 1,153 Western fixed arms. Chinese (BaZi/Zi Wei) and Vedic/Saravali have exploratory source maps and comparison artifacts but no shared person-specific selector adapter. Gene Keys and Maya do not have an executable behavioral scorer in this pipeline. Until those systems have source-qualified adapters, comparable construct coverage, a common denominator and independent tests, report them as separate research tracks rather than candidates in the same model-selection contest.

For a multi-person test:
- use independent participants whose answers did not determine the candidate library or question mappings;
- apply the identical selection process to every participant;
- report how often the selected model differs across people and how often a model is unique, co-top or not top;
- use a predeclared permutation control that reassigns birth records across participants within birth-source-quality strata and repeats the **entire search over the full model library** for every permutation;
- compare the observed selection and held-out success rates and tie sizes with that null distribution.

Do not compare the observed result with a null that tests only the final selected model while ignoring the preceding search across many variants.

## Birth-data provenance and time precision

Birth data belongs in a separate trusted researcher intake, not in the participant interview chat or its source export. This interview cannot discover a person's date of birth or exact birth time by itself. The current chart-ranking experiment is conditional on a separately supplied birth date, location and birth-time input/range; the current public grid is a finite 15-minute sampled century at a declared research location, not a universal all-location birth-time search. If the date itself is unknown, a separate evidence-led birth-record recovery problem must be solved first. Birth-time rectification using dated life events is a separate protocol and must not be blended into the behavior-model score.

For each input preserve:
- source type (official record, contemporaneous family record, family recollection, personal report, other);
- exactness/precision (exact minute, rounded time, approximate range, date only, unknown);
- timezone and location provenance;
- competing records and their source lineage;
- participant corrections and superseded inputs.

Never choose between conflicting birth records by which one produces a better chart fit. A reported time interval remains an interval; do not turn it into an exact minute. The model-selection result is conditional on the birth input and its source quality.

## Life-event chronology is a separate timing stream

The participant chronology may help a future time-rectification study, but it is not automatically part of behavioral model selection.

If dated events are used for timing predictions:
- freeze the timing method, event-theme definitions, time windows and scoring before examining the event outcomes;
- distinguish exact documented dates from approximate memory and age ranges;
- use held-out events for validation;
- do not use the same event both to choose a timing method and to validate it;
- do not let a behavior-model fit choose a birth date/time or vice versa.

## Research-before-reinvention and measurement basis

The design deliberately reuses existing project instruments and established measurement methods rather than inventing another stand-alone questionnaire architecture. A separate [prior-work scan](life_patterns_interview_prior_work_scan_20261206.md) records the evidence and disposition.

Key methodological implications:
- Experience-sampling and idiographic personality research show that stable person-level distributions can coexist with substantial within-person variation. The interview therefore records conditions, opportunity and exceptions instead of forcing one context-free trait label. Retrospective chat is still not equivalent to real-time EMA.
- Cognitive interviewing should be used in a separate pretest to learn what participants think each item means and how they retrieve an answer. Interviewer probes used for cognitive testing are not behavioral evidence and should not be mixed into the final scored source.
- Content-validity review should test relevance, comprehensiveness, comprehensibility, response options and recall periods. A domain appearing in a crosswalk does not prove the question measures it.
- Self-report, a participant's recollection of what another person said, independent informant ratings and observed behavior are separate evidence channels. Do not upgrade one into another.
- Model selection must be repeated inside each development/validation split. Reusing the same evidence to choose a model and estimate its performance produces selection optimism.

## Current instrument and study status

- The 25-question tendency-first core is the starting point, not a sufficient claim of exact birth-time recovery.
- The 20 supplemental prompts in the participant file are newly authored development candidates; they have not been validated or assigned to a held-out block.
- The 58-item v03 model-feature bank and its 29/29 split were reviewed and rejected for construct-heldout validation; 54 items need material revision or splitting. They are researcher-only artifacts, not participant-ready, and have no frozen coding rubric. The preferred next validation design is temporal/method holdout, not the current construct split.
- The life-event chronology is separate and optional.
- Shared Life Topics v3, Experience & Meaning v2 and CF003 retain their existing separate status.
- The previously prepared case-directed follow-up is not a universal instrument and is not a clean held-out block, because it was designed after reviewing that case's evidence.
- The current transfer respondent's existing neutral follow-up must be answered and adjudicated before the already frozen model library is applied to that case. That two-case work remains development, not independent validation.
- No new scores, model library expansion, private record publication or prospective validation claim is made by this design document.

## Next research actions

1. Revise the 58 candidate prompts using the independent item review: state the reference period in the question, record opportunity denominators, use behavior-first closed scales before narrative probes, split compound constructs, and remove leading assumptions.
2. Separate self-report, participant-recalled comments, independent informant reports, observed tasks and diary/EMA records. Do not treat recalled comments as independent corroboration.
3. Run chart-blind cognitive interviews across the intended language/cultural versions; then run a chart-blind feasibility pilot to estimate burden, missingness, floor/ceiling effects, test–retest behavior, inter-rater agreement and cross-feature correlations.
4. Keep cross-family source semantics unadjudicated until the exact Ptolemy/Lilly source clauses and modern HD operational mappings have been compared. Shared keys are not proof of shared historical constructs.
5. Freeze the model registry, eligibility, scoring, tie/abstention rules and absolute-fit threshold. Keep the HD contextual/structural baseline and Western direct-sign control separate from behavioral feature models.
6. Implement the temporal/method holdout protocol: select on baseline evidence, freeze the selected model and predictions, then evaluate only on later diary/EMA and independent evidence. Do not refit or reselect on prospective data.
7. Preregister the complete-search shuffled-chart null, a non-astrological baseline and the primary prospective metrics. Every permutation must repeat the full model search.
8. Estimate confirmatory sample size by simulation from chart-blind pilot estimates; only then recruit a fresh independent cohort. No recruitment is authorized by this design proposal.

## Privacy

This public method document contains no participant answers, personal birth records, chart scores, individual model tags or private receipt paths. All person-specific source records, birth inputs, model-selection receipts and private analyses remain in the authorized private evidence store.


## Provisional source-semantic adjudication v01 — 6 December 2026

A first source-by-source adjudication now covers 33 feature keys used by more than one active model family and all 67 pairwise family comparisons. The classifications are provisional and not independently reviewed: 15 pairs share an observable core, 21 are narrower overlaps, 25 are adjacent but distinct, and six are non-equivalent. None authorizes cross-family score pooling.

The strongest false bridges identified are interpersonal faultfinding versus impersonal error correction, ordinary talkativeness versus narrative storytelling, and generalized suspicion versus reputation-related caution. The audit also records that 17 Ptolemy keys appear in both dignified and opposite profile sets across different mixtures, and seven Lilly keys appear in both strong and weak sets. These are source-condition facts, not proof of simultaneous traits or a universal polarity.

The machine-readable adjudication is [v01](../../tools/astrohd/reference/research/life_patterns_source_feature_semantic_adjudication_v01.json), with its [source review](life_patterns_source_feature_semantic_adjudication_20261206.md), [builder](../../tools/astrohd/scripts/build_life_patterns_source_feature_semantic_adjudication_v01.py), and [tests](../../tools/astrohd/tests/unit/test_life_patterns_source_feature_semantic_adjudication_v01.py). Aspiration is recorded separately because it exists in the Ptolemy-derived vocabulary but is not used by a current Ptolemy III.13 profile row.

The v04 item bank remains researcher-only, and its source semantics remain pending independent review. No scoring, participant administration, or recruitment is authorized by this adjudication.
