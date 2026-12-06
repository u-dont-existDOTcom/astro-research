# Person-specific model selection: prospective validation protocol

**Date:** 6 December 2026
**Status:** design proposal; not preregistered, not approved for participant recruitment, and not a validation result.

## 1. Decision from the current instrument audit

The proposed 29/29 feature-key split is rejected as a construct-heldout design. The independent review of the 58 candidate items found 46 plausible cross-form links. When those links are combined with the first-pass related-construct groups, all 58 features form one connected semantic-leakage component. The forms also segregate multiple content domains, and eight of 120 HD behavioral score arms have fewer than two static feature keys in one form. See:

- [Independent review of the 58 candidate items](life_patterns_candidate_items_independent_review_20261206.md)
- [Construct-overlap audit](../../tools/astrohd/reference/research/life_patterns_construct_overlap_audit_v01.json)
- [Static model-key coverage audit](../../tools/astrohd/reference/research/life_patterns_candidate_model_key_coverage_v02.json)

The split is retained only as a historical researcher-only code-key partition. It must not be described as construct-heldout validation or used with participants.

The replacement design is a **temporal and measurement-method holdout**: select a model using a frozen baseline assessment, then evaluate that already-selected model against later, independently coded behavior and, where appropriate, independent informant or observed-task evidence. This tests prediction beyond the retrospective interview without pretending that correlated personality constructs are independent.

## 2. What the hypothesis actually requires

These are separate claims and must not be collapsed:

1. **A top-ranked candidate exists.** In any finite model library, some candidate will rank first unless all scores tie. This fact alone is not evidence.
2. **The winner is unique and stable.** The top score must exceed the second-place score by a predeclared margin, survive plausible coding uncertainty and measurement resampling, and not depend on arbitrary tie-breaking.
3. **The winner is person-specific.** The winning candidate should vary across people more than expected under a null that randomly reassigns charts to people.
4. **The person's actual chart carries information.** The actual chart's selected model must outperform shuffled-chart assignments and non-astrological baselines after the full search over all eligible variants is repeated.
5. **The selected model predicts new behavior.** A model selected from baseline data must predict behavior observed later, without reselecting or tuning the model on that later evidence.
6. **Absolute fit is adequate.** Being the best among 1,274 candidates does not mean that any candidate fits well. A minimum absolute-fit or calibration criterion must be set before the confirmatory study.

A claim that everyone has a unique best-fitting model is supported only if these separate tests succeed. A relative rank of #1 is not enough.

## 3. Study phases

### Phase A — Source and model-library freeze

- Freeze the exact eligible model registry, source versions, candidate grid, feature definitions, positive/negative direction, carrier rules, exclusions, and all scoring code.
- Keep Western fixed Ptolemy, conditioned Ptolemy, Lilly, HD archetype and HD-specific families identifiable. Do not silently pool source families under a shared feature key whose semantics remain unadjudicated.
- Keep the HD contextual/structural baseline separate until its older question packet is harmonized. Keep the Western direct-sign baseline as a nonbehavioral control, not as a personality model.
- Publish the exact model count and eligible/ineligible arms. The current registry contains 121 HD rows and 1,153 Western rows, including baseline/control rows; it is not correct to describe all rows as equally eligible behavioral hypotheses.
- Freeze tie tolerance, minimum coverage, abstention, absolute-fit threshold, missing-data handling and the definition of a unique winner.

### Phase B — Measurement development (chart-blind)

- Revise the 58 feature items using the independent review. Add explicit reference periods and opportunity denominators; split compound questions; do not infer traits from biography or circumstances.
- Use distinct evidence-source classes: self-report, participant-recalled comments, independent informant report, observed task, diary/EMA and records. A participant recalling what someone said is not an independent informant report.
- For features that concern how other people perceive or respond to the participant, use a separately consented informant or blind observer where feasible. If that is not feasible, relabel the feature as self-perceived or leave it unscored.
- Use a standardized explanation task with blind raters for eloquence/communication performance rather than treating self-rated confidence as eloquence. Use independent group-member reports for uptake of verbal guidance where feasible.
- Conduct cognitive interviews in every language version. A translated item is not presumed equivalent until separately pretested.
- Freeze a coding manual for positive, negative, mixed, unknown, no-opportunity and refusal. Preserve opportunity denominators; zero behavior and no opportunity are different.
- Run a chart-blind pilot to estimate comprehension, burden, missingness, test–retest behavior, inter-rater agreement, response distributions, floor/ceiling effects and cross-feature correlations. Use the pilot to choose the diary schedule and calculate the confirmatory sample size; do not invent a sample size before those quantities are available.

