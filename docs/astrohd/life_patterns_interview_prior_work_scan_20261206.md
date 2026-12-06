# Life Patterns comprehensive interview — prior-work and measurement design scan

**Date:** 6 December 2026
**Disposition:** Reuse and compose established project instruments and measurement methods; adapt them to the person-specific model-selection question. Do not invent a new psychometric scale or scoring model at this stage.

## Independent conception snapshot

The owner-approved aim is to interview people without revealing birth-chart information or expected astrological interpretations, collect enough nuanced behavioral and life-history evidence to distinguish candidate models, and investigate whether different people may have different best-fitting interpretations. A model selected on one part of a person's evidence must be tested on evidence not used to select it. Birth-time/event rectification remains a separate research question.

Important constraints already present before this scan:
- chart-blind participant interaction;
- one question at a time and natural stopping rather than fixed quota;
- preserve uncertainty, conditions, exceptions, skipped items and corrections;
- no forced-choice answers or invented exact frequencies;
- distinguish usual tendency, actual event, hypothetical response, ability, preference and opportunity;
- keep all person-specific answers and birth records private;
- no participant-facing chart scores or model-selection feedback.

## Search formulations

The problem was searched through four adjacent methodological lenses:

1. **Idiographic personality and within-person variability:** how to measure stable individual patterns while preserving situation-dependent behavior.
2. **Survey response processes and cognitive interviewing:** how to determine whether participants understand items as intended and can retrieve the information requested.
3. **Content validity and construct coverage:** how to assess relevance, comprehensiveness, comprehensibility, response options and recall periods.
4. **Model selection and independent validation:** how to avoid selecting and evaluating a model on the same evidence, especially when searching a large correlated model library.
5. **Self-report versus other-report and behavior:** how to preserve source differences and avoid treating participant-recalled comments as independent corroboration.

## Existing-work map

### Already solved / reuse

**A. Project's earlier Life Patterns instruments**

- 25 tendency-first core items (TF1) remain the core bank.
- 23 optional Shared Life Topics v2 items provide actual life-history topics that were missing from the core; V3 already supplies participant-selected routing, a five-topic cap, and permission to decline all.
- Eight Experience & Meaning items exist as a separate development module.
- Seven V3 conditional microprobes already distinguish evidence/reasoning, independent feedback, chosen reflection, group departure, leadership history, partner priorities and project follow-through.
- The 20 new supplemental prompts in the v1 chat package remain candidate probes for uncovered distinctions; they are not promoted to validated items.

**Disposition:** reuse and compose these sources into one versioned question bank. Preserve source lineage and do not silently overwrite historical participant responses or treat all 83 items as mandatory.

### Partially solved / adapt

**B. Idiographic and experience-sampling methods**

Fleeson's density-distribution approach treats traits as distributions of behavioral states rather than as behavior that is identical in every situation. The three experience-sampling studies sampled everyday behavior repeatedly over roughly two to three weeks and found both substantial within-person variability and stable individual differences in distributional properties. Conner et al. describe experience sampling as a modern idiographic method that can capture temporal distributions, situation–behavior contingencies and daily processes.

- Fleeson (2001), *Toward a structure- and process-integrated view of personality*: <https://scispace.com/papers/toward-a-structure-and-process-integrated-view-of-5eyxjieckd>
- Conner, Tennen, Fleeson & Barrett (2009), *Experience Sampling Methods: A Modern Idiographic Approach to Personality Research*: <https://scispace.com/papers/experience-sampling-methods-a-modern-idiographic-approach-to-1lr9bkupla>
- Shiffman, Stone & Hufford (2008), *Ecological Momentary Assessment*: <https://scispace.com/papers/ecological-momentary-assessment-1c55ftlpik>

**Disposition:** adapt the principles of situation, opportunity, conditionality and variability to the chat interview. Do not claim that one retrospective chat is EMA or that it removes recall bias. A future prospective diary/EMA pilot would be a distinct, separately consented study, not an automatic extension of this instrument.

**C. Cognitive interviewing and question pretesting**

Cognitive interviewing is an established way to examine what respondents understand a question to mean and how they retrieve and formulate an answer. Think-aloud and verbal-probing approaches provide different information; the choice of probes and the criteria for revising an item need to be documented.

- Beatty & Willis (2007), *Research Synthesis: The Practice of Cognitive Interviewing*: <https://scispace.com/papers/research-synthesis-the-practice-of-cognitive-interviewing-3xe12u7ygk>
- Schwarz & Oyserman (2001), *Asking Questions About Behavior: Cognition, Communication, and Questionnaire Construction*: <https://scispace.com/papers/asking-questions-about-behavior-cognition-communication-and-4loma5awcg>

**Disposition:** add a separate chart-blind cognitive-pretest phase before the prospective instrument is frozen. Ask a small, independently recruited pretest group what they thought selected items meant, what period they used, what opportunities they counted, and whether the wording suggested an expected answer. These debriefs are instrument-quality evidence, not participant behavioral evidence and not chart-scored data.

**D. Content validity**

