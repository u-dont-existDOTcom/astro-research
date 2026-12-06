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

Always report the complete top tie-set size and its distribution. A broad tie plateau is not a discriminating match. Correlated model variants are not independent votes, and the fraction of variants that fit is not a probability.

The existing development selector chooses among eligible fixed point-score models by minimizing higher + tied counts first, then minimizing strictly higher counts. Preserve all exact co-winners. A deterministic lexical order may identify a display primary, but must not erase co-winners or imply a unique scientific winner. Do not introduce new weights.

The existing library is finite, not exhaustive: the current audit covers 121 HD and 1,153 Western candidate arms. Many observable maps feeding these candidates are explicitly post-exposure generic source hypotheses, not validated trait predictions. For new participants they can be tested prospectively only after their item mappings and scoring rules are frozen before responses; their current status is not empirical validation. Do not expand the library to rescue a disappointing result. The 25 November fixed-model transfer failure remains a result to preserve, not a reason to choose a transfer-favorable replacement. The 5 December audit read existing full-grid rank receipts only; it did not recompute scores or validate the hypothesis across people.

## Interview architecture

The participant-facing file is:

- [Life Patterns — Comprehensive Chart-Blind Chat Interview](life_patterns_comprehensive_participant_chat_v1.md)

A first, limited crosswalk is recorded in [the preliminary 22-construct interview crosswalk](../../tools/astrohd/reference/research/life_patterns_interview_observable_construct_crosswalk_v01.json). It maps only the HD-specific observable block, not the full Western, Vedic, Chinese, Gene Keys or other candidate-model library. Of those 22 constructs, the current question set has 2 direct-but-limited matches, 19 partial/adjacent matches and 1 uncovered construct. This is a coverage diagnostic, not a scoring map or validation result.

It contains:
1. **25 tendency-first core questions** — a menu, not a quota.
2. **20 supplemental development prompts** — newly drafted candidate items addressing previously identified coverage gaps; ask only when the distinction remains unresolved.
3. **Separate life-event chronology** — approximate dates/age ranges, date-source type, confidence and alternative timing. This is a distinct source stream, not automatically behavioral evidence.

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
- A held-out construct already substantively answered in the development interview is marked as overlapping/contaminated for that construct. Do not count the same statement twice or silently treat it as independent evidence.
- Follow-ups inherit the partition of the question that triggered them. Do not use a development answer to decide which held-out construct to probe.
- Prefer a separate held-out interview context or interviewer that has no access to the development transcript. The participant may remember their earlier answers; record this as a limitation rather than claiming perfect independence.

### Model-library selection and multiplicity

For each participant and each declared model family:
- compute every candidate model on the same declared chart grid and denominator;
- rank the independently reported chart under each model;
- select on development evidence by the predeclared tie-aware rule: minimize higher + tied, then higher;
- preserve all exact co-winners;
- report unique/co-top/not-top status and tie-set size for each selected model.

For a multi-person test:
- use independent participants whose answers did not determine the candidate library or question mappings;
- apply the identical selection process to every participant;
- report how often the selected model differs across people and how often a model is unique, co-top or not top;
- use a predeclared permutation control that reassigns birth records across participants within birth-source-quality strata and repeats the **entire search over the full model library** for every permutation;
- compare the observed selection and held-out success rates and tie sizes with that null distribution.

Do not compare the observed result with a null that tests only the final selected model while ignoring the preceding search across many variants.

## Birth-data provenance and time precision

Birth data belongs in a separate trusted researcher intake, not in the participant interview chat or its source export.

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

## Current instrument and study status

- The 25-question tendency-first core is the starting point, not a sufficient claim of exact birth-time recovery.
- The 20 supplemental prompts in the participant file are newly authored development candidates; they have not been validated or assigned to a held-out block.
- The life-event chronology is separate and optional.
- Shared Life Topics v3, Experience & Meaning v2 and CF003 retain their existing separate status.
- The previously prepared case-directed follow-up is not a universal instrument and is not a clean held-out block, because it was designed after reviewing that case's evidence.
- The current transfer respondent's existing neutral follow-up must be answered and adjudicated before the already frozen model library is applied to that case. That two-case work remains development, not independent validation.
- No new scores, model library expansion, private record publication or prospective validation claim is made by this design document.

## Next research actions

1. Extend the preliminary HD-specific crosswalk across the full candidate model library, including Western and other source families, while preserving direct, partial and absent distinctions.
2. Identify constructs that have no adequate neutral question and design matched, independent prompts before any new cohort begins.
3. Create a researcher-only item manifest that assigns development/held-out roles; do not place those labels in the participant file.
4. Audit the split for coverage, overlap, construct balance, source independence and participant burden.
5. Run synthetic tests for tie-aware selection, co-winners, large tie plateaus, missing coverage, overlapping evidence, source-quality strata and full-search permutation.
6. Only then freeze the prospective instrument and begin a new independent cohort.

## Privacy

This public method document contains no participant answers, personal birth records, chart scores, individual model tags or private receipt paths. All person-specific source records, birth inputs, model-selection receipts and private analyses remain in the authorized private evidence store.