### Phase C — Baseline model selection

For each confirmatory participant:

1. Collect the full frozen baseline feature battery before revealing any chart or model information.
2. Collect self-report and the predeclared independent evidence sources. Keep them separately identified.
3. Blind coders to birth data, chart, model family, expected direction and model ranks.
4. Apply the frozen scoring rules to the complete baseline profile and run the entire eligible model search once.
5. Record all top candidates within the tie tolerance, the top-to-second-place gap, absolute fit, matched-feature counts, missingness and source-quality strata.
6. If no candidate passes the predeclared absolute-fit and coverage criteria, record “no adequate winner.” Do not force a best model.
7. Freeze the selected model ID(s) and its feature-level behavioral predictions before the prospective period begins. Do not reveal them to the participant, informants or diary coders.

### Phase D — Temporal and method holdout

- Collect later behavior using a separately consented prospective diary or ecological momentary assessment (EMA) period. The schedule should be chosen in the chart-blind feasibility pilot according to behavior frequency and burden; a short multi-week pilot can establish feasibility, but rare behaviors may require longer observation or event-contingent logging.
- Prefer brief reports close to the event or moment over a single end-of-study retrospective summary. Record context, opportunity, behavior, intensity and whether the event was independently observed.
- Use a mixture of scheduled momentary prompts and event-contingent entries only where the pilot shows they are feasible. Do not imply that one retrospective chat interview is EMA.
- For high-observability/evaluative features, collect a separately consented informant or observer report. Informants must not see the participant's chart, selected model or predicted profile.
- Where practical, use standardized behavioral tasks with raters blind to chart and model results.
- Blindly code all prospective records using the frozen codebook. The prospective evaluator receives only the frozen selected model ID(s) and the prediction vector, not the development ranking of all variants.
- Evaluate only the frozen baseline-selected model(s). Do not rerun the model search on the prospective data.

This is a temporal/method replication of the same broad behavioral features, not construct-heldout validation and not item-level replication. Its advantage is that the prediction is tested on later observations and independent methods rather than the same retrospective answers used to select the model.

### Phase E — Independent cohort and person-specificity test

- Use a fresh confirmatory cohort not used to revise items, tune model mappings, select score weights or decide exclusions.
- Pre-register the analysis before any confirmatory chart is joined to the behavioral data.
- For each participant, evaluate whether their actual chart-selected model predicts prospective behavior better than the relevant controls.
- Across participants, test whether winners are more person-specific than expected by chance. Report the distribution of winning model families and model IDs; do not infer person-specificity merely because each participant has some top-ranked candidate.
- Use a non-astrological baseline based on baseline behavioral data and context to predict prospective behavior. The astrology/HD model must add predictive value beyond this baseline.

## 4. Null models and multiplicity

The current search spans many correlated model variants. Every permutation must repeat the **entire** selection procedure, not merely score the final selected model.

### Primary shuffled-chart null

- Keep each participant's baseline and prospective behavior together.
- Shuffle birth-chart assignments across participants using a predeclared exchangeability scheme; preserve the within-person diary sequence and any strata needed for valid exchangeability.
- For every permutation, rerun the complete search across all eligible model variants, apply the same tie and abstention rules, freeze the selected model, and evaluate it on the prospective records.
- Compare the observed statistic with the distribution of best-of-library results under shuffled chart assignments. This controls the advantage gained by searching a large model library.
- Do not independently shuffle each diary time point; that would destroy within-person dependence and answer a different question.

### Additional controls

- **Non-astrological baseline:** predict future behavior from baseline behavior and context without birth-chart variables.
- **Population/base-rate baseline:** predict the cohort's average behavior or the feature base rate.
- **Model-family controls:** report performance separately for Western fixed Ptolemy, conditioned Ptolemy, Lilly, HD archetype and HD-specific families.
- **Sensitivity:** report results with and without low-coverage arms, alternative but predeclared source-quality strata, and plausible coding uncertainty. Do not choose the preferred sensitivity analysis after seeing the result.

## 5. Primary outcomes