COSMIN's Delphi-based methodology formalizes assessment of item relevance, response options, recall period, comprehensiveness and comprehensibility. It was developed for patient-reported outcome measures, so its criteria should be adapted thoughtfully rather than presented as a personality-specific certification.

- Terwee et al. (2018), *COSMIN methodology for evaluating the content validity of patient-reported outcome measures*: <https://scispace.com/papers/cosmin-methodology-for-evaluating-the-content-validity-of-j3zwbf83e8>

**Disposition:** reuse the content-validity questions as a review framework. The 53-domain registry and question crosswalk are coverage aids, not proof of validity. Reviewers must separately judge relevance, comprehensiveness, comprehensibility, response options and recall windows.

**E. Self-report and informant evidence**

Self-report and other-report do not have one universal accuracy ordering. The Self–Other Knowledge Asymmetry model found that which perspective was more informative differed by trait observability/evaluativeness; a participant's recollection of another person's comment is still not an independent informant rating.

- Vazire (2010), *Who Knows What About a Person? The Self-Other Knowledge Asymmetry (SOKA) Model*: <https://scispace.com/papers/who-knows-what-about-a-person-the-self-other-knowledge-7ovl93ye6g>

**Disposition:** keep self-report, participant-recalled observer comments, actual records and separately consented informant reports in distinct source classes. Do not promote a remembered comment to independent corroboration. A future informant study requires separate consent and an independent form.

**F. Model selection and validation**

Selection and evaluation on the same finite evidence creates optimism: choosing the best of noisy candidate estimates exploits random variation. Nested validation or a genuinely independent held-out set must repeat all selection steps within the development data and evaluate the frozen selection separately.

- Cawley & Talbot (2010), *On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation*: <https://scispace.com/papers/on-over-fitting-in-model-selection-and-subsequent-selection-3to4mouyqd>
- Varma & Simon (2006), *Bias in Error Estimation When Using Cross-Validation for Model Selection*: <https://scispace.com/papers/bias-in-error-estimation-when-using-cross-validation-for-shjbtfp9y5>
- Vabalas et al. (2019), *Machine Learning Algorithm Validation with a Limited Sample Size*: <https://scispace.com/papers/machine-learning-algorithm-validation-with-a-limited-sample-4617uznbox>

**Disposition:** adapt nested selection logic to the person-specific model search. For each person, use only the development construct partition to select among the frozen candidate model library; then apply the frozen selected model to held-out constructs. For cohort inference, the null/permutation procedure must repeat the complete search over all eligible model variants, not only the final selected variant.

## Current model-family readiness boundary

The shared person-specific selector currently covers:
- 121 fixed Human Design candidate arms;
- 1,153 fixed Western candidate arms.

The public repository also contains exploratory source-to-observable maps and comparison analyses for:
- BaZi and Zi Wei (11 element conditions and 14 main-star rows);
- Vedic/Saravali (48 Moon-sign/lunar/solar-yoga clauses and 56 pair/triple rules);
- Ptolemy III.13 (15 operational profile rows);
- Lilly CVIII (five operational profile rows).

The Chinese and Vedic comparison artifacts are **not yet integrated into the shared person-specific selector**. Gene Keys and Maya do not currently have executable behavioral scorers in this pipeline. These systems must not be described as part of one completed common selector until exact model registries, common construct coverage, scoring adapters, same-denominator comparison and independent validation are implemented. See the [cross-system model-readiness crosswalk](../../tools/astrohd/reference/research/life_patterns_cross_system_model_readiness_crosswalk_v02.json).

## Disposition and novel remainder

**Primary disposition: reuse + compose + adapt.**

Reuse the existing TF1, Shared Life Topics, Experience & Meaning and V3 microprobe banks; compose them into a consented modular question bank; adapt idiographic measurement and cognitive-interviewing methods to chart-blind chat; adapt nested model-selection logic to the finite astrology model library.

The genuinely unresolved remainder is not a new questionnaire format. It is:
- a source-bound cross-system item-to-construct crosswalk with honest direct/partial/absent status;
- a balanced development/held-out construct partition that avoids cross-item leakage;
- a common, source-qualified selector across additional traditions;
- evidence that participants interpret the questions consistently across languages/cultures;
- independent prospective evidence that a model selected on one person's development evidence generalizes to held-out evidence and other participants.

## External baselines

- Measurement: cognitive interviewing and COSMIN content-validity criteria.
- Person-level behavior: experience sampling / EMA, not a one-shot global trait questionnaire.
- Model selection: nested validation / independent holdout, not reusing the selection evidence for performance claims.
- Evidence-source quality: separately recorded self-report, participant-recalled observer comments, independent informant reports and observable records.

## Limits

- This scan is bounded, not a systematic review of all personality measurement literature.
- The academic tools returned abstracts and structured extractions; primary papers should be read in full before any high-stakes psychometric claims or a formal validation publication.
- The existing question banks are development artifacts, not validated instruments.
- No new participant data, birth records, chart scores or personal results were used or published in this scan.