Pre-register a small number of primary outcomes. Candidate measures include:

- Prospective predictive agreement between the frozen selected model's directional predictions and independently coded future behavior.
- Incremental predictive performance over the non-astrological baseline.
- Difference from the full-search shuffled-chart null.
- Proportion of participants with a unique, stable, adequately fitting winner, versus ties, unstable winners and no adequate winner.

Secondary outcomes can include winner stability under bootstrap resampling of baseline evidence, agreement between self-report and informant/observer sources, and within-person situation–behavior contingencies. Keep these secondary unless the study is powered and preregistered for them.

## 6. Sample size and feasibility

No confirmatory sample size is specified yet. It must be determined by simulation using pilot estimates of:

- between-person and within-person variance;
- frequency and opportunity rates for each behavior;
- missingness and participant burden;
- inter-rater and self–informant agreement;
- model score distributions, tie frequency and the full-search multiplicity;
- the smallest incremental predictive effect considered meaningful.

A single-person or two-person pilot can test wording, burden, coding and technical feasibility. It cannot establish the population claim that each person has a unique best model.

## 7. Privacy and publication boundary

- Birth records, interview transcripts, informant identities, diary entries, individual model rankings and participant-level fit receipts remain private research evidence.
- The public repository may contain the protocol, item definitions, code, synthetic data, aggregate results and de-identified methodological findings only.
- Informant participation requires separate consent and a clear explanation of what will be collected and how it will be used.
- Participants are not shown their chart, model selection or predicted traits during the study.

## 8. Research basis

- Conner, Tennen, Fleeson & Barrett (2009), [Experience Sampling Methods: A Modern Idiographic Approach to Personality Research](https://doi.org/10.1111/J.1751-9004.2009.00170.X). Experience sampling provides repeated snapshots of behavior in daily life and supports idiographic analysis of behavioral distributions, situation–behavior contingencies and daily processes.
- Shiffman, Stone & Hufford (2008), [Ecological Momentary Assessment](https://doi.org/10.1146/annurev.clinpsy.3.022806.091415). EMA samples current behavior and experience in natural environments to reduce dependence on global retrospective recall.
- Fleeson & Gallagher (2009), [The implications of Big Five standing for the distribution of trait manifestation in behavior](https://doi.org/10.1037/A0016786). A meta-analysis of 15 experience-sampling studies found that trait standing predicted distributions of naturally occurring behavior; this supports repeated behavioral measurement, not astrology-specific validity.
- Wright & Zimmermann (2019), [Applied ambulatory assessment: Integrating idiographic and nomothetic principles of measurement](https://doi.org/10.1037/PAS0000685). Person-specific assessment must balance individual models with measurement comparability across people.
- Hamaker & Wichers (2017), [No Time Like the Present: Discovering the Hidden Dynamics in Intensive Longitudinal Data](https://doi.org/10.1177/0963721416666518). Intensive longitudinal data require methods that account for temporal dependence and distinguish within-person from between-person processes.
- Vazire (2010), [Who knows what about a person? The self-other knowledge asymmetry model](https://doi.org/10.1037/a0017908). Which source is more informative depends partly on trait observability and evaluativeness.
- Kim, Di Domenico & Connelly (2019), [Self–Other Agreement in Personality Reports](https://doi.org/10.1177/0956797618810000). Self- and informant-report means are not universally biased in one direction; use source-specific evidence rather than assuming one perspective is always superior.
- Tsamardinos, Rakhshani & Lagani (2015), [Performance-Estimation Properties of Cross-Validation-Based Protocols with Simultaneous Hyper-Parameter Optimization](https://doi.org/10.1142/S0218213015400230). Reusing data for model selection and performance estimation can produce optimistic results; nested selection/evaluation is preferable.
- Frossard & Renaud (2021), [Permutation Tests for Regression, ANOVA, and Comparison of Signals](https://doi.org/10.18637/JSS.V099.I15). Permutation procedures must respect nuisance structure and repeated-measures design.
- Etzel & Braver (2013), [MVPA Permutation Schemes: Permutation Testing in the Land of Cross-Validation](https://doi.org/10.1109/PRNI.2013.44). Permutation choices can change null distributions; preserve the dataset structure relevant to the hypothesis.

These sources justify measurement and validation design choices; none supplies evidence that astrology or Human Design predicts personality.
