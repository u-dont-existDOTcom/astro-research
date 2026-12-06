## 6 December 2026 — Vincent astrology review packet

**Purpose:** correct the earlier email omission. The email asking Vincent for professional astrology feedback was sent without the questionnaire or a link. The participant-facing 83-question chat interview is a separate chart-blind development instrument; the 58-feature v04 bank is researcher-only and includes Human Design. Neither is the right standalone reviewer handout.

**New reviewer artifact:** docs/astrohd/life_patterns_vincent_astrology_review_packet_20261206.md. It extracts the Western astrology portion only: 35 candidate features mapped to Ptolemy III.13, 37 proposed question parts, and the 24 features also mapped to Lilly CVIII. It includes source profile locators, source-condition labels, current candidate wording, and provisional Ptolemy–Lilly classifications. Human Design is excluded. It explicitly says Vincent is a reviewer, not a participant, and that the questions are not validated.

**Repository:** canonical public u-dont-existDOTcom/astro-research; active-repository verifier passed. Branch research/comprehensive-life-patterns-model-selection-20261206; baseline PR head before this packet 8e749df4ce1c8a2ca1a6b653bb5db84c33582834. Packet and index/state changes are local until commit/push.

**Verification:** 35 feature sections / 37 question parts / 24 Lilly mappings; Human Design excluded; relative links and targeted privacy scan passed; active repository verifier passed; root unit suite 144 passed; repository audit 0 errors / 4 existing warnings; diff check passed.

**Sent:** A threaded follow-up was sent to Vincent at 2026-12-06 18:10:18 UTC, message ID 1a24c8cb1e79374e. It includes the direct link to the committed astrology-only packet and explicitly says he is reviewing, not completing, an unvalidated instrument. The packet excludes Human Design and contains no personal birth records, participant responses, informant identities, or individual chart scores.

**Next action:** await Vincent's comments; incorporate any source corrections or questionnaire suggestions without treating his review as psychometric validation.

# Current research state

## 6 December 2026 — Life Patterns source-semantic adjudication

**Continuation base:** 0aea15cd4b9f2b109fbf7a19773718497f312e31. **GitHub handoff:** Draft PR #52 remains open on branch research/comprehensive-life-patterns-model-selection-20261206. The v04/source-adjudication content is in commit 7d6be617d1e338cb183803d71b4cb1889362b9e2; a follow-up state/verification metadata commit is 9f9e9914e4e079c79b8dd319bfd3d773fcf331ed. The live PR head is the source of truth. The content commit passed the GitHub Universal repository compliance workflow; the local worktree was clean after each push.

**Repository:** canonical public u-dont-existDOTcom/astro-research; local verifier passed before writing. No work is directed to the archived humandesign repository.

**New research artifact:** provisional source-semantic adjudication v01 covers 33 active multi-family feature keys and 67 pairwise comparisons: 15 same observable core, 21 narrower overlaps, 25 adjacent-distinct, and 6 non-equivalent. The six non-equivalent bridges concern faultfinding/correction, talk/storytelling, and trust-caution/reputation-wariness across Ptolemy/Lilly versus HD.

**Condition correction:** 17 Ptolemy keys appear in both dignified and opposite profile sets across different planetary mixtures; seven Lilly keys appear in both strong and weak profile sets. This does not mean one configuration has both outcomes. It means the same modern feature key can recur under different source conditions, so no universal polarity may be inferred. Lilly CVII must be read with CVIII: CVII determines the significator and conditions; CVIII supplies conditional planetary descriptions and mixtures. The 1647 edition label remains a witness conflict pending bibliographic collation.

**Vocabulary exception:** aspiration is in the Ptolemy-derived vocabulary but not in current Ptolemy III.13 profile rows; it is not an active Ptolemy-versus-HD model overlap.

**Status:** the adjudication is a provisional textual comparison, not independently reviewed. No cross-family scoring/pooling, participant use, or recruitment is authorized. The v04 item bank remains researcher-only and has not been independently reviewed or cognitively tested.

**Public artifacts:** docs/astrohd/life_patterns_source_feature_semantic_adjudication_20261206.md; tools/astrohd/reference/research/life_patterns_source_feature_semantic_adjudication_v01.json; builder and focused tests under tools/astrohd/.

**Next safe action:** obtain an independent source-specialist review of all 33 feature records and 67 pairwise judgments. Then revise the v04 candidate items for adjacent/non-equivalent mappings. Only after separate approval should the 63 question parts be cognitively pretested. No confirmatory recruitment.

**Verification:** final AstroHD unit suite 598 passed / 6 optional skips; root suite 144 passed; canonical repository verifier passed; GitHub audit 0 errors and 4 existing hosted-control/license warnings; diff check passed; seven changed Markdown files had zero missing relative links; four JSON files parsed; targeted secret-pattern scan had zero hits. Test telemetry: 983.70 s task wall time, 32.40 s test time (3.29%), no redundant-green reruns.

**Independent review:** local Claude CLI was unauthenticated, so no independent model or source-specialist review was completed. The 33/67 adjudication remains explicitly provisional.


## 6 December 2026 — Life Patterns interview and person-specific model-selection validation design

**Updated:** 6 December 2026.

**GitHub handoff:** [Draft pull request for the comprehensive interview and validation design (#52)](https://github.com/u-dont-existDOTcom/astro-research/pull/52), branch `research/comprehensive-life-patterns-model-selection-20261206`, head `444d71b70c180afb465a73e6a88572b6db9f25bb`.

**Root outcome OPEN.** The chart-blind v2 interview remains a development instrument: 25 core questions, 20 supplemental development prompts, 23 optional life topics, eight separately consented Experience & Meaning items, seven conditional microprobes and a separate optional event chronology (83 bank items). It is not a validated personality measure or exact-birth-time recovery instrument. Raw participant records remain private.

The first independent review of the 59-key feature crosswalk downgraded overclaimed direct mappings and documented gaps. A separate v03 candidate bank was then generated with 58 targeted feature questions (deception excluded) and a whole-first-pass-cluster 29/29 partition. The second isolated review rejected that split for construct-heldout validation: 54/58 questions need material revision or splitting, three need minor edits, and eloquence should not be scored from self-report alone. It identified 46 plausible cross-form overlap links; joined to the first-pass semantic clusters, the conservative leakage graph connects all 58 features. This is a qualitative warning about construct overlap, not proof that all 58 features form one latent trait. The forms also segregate content domains and leave only one HD-specific relationship item in Form B. **Do not use either form with participants or call it construct-heldout validation.** The 29/29 split is retained only as a historical researcher-only code-key candidate.

The source counts are reconciled: 37 Ptolemy-derived vocabulary keys; 36 current Ptolemy profile keys including deception (35 excluding it); 25 Lilly profile keys including deception (24 excluding it). Aspiration is in the source vocabulary and HD archetype map but not current Ptolemy profile rows. The 58 self-report candidate items comprise 36 shared-vocabulary and 22 HD-specific features; deception is excluded.

The catalogue-level audit covers 120 HD behavioral variants (40 archetype and 80 HD-specific/combined). Eight have fewer than two static feature keys on one form; none has zero. Form B has one HD-specific relationship feature. This is only an upper bound from carrier catalogues, not full 3,506,400-row per-chart coverage. A provisional two-feature floor is not a validated reliability threshold. The source-family semantics remain unadjudicated; matching feature keys do not prove historical or operational equivalence.

**Replacement design:** temporal and measurement-method holdout. Select from the frozen model library using baseline behavior, freeze the selected model and predictions, then test only those predictions against later prospective diary/EMA behavior and separately consented informant or observed-task evidence. Keep interviewers and coders blind to birth data and model selection. Compare the actual chart assignment with a shuffled-chart null that repeats the entire model search and with a non-astrological baseline. Validate the population-level person-specificity claim on a fresh cohort. The [prospective validation protocol](../docs/astrohd/person_specific_model_selection_prospective_validation_protocol_v01.md) is a design proposal only, not preregistered and not authorization to recruit.

**Public artifacts:** [58-item independent review](../docs/astrohd/life_patterns_candidate_items_independent_review_20261206.md); [v03 candidate item bank](../tools/astrohd/reference/research/life_patterns_model_feature_candidate_items_v03.json); [v04 candidate item bank](../tools/astrohd/reference/research/life_patterns_model_feature_candidate_items_v04.json); [rejected v03 split](../tools/astrohd/reference/research/life_patterns_two_form_split_candidate_v03.json); [source-semantic audit v03](../tools/astrohd/reference/research/life_patterns_source_feature_semantic_equivalence_audit_v03.json); [provisional source adjudication v01](../docs/astrohd/life_patterns_source_feature_semantic_adjudication_20261206.md); [cognitive pretest protocol v02](../docs/astrohd/life_patterns_cognitive_pretest_protocol_v02.md); [post-interview familiarity check v02](../docs/astrohd/life_patterns_post_interview_prior_astrology_knowledge_check_v02.md); [construct-overlap audit](../tools/astrohd/reference/research/life_patterns_construct_overlap_audit_v01.json); [catalogue-level model coverage](../tools/astrohd/reference/research/life_patterns_candidate_model_key_coverage_v02.json).

**Verification:** focused new tests 17 passed; full AstroHD unit suite 574 passed with 6 optional-source skips; required root suite 144 passed; canonical repository audit 0 errors and 4 existing hosted-control/license warnings. Active repository verifier, reproducible builders, six-file local-link check, targeted secret-pattern scan and `git diff --check` all passed. Full-suite tests ran in the repository `.venv` because system Python lacks NumPy. No new chart scores, model-library expansion, participant recruitment or private evidence publication.

**NEXT:** revise candidate wording; separate evidence-source classes; run chart-blind cognitive interviews and a feasibility pilot; estimate measurement reliability/cross-feature relationships; freeze model eligibility and scoring; implement the temporal/method holdout; preregister full-search shuffled-chart and non-astrological controls; simulate sample size; then recruit a fresh cohort. Do not resume construct-heldout partitioning unless new measurement evidence supports it.

## 5 December 2026 — person-specific top-model hypothesis

**Root outcome OPEN.** Owner proposed that different people may have different interpretations that place their own reported birth chart first. This is not the same as one universal model or universal superiority across all variants. Audited only existing full-grid rank receipts: 121 HD and 1,153 Western candidates, broad and narrow evidence codings. A unique #1 requires zero strictly higher rows and exactly one tied row (the reference itself). The owner-specific result, exact counts, model tags and tie-set sizes remain private. The previously selected HD/Western pair was selected by a separate tie-aware discrimination criterion. No scores recalculated, model library expanded, or transfer profile used for this audit. All individual results remain private. [Method and test design](../docs/astrohd/person_specific_top_model_selection_20261205.md), [task](tasks/20261205-person-specific-top-model-selection.json).

**NEXT:** wait for the already prepared neutral transfer questionnaire follow-up; then test the same frozen library on the corrected working birth input, reporting unique/co-top/not-top and tie-set size. A multi-person test needs held-out questionnaire constructs, independent participants and a permutation control that repeats the full model search. Do not infer that everyone has a personal top model from the owner's profile or a large co-top tie.

## 25 November 2026 — source correction and comparable behavioral coverage

**Root outcome OPEN; owner-directed hold on additional model selection until transfer evidence is sufficiently comparable.** Explicit birth-record correction preserved privately, including time-estimate provenance and superseded historical input status. Actual broad/narrow observation coverage audit on the existing development and transfer evidence, using no chart or rank inputs. Material coverage gaps confirmed; existing interview and later clarifications reviewed. Private supplemental questions prepared and all development-only broader-evidence slots addressed by the packet; responses not yet collected. No new model selection or chart scoring. [Method and audit](../docs/astrohd/transfer_observation_coverage_20261125.md), [task](tasks/20261125-transfer-evidence-coverage.json).

**NEXT:** obtain respondent answers to the prepared neutral supplemental interview, reconcile source-linked observations and participant review, then rerun the frozen pair and evaluate other common-fitting fixed models as two-case development, not independent validation.

## 25 November 2026 — owner-directed fixed-model selection and separate-person transfer

**Root outcome OPEN; method clarified by owner.** Select the best-fitting existing fixed interpretations on the development chart and test their generalization to other people. Every-interpretation superiority is not required. Verified canonical main includes PR49. From 121 HD and 1,153 Western standalone point-score choices, froze each system's best tie-aware development rank before reading the transfer interview in this run. Actual full-grid fixed-pair comparison, 3,506,400 timestamps and 3,506,275 ranked, exact development reference/ranks reproduced, transfer site solar altitude recomputed for every row, both predeclared birth-input alternatives calculated independently and reconciled with HD cache. Strong development match did not generalize under unchanged rules; original and simple baselines, contextual and narrower evidence, and reported birth-input disagreement retained. Prior exposure precludes pristine holdout claims. Private results and inputs excluded from public Git. [Method](../docs/astrohd/fixed_model_development_transfer_20261125.md), [task](tasks/20261125-fixed-model-transfer.json).

**NEXT:** preserve this failed transfer; confirm birth-input provenance and comparable behavior measurement. Define any next candidate models on development evidence, freeze them before additional independent cases, and distinguish subsequent development from validation. Do not require superiority across all interpretations or pick a model/birth input using the transfer score.

## 24 November 2026 — source-specific HD behavior and weight sensitivity

**Root outcome OPEN.** PR48 merged. Reused complete carrier catalogue and selected current source passages; defined 22 source-specific constructs, 44 direct and 54 proxy directions across 75 entries. Recovered contextual prior observations privately; no new questionnaire answers. Old evidence and scores unchanged. Actual entire 3,506,400-row HD and 3,505,900-common-row cross-system comparison using verified per-HD-state multiplicities of frozen same-row flags; all 82 old cross-count records replayed. Eighty new point choices per coding. Exact prior/new rival identity and signed item contribution trace verified. Strict rival identity and existence under stringent all-six-union criterion are materially weight-dependent. Equal-item mass-preserving weights and all four single-domain omissions tested, original equal-domain baseline replayed. Neither a zero-rival arm nor stricter local noninferiority establishes uniqueness. All personal inputs, counts, dates, scores and private provenance stay private. [Method](../docs/astrohd/hd_specific_observable_comparison_20261124.md), [task](tasks/20261124-hd-specific-observables.json).

**NEXT:** evaluate availability and provenance of already consented independent behavioral evidence and held-out cases, preserving frozen models and neutral measurement rather than repeatedly optimizing the exposed reference. Independent predictive validity remains unestablished.

## 24 November 2026 — full HD catalogue behavioral comparison and expanded same-row dominance

**Root outcome OPEN.** PR47 merged. Reused complete archived archetype registers and current source cross-checks, 64 gates, 36 channels, 12 ordered profiles and six line abstractions, 38 direct and 125 proxy directions. Authority and analogous decision rules excluded; shared behavioral evidence unchanged. 20 arms and 40 point-score choices per coding, separate contextual-broad sensitivity. Actual original 3,506,400-row HD and non-HD scans, common usable 3,505,900, all old HD and original/contextual primary survivor identity replays passed, additional 576 common sampled rows matched prior paired flags. New strict HD and strict cross-family competitors exist, including across every full-union HD blend with some shared non-HD variants; not across all point arms. Exact across-arm audit executed, private score and full-grid paired non-HD flags verified and retained for reuse. No private individual scores or birth data published. [Method](../docs/astrohd/hd_complete_archetype_behavior_comparison_20261124.md), [task](tasks/20261124-hd-complete-archetype-comparison.json).

**NEXT:** expand generic HD source-specific observable constructs beyond shared vocabulary, recover direct evidence before asking questions, preserve context and authority exclusion, reuse exact non-HD flags. Independent held-out human validation remains unperformed; no rank-selected school or global uniqueness claim.

## 24 November 2026 — contextual HD evidence admission and questionnaire repair

**Root outcome OPEN.** PR46 merged. Reviewed direct contextual responses against older archived and consolidated evidence, recovered omitted context and prior questionnaire warnings. Missing exact-token admission is not missing behavioral evidence. Preserved old codings; one separately qualified broader-evidence sensitivity executed across the original 3,506,400-row HD grid. Original ranks reproduced and new both-coding eligibility shown to be a subset of the original set, allowing exact unchanged non-HD survivor filtering rather than an unverified shortlist. Rivals remain; no uniqueness or predictive validity established. All actual answers, scores and private provenance remain outside public Git. Source-neutral measurement repair specification recorded; not deployed or newly scored. [Method](../docs/astrohd/contextual_hd_observation_admission_20261124.md), [task](tasks/20261124-contextual-hd-evidence.json).

**NEXT:** preserve existing contextual evidence and do not re-ask the same defective questions. Expand independent generic source coverage without reference-specific fitting; use versioned neutral measures and independent held-out human evidence.

## 24 November 2026 — generic HD evidence admission and all mapped answer-class sensitivity

**Root outcome OPEN.** PR45 merged. Reviewed older private behavioral editions, respondent confirmations and recorded answers against the original generic question bank, preserving contextual qualifiers and question-bank identities. No new exact personal tokens admitted. Executed every distinct mapped hypothetical completion of the pending question set under both frozen evidence codings across all 3,506,400 original timestamps; original 125 HD-boundary abstentions and previous baseline/rival ties reproduced. At least some previously certified strict non-HD rivals remain no lower in HD under every tested completion. Some hypothetical completions admit strict HD superiority. This establishes a limit of the current generic rubric, not a new actual respondent score or exhaustive new multi-system ranking. Private outputs verified; no private scores or data published. [Method](../docs/astrohd/hd_generic_answer_sensitivity_20261124.md), [task](tasks/20261124-hd-generic-answer-sensitivity.json).

**NEXT:** obtain unresolved direct behavioral clarifications from the original-bank prompts, retain nulls and existing codings, then freeze expanded evidence and rerun the full declared comparison if evidence changes. Continue independent generic source coverage without choosing favorable responses or chart-specific weights.

## 24 November 2026 — survivor diagnostics, conditional clock controls and HD evidence gaps

**Root outcome OPEN.** PR44 merged. Verified complete original grid for the exact both-coding HD-ceiling eligibility condition; rescored every common eligible timestamp under all 1,117 included alternatives per coding. Every previously certified strict rival and core weak survivor index reproduced. The stricter all-included-alternatives noninferiority criterion retains the local equal-score cluster, not a robust strict improvement. However 64 seeded arbitrary HD-maximal clock controls show that absence of distant universally noninferior competitors is frequently a property of the stringent comparison itself; this weakens the earlier localization interpretation. Frozen item sums replayed for every strict rival across all primary family variants and both codings. HD carrier diversity and missing generic observations audited; older question-bank label collisions distinguished from exact original prompts, private follow-up packet prepared without new answers. All private outputs verified, no personal counts or data published. [Method](../docs/astrohd/multitradition_survivor_diagnostics_20261124.md), [task](tasks/20261124-multitradition-survivor-diagnostics.json).

**NEXT:** recover or obtain the direct missing generic HD observations using the original question-bank version and exact response tokens, not chart-conditioned questions; keep previous evidence codings and authority exclusion. Independent held-out validation and nonastrological controls remain unperformed.

## 24 November 2026 — exact frozen multi-tradition same-row comparison

**Root outcome OPEN.** PR43 merged. Actual 3,506,400 original clock rows, 3,505,900 common usable; 1,117 included point-score arms per frozen coding (direct and governor sign, fixed/conditioned planetary character, Ptolemy blend, Lilly, Vedic union, Chinese union). Exact same-row strict/weak dominance, any/every variant choice, HD-tied alternatives and distinct equal-family averaged-score sensitivity. Every prior marginal pair and HD count reproduced, reference scores and source integrity verified. Separate complete HD-no-lower both-coding cohort pass requires identical model tags before taking family extrema; exact survivor subset reconciliation passed. HD ceiling precludes strictly higher HD, but conditional competing timestamps exist; robust weak dominance across primary composite arms in both codings is confined to a small local reference-clock cluster, not independent predictive validation or global uniqueness. All individual counts, candidate indices and times remain private. [Method](../docs/astrohd/multitradition_same_row_comparison_20261124.md), [task](tasks/20261124-multitradition-intersections.json).

**NEXT:** inspect the actual private survivor cohorts with frozen item-level evidence, compare against appropriate null controls, expand generic observable coverage rather than tune the exposed chart. Preserve separate historical uncertainty intervals and independent held-out validation requirements.

## 24 November 2026 — first BaZi and Zi Wei finite-grid behavioral comparison

**Root outcome OPEN.** PR42 merged. Source-specific native day/hour elemental temperament (San Ming Tong Hui II/VII) and principal-star descriptions (Zi Wei Dou Shu Quan Shu I/II), 11 element/condition clauses, 14 star entries, 26 direct and 41 proxy directions, fixed before scoring. Reused archived Chinese calculation work; both calendar witnesses pinned, 36,534 daily date checks, 1,236 Jie term pairs, 240 direct second-witness hour formula checks, 512 archived BaZi replay checks; 259,200 synthetic Zi Wei placement inputs per palace scope match the archived scalar core. Actually executed 3,506,400 original timestamps, 108 arms per frozen coding (72 BaZi, 24 Zi Wei, 12 capped unions), common usable 3,505,937. All exact and interval ranks and same-row HD/Chinese dominance counts reconciled, private receipt readback verified. Additional retrospective discrimination but no unique first or independently validated prediction. Conditional source strengths, Ten Gods, Zi Wei brightness and auxiliary roles remain open. [Method](../docs/astrohd/chinese_bazi_ziwei_behavior_comparison_20261124.md), [task](tasks/20261124-chinese-behavior.json). Private records and results not published.

**NEXT:** compute genuinely same-row cross-tradition intersections for the frozen HD, Western, Vedic and Chinese variants, distinguish strict dominance, tied maximum HD, combined rank and variant dependence; preserve prior full-grid baselines. No target-selected schools or new human data collection.

## 24 November 2026 — Sārāvalī Moon-sign, lunar/solar yoga and capped Vedic union

**Root outcome OPEN.** PR41 merged. Extended actual Vedic scoring through 48 source clauses (twelve XXIII Moon signs, XIII generic/body/pair lunar yogas and XIV generic/body solar yogas), 32 direct and 64 proxy directions; prior B71/B73/B113/B114/B135/B136 source registers reused, no new Sanskrit facsimile collation. Two sidereal conventions, exact/inclusive participants, two Moon-exclusion scopes for solar yogas, direct/proxy and five families, including capped union with preceding conjunction map. All 80 arms per frozen coding and four preceding same-sign inclusive-conjunction baselines executed on 3,506,400 original timestamps; common usable 3,506,238. All previous counts and reference scores replayed, exact and interval counts reconciled and private receipt readback verified. Broader coverage does not establish improved ranking; competing timestamps outperform across the conditional union, no robust unique reference. Strength, Kemadruma and aspect/navamsa qualifiers remain unresolved, not silently bypassed as historical truth. [Method](../docs/astrohd/saravali_lunar_solar_behavior_comparison_20261124.md), [task](tasks/20261124-saravali-lunar-solar-behavior.json). No private records published.

**NEXT:** extend the already researched Chinese BaZi/Zi Wei methods toward actual source-grounded observable scoring; retain both Vedic codings and all prior Western/HD alternatives, then compute same-row cross-tradition intersections. No rank-driven method selection or new human data collection.

## 24 November 2026 — first Sārāvalī pair/triple finite-grid behavioral comparison

**Root outcome OPEN.** PR40 merged. Reused previous 1928 Sanskrit source catalogues B178/B180 for all 21 XV pairs and 35 XVI triples; read complete English witness, no new Sanskrit facsimile collation. Fixed 17 direct and 47 proxy behavioral directions in 36 of 56 clauses, unchanged shared observable vocabulary and both frozen evidence codings. Four explicit geometry alternatives (Lahiri/Raman same sign, experimental 3/10 degree all-pair distances), four overlap treatments, two mapping versions, 32 arms per coding with item caps and conflict/attenuation bounds; separate HD+Vedic and Vedic-alone results. Actually executed all 3,506,400 original timestamps; 125 HD abstentions, further 10–19 geometry-specific known-HD numerical exclusions; common usable grid 3,506,210. First ephemeris checksum stop repaired by using exact original source files, not substituting a different file. Sampled direct sidereal parity below 0.00000005 degrees, all counts reconciled and private readback verified. Bounded combination family does not yield stable improvement; no robust unique chart or independent validation. [Method](../docs/astrohd/saravali_pair_triple_behavior_comparison_20261124.md), [task](tasks/20261124-saravali-combination-behavior.json). All private results remain outside public Git.

**NEXT:** expand a materially distinct Vedic family (Moon rāśi or solar/lunar yogas) with existing qualifier/witness registers, then reuse BaZi/Zi Wei mechanics for Chinese scoring. Assess actual same-row cross-system intersections; avoid choosing geometry, school or weights from exposed-reference rank. Retain prior methods; independent held-out human study separate.

## 24 November 2026 — complete Lilly CVII/CVIII finite-grid character comparison

**Root outcome OPEN.** PR39 merged. The frozen Lilly primary-character panel model was actually extended to all 3,506,400 original fixed-site 15-minute timestamps, 3,506,275 ranked and 125 HD-boundary unknowns. Both unchanged evidence versions, 96 ordered CVII source paths and four conditional CVIII character arms plus outer uncertainty bounds; separate Western and equal-weight HD+Western scores. Exact HD-score/body-mask histograms reproduce the original rowwise scorer (synthetic parity tests), no candidate selection or approximation. All 1,056 historical stage counts and both earlier private panel receipts replayed exactly, all rank and interval counts reconciled, private output readback verified. The favorable selected-panel strong-condition ranking does not survive the full-grid comparison; weak-condition top ties remain large, and no robust unique first place or independent human validation established. [Method](../docs/astrohd/lilly_cviii_character_century_comparison_20261124.md), [task](tasks/20261124-lilly-character-century.json). All individual results remain private.

**NEXT:** proceed beyond repeated Western rank refinements to source-grounded Vedic behavioral comparison from the earlier complete Saravali XV/XVI combination catalogues and five-book source research; preserve source variants, sidereal conventions, qualifying conditions and overlap caps. Reuse earlier BaZi/Zi Wei two-witness computational work for subsequent Chinese comparison. Older worktrees are read-only sources; publish only source-safe research in the active repository. No new prospective participant study without its own approval; no predictive or global uniqueness claim.

## 24 November 2026 — complete finite-grid Ptolemy condition policies and first Lilly character panel

**Root outcome OPEN.** PR38 merged. Both unchanged familiarity-only and fixed-sect-contrast condition policies transferred from the selected panel to all 3,506,400 original same-site grid timestamps, 3,506,275 ranked and 125 HD boundary abstentions. Both frozen evidence versions; all 64 historical scenarios x two condition policies. Separate Mercury and Moon character, prior sign and fixed 50:50 Western-family blend, identical HD weight, exact and conditional outer interval ranks, admitted/unknown condition coverage, comparison matched by per-faculty number of mapped observations. Original scalar panel and every prior full-grid strict sign count reproduced exactly; all counts reconciled and private receipt readback verified. Some blend specificity gains but no robust unique first place; sparse admission and matched coverage matter. [Full methods](../docs/astrohd/ptolemy_conditioned_character_comparison_20261124.md), [task](tasks/20261124-ptolemy-conditioned-character.json).

**First actual Lilly behavioral scoring:** CVIII pp539–543 text witness (not new first-print image collation; host screenshot refused), five solitary body profiles, 44 shared-vocabulary directions across ten strong/weak clauses, luminaries unscored as standalone. Reused 96 ordered CVII stage paths; strict singleton and equal-mean plural primary arms under both clauses, S1 secondary participants preserved in the uncertainty envelope. All original 15 panel units scored under both unchanged observation codings. Different codings alter rank; no stable unique chart claim. Full-grid Lilly extension attempted but terminal route did not admit it, not executed. [Lilly methods](../docs/astrohd/lilly_cviii_character_panel_comparison_20261124.md), [task](tasks/20261124-lilly-character-panel.json). All individual data and scores private.

**NEXT:** extend the frozen Lilly panel rubric to the whole finite grid with prior 96-stage census reconciliation; compare related Western methods without double-crediting them. Keep both Ptolemy condition policies and the sign baseline, no rank-driven tuning. Expand other schools and independent held-out human validation rather than repeated isolated astronomy.

## 23 November 2026 — Ptolemy source-wide planetary character comparative scoring

**Root outcome OPEN.** Direct English witness III.13 pp333–363 read, including note151: five character planets and ten alliances, luminaries contribute modifying testimony and cannot be substituted for missing standalone character lists. All 30 position clauses mapped to a bounded 37-construct vocabulary (36 actively mapped, 155 directions). Separate-place solitary proxy (four independent condition alternatives) and assumed-alliance proxy (two common condition alternatives), fixed denominators, explicit counterevidence, unknowns and conservative bounds. Actual full same-site 3,506,400-row source grid, 3,506,275 ranked; both frozen private observation codings, 64 historical scenarios x six fixed arms and two envelopes each. Source and count verification complete; initial phase_envelope accounting name collision corrected with regression and full rerun, no scoring changes. Also ran 128 partial familiarity/sect condition policy comparisons on original selected panel. Added source character mapping gives mixed discrimination, not a uniform improvement over previous sign-only model; no robust unique first place or validated prediction. [Methods and limits](../docs/astrohd/ptolemy_planet_character_comparison_20261123.md), [task](tasks/20261123-ptolemy-planet-character.json). All individual results and private source codings remain private.

**NEXT:** apply the two explicit partial familiarity/sect policies to the complete declared finite grid, testing discrimination and abstention without choosing a policy for better reference rank. Preserve the sign and character alternatives; combine correlated testimonies only with a fixed dependency cap. Expand Lilly and other schools toward actual observable scoring, and seek independent holdout evidence. No broad isolated geometry-only audit without a scoring decision.

## 23 November 2026 — full finite-grid actual behavioral comparison

**Root outcome OPEN.** PR36 merged. The exact frozen generic HD + separate rational Mercury/sensory Moon Ptolemy development rubric was actually applied to all 3,506,400 original quarter-hour source timestamps, with 3,506,275 ranked and 125 HD boundary abstentions. All 64 historical source/uncertainty variants and the direct branch were evaluated under both unchanged private codings. No previous HD shortlist restriction; source manifests and hashes, prior panel scores, exact reference-site and HD-predicate agreement, rank accounting and private result readback verified. All person-specific scores and source evidence remain private. [Method](../docs/astrohd/full_grid_behavior_comparison_20261123.md), [task](tasks/20261123-full-grid-behavior-comparison.json). Exact token coding adapter reuses the existing generic HD question mappings, explicit contradictions and unknowns without reading a chart.

**NEXT:** improve the limited behavioral coverage by reusing source-confirmed observations and chart-blind exact answer tokens. Expand source-neutral, both favorable and adverse Ptolemaic planet-character mappings rather than optimizing a known reference rank. Reapply all admitted fixed models to the complete declared grid; independent held-out people and null controls remain separate. No global #1 or validated prediction claimed.

## 23 November 2026 — actual bounded comparative behavior scoring (NEW)

**Root outcome OPEN.** Executed uniform retrospective generic HD + Ptolemy III.13 behavioral scoring on the 15 existing private chart midpoints, all 64 inherited governor source/uncertainty scenarios and direct place-sign alternative, with broader and narrower observation coding. Generic frozen HD predicates reused; authority decision cluster excluded under forward scoring policy. Separate rational Mercury and sensory/affective Moon testimonies, lunar illumination, possible/strict governor candidates and sect/contrary flags kept. Dependency-capped observations, explicit unknowns and tie-aware rank envelopes; experimental fixed equal-weight joint score only. A narrowed coding is less discriminating and historical qualification prevents robust unique first rank. No individual scores or private source evidence published. [Method and execution limits](../docs/astrohd/bounded_behavior_comparison_20261123.md), [task](tasks/20261123-bounded-behavior-comparison.json), executable scorer and invented-data tests.

**NEXT:** strengthen source-linked confirmed observation coverage and negative evidence; score a declared complete candidate universe with the same rubric, then independently evaluate blinded human records against nonastrological/null controls. Do not restart broad isolated astronomical audits or call the bounded selected-panel result a full-century rank.

## 23 November 2026 — Ptolemy III.13 separate Mercury and Moon fifth-mode aspect candidate bounds, full original UTC century (NEW)

**Root human-comparison objective OPEN.** Re-read Robbins Loeb 1940 digitized III.2–3, III.13 and I.7, I.13, I.23–24 (not a new Greek manuscript collation); retained earlier Wolf 1559 commentary orb uncertainty and printed Loeb term-table variants. Ptolemy distinguishes reasoning (Mercury) from sensory/irrational faculties (Moon and its applying/separating connections), discusses planetary mixture, and regards a common governor as especially effective under additional conditions. A common planet is therefore NOT a necessary gate for all source-conditioned behavioral hypotheses. III.2/3 count claims from five modes, while own/familiar place, sect, solar motion, angles and contrary testimony separately qualify their effects. One explicitly conditional model is permissible without an authorially unique numerical reconstruction; never label it the sole historical rule or empirically validated.

**Actually executed new full finite grid:** all **3,506,400** original 15-minute UTC timestamps at one fixed research site, independently source-SHA checked all 36 planet+36 angle+36 HD-index shards; 288,908 HD structural intervals, 125 unresolved HD roots, 5,049 near-horizon sect unknown rows preserved. Four source term/triplicity variants × two research-only 3°/15° proximity tolerances × two Mercury aspect policies (sign rays versus degree-near rays) × two fifth-claim body scopes (four external or all distinct classical bodies) = **32** alternatives. Separate Mercury/Moon four-mode scores gain at most ONE geometric fifth claim per planet at each place. Near conjunction is possible, not known; nonbodily ray lower score and possible-body upper score, plus separate deliberately conservative unknown-phase envelope of up to one fifth claim even for otherwise unestablished phase. Strict unique interval leaders only; ties and uncertain source cases preserved. A phase-allowed result is mathematical robustness conditional on these geometric models, not a historically complete Ptolemaic phase judgment. Fixed-sect match (I.7, Mercury variable sect unknown), own domicile, and illustrative opposite-fixed-sect preceding-square witness retained separately from score, never sufficient to certify original honorability or behavior.

**NEW measured result:** all four earlier D/E/triplicity/term-only interpretations identify same ordered two-place pair in **601,375** sampled instants. Across all 32 actual conditional fifth-aspect policies, **139,741** keep the identical strictly unique Mercury/Moon pair (16,175 HD structural intervals), of which **34,470** share one planet, **105,271** select two different planets. With unknown phase also allowed, **29,676** keep the same ordered pair under all32 (3,678 HD intervals), of which **8,467** share a planet and **21,209** differ. Both preserve exactly all old **4,553** robust common-body cases, without assuming that common body must hold actual dual configuration. Example Ptolemaic terms/principal triplicity/degree rays/all distinct bodies: 3° gives 1,558,138 uniquely selected pairs (298,478 same body; 1,259,660 different), 15° gives 940,412 (179,163 same; 761,249 different). Broader angle proximity can introduce ties instead of more unique selections. Among phase-bounded all32 stable pairs, Mercury-place leaders have 12,061 own domiciles, 9,080 fixed-sect matches, 11,482 opposite fixed sect, 9,114 Mercury-variable sect unknown and 5,025 potential opposite-fixed-sect preceding-square witnesses; Moon-place counts 4,607/10,234/10,550/8,892/4,487 respectively. These are astronomical source/model classifications, not independently rated humans.

[Full source decisions and results](../docs/astrohd/ptolemy_iii13_five_mode_aspect_and_sect_20261123.md), [anonymous actual numeric receipt](../tools/astrohd/reference/research/ptolemy_iii13_five_mode_aspect_century_public_v01.json), reproducible `tools/astrohd/scripts/ptolemy_iii13_five_mode_aspect_century_v01.py`, [bounded task](tasks/20261123-ptolemy-five-mode-aspect.json), and brute-force invented-data interval regressions. Source receipt SHA256 `e8acce41f5692255f34852c77ce2d3b82357612b7eaa117daf7f9d2cdcae2108`; prior original source receipts, all individual birth/interview/score records remain unchanged and private.

**NEXT:** prioritize an explicit bounded, non-bespoke behavioral prediction rubric using the existing source and observation protocols, and independently audit any historical criteria required by that model (including actual dual configuration and planetary power). Historical phase/orb/strength uncertainty may remain alternative or abstaining predictions instead of making unique ancient reconstruction a prerequisite for every exploratory score. Complete a finite declared candidate comparison with exhaustive evaluation or mathematically sound pruning; the latter alone requires a pruning upper bound. For independently validated predictive claims require consented blinded held-out human observations with appropriate null controls. No worldwide unique natal #1 or validated human prediction established. Avoid extending further isolated astronomical audits without decision relevance.


## 23 November 2026 — source-first human behavioral evaluation admission REUSED and one provenance fail-open gate FIXED (NEW)

**OWNER ROOT GOAL remains OPEN**: no source-complete historical original Lilly CVII/Ptolemy III.13 rulers, no frozen non-bespoke full-system observable human trait scoring, no independent private blinded human outcome validation or best natal #1. Instead of inventing a SECOND scorer after PR33 secondary dignity participants, verified active public repository already contains `tools/astrohd/scripts/audit_full_chart_feature_coverage.py`, source-neutral [Western/HD source feature registry](../tools/astrohd/reference/research/whole_chart_feature_coverage_registry_dev_20261119.json), behavioral interview confirmation protocol and old Mastro-specific person-BIO reassignment null. Those prior artifacts are not prospective independent validation. NEW reuses the canonical existing feature coverage function with an EXACT pinned 2026-11-19 registry SHA **c3e8acddfb8948eaaf162bc7172e4b4f262aaf20a545fd7b72195f24049af30a**, three explicitly NONADOPTED source-readiness profiles, new privacy-safe deterministic audit receipt and focused tests; no human natal source or outcome is loaded.

ACTUAL runtime admission findings: (a) **6/6** deliberately selected finite-grid Western+HD astronomical mechanical fields are ready by the old source feature registry, but `PASS_MECHANICAL_COVERAGE` NEVER means real human prediction. (b) A limited 10-feature *historical governed Western+HD plus behavioral outcome prerequisite* source-only profile **FAILS 3**: **PTOL_EMPOWERED_MERCURY_MOON_SOUL_LORDSHIP** requires original Ptolemy III.13 complete source compiler, **FULL_TIME_CONTRADICTION_AWARE_BEHAVIOR_MAP** lacks a frozen non-bespoke source-to-behavior rubric, and **VALID_FINAL_SCORE_UPPER_BOUNDS_ALL_FEATURES** has no certified full candidate source-score bound. (c) an explicitly OPTIONAL development 22-feature WHOLE REGISTRY pressure test fails **8/22** original registry feature classes: prior three plus FULL_PLANET_LONGITUDINAL_SPEED, PLACIDUS_PLANET_HOUSE_POSITION, SEVEN_PLANET_LATITUDES_DECLINATION, HD_PERSONALITY_DESIGN_ALL_NON_SUN_LINES and HD_COLOR_TONE_BASE. This is a **19 November registry snapshot**, not proof no later source derivations exist, and optional HD color/nonSun line fields are not silently promoted to requirements for every model. Vedic, Chinese and Gene Keys are OUTSIDE this 22-feature Western/HD registry. No actual behavior scores, correlations or prospective predictions produced.

**NEW confirmed fail-open bug and fix in EXISTING feature gate:** changing an unsupported feature to nominal `ready` or `derivable` when `src` was null, missing, blank or unregistered could previously PASS mechanical coverage because original code checked source manifest only IF a non-null source field existed. A new adversarial regression reproduced that the incomplete Ptolemy empowered soul governor could be falsely marked mechanically ready by a naked `status=ready` edit; a new VERSIONED successor `tools/astrohd/scripts/audit_full_chart_feature_coverage_v02.py` now REQUIRES nonempty registered source ID with nonempty SHA manifest for EVERY ready/derivable field (also handles absent `src` as fail closed). The original migrated `audit_full_chart_feature_coverage.py` and its original tests were restored BYTE-IDENTICAL to their source migration inventory hashes after direct in-place editing failed the two core migration source-integrity tests. Active 2026-11-23 readiness evaluations use v02, and existing verified registered features still pass. Source evidence in [human evaluation admission report](../docs/astrohd/behavioral_source_readiness_and_next_validation_20261123.md), original exact [three frozen input development-only profiles](../tools/astrohd/reference/research/astrohd_behavioral_source_readiness_profiles_20261123_v01.json), [reproducible source-only numeric gate receipt](../tools/astrohd/reference/research/astrohd_behavioral_source_readiness_receipt_20261123_v01.json), reusable [new source-readiness audit](../tools/astrohd/scripts/audit_behavioral_source_readiness_20261123_v01.py), source checker direct test and focused new profile tests. Lesson disposition PROJECT-SPECIFIC RUNTIME FIX, not a new universal rule: UDA already requires exact load-bearing source provenance. No private charts or individual human scores used/published.

**NEXT original owner goal still OPEN:** primary source-bound Ptolemy III.13 governor qualifications and original Lilly p535 strength/aspects/benefic-malevolent + p536 forcible/SX/SY; choose actual source-supported required chart feature set and honestly re-register later derived exact speed/house/latitude coverage, then freeze a non-bespoke human-observable trait/contradiction scoring map BEFORE reading an untouched private consented holdout, with clear full candidate universe/score bounds and nonastrological cross-person null controls. Mechanical admissibility alone cannot authorize ranking people.


## 23 November 2026 — Original first-printed Lilly CVII p535 SECONDARY dignified non-occupant manners participation source-checked on entire original UTC century (NEW)

**Owner root outcome remains OPEN:** no complete historically source-qualified Lilly CVII manners ruler, Ptolemy III.13 soul governor, globally valid non-bespoke Western/HD/multi-system natal human behavior prediction, or independent human outcome evaluation. Historical correction: original **Lilly 1647 first printing p535** (PDF one-based 569, original full page SHA `49efe26a167fcdd6d0f1f08d3c7a69faaf87939b41cab02341ef6dc2500f4708`, full first-edition PDF SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`) explicitly says a planet physically in ascending/intercepted sign is **PRINCIPAL manners significator** but other planets *having dignity at that significator's own zodiacal place* may **PARTICIPATE**. Several primary first-stage planets all remain principal (not double-counted as additional secondary), and other p535 clauses qualify effect by strength, benevolence/malevolence, aspects and luminary fortification. Crucially, an earlier PR32 `S1 sole primary planet` is **NOT synonymous** with a historically total SINGLE participating manners planet. The p535 'dignity at place' application of the five original p104 essential positive rights is a source-conditioned interpretation; other original fortitude/strength criteria and 1647 p536 'forcibly' still unresolved.

**Actually executed full ORIGINAL source SHA-bound finite century:** all **3,506,400 original 15min UTC samples 1926-11-19 to 2026-11-19 exclusive at ONE fixed source-neutral research location**, original 36 Western planet+36 angle/site+36 independent HD lookup binary source SHA256 manifests rechecked, original **288,908 HD structural intervals**, **125** HD root-margin uncertain source clock rows, **5,049** near-horizon uncertain day/night sect rows and conditional Ptolemy four-mode possible common Mercury/Moon source planet **4,553** clocks independently verified. Exact **three** p535 S1 spatial interpretations (ASC sign / actual Regiomontanus first house / ASC sign plus fully intercepted first-house sign) × **three** historically different printed p104-source essential terms (Lilly1647, Loeb Ptolemaic1940, Loeb Egyptian1940) **= 9** labeled participants-set variants. For EVERY primary S1 planet, actual positive domicile/exaltation/day-night triplicity/term/face rights were checked at the primary's exact own zodiacal LONGITUDE; all NON-primary dignity-holder planets become potential SECONDARY participants with distinct roles. An uncertain near-horizon source sect is bracketed as certain if a right exists under BOTH day and night versus possible under EITHER; NEVER pick preferred source tables from private behavioral reports.

**NEW key original-source result:** Under source original Lilly1647 terms, ASC-sign first-stage **1,428,060** clock samples have ≥1 PRIMARY, and **1,423,163** of those (**~99.66%**) also have ≥1 GUARANTEED SECONDARY dignity-bearing planet; of **959,209** clock samples with exactly ONE PRIMARY, **955,956** also have a GUARANTEED secondary. Regiomontanus primary 1,409,411, guaranteed secondary 1,405,303; rising-or-intercepted primary 1,516,373, guaranteed secondary 1,511,309. Under ASC-sign original Lilly terms, source distinct secondary body membership events **3,998,883** across primary-present samples (~2.80 distinct classical secondary bodies per clock sample). Printed Loeb Ptolemaic/Egyptian terms produce similar any-secondary PRESENCE (1,423,142 and 1,421,999 ASC-sign) but different exact planet SETS. Across three S1 spatial readings, **485,527** UTC clocks share EXACT SAME principal membership set; across ALL nine printed term/spatial alternatives **240,348** share identical total participant set without sect-uncertain membership, but only **224,058** share total set AND original primary-vs-secondary ROLES (75,671 independent HD structural interval presence). Of those **223,690** retain at least one SECONDARY. Intersection stable role-and-set with previous four-mode conditional Ptolemy common source clocks = **191** (80 HD states), NOT independent personality accuracy. The distinction primary-vs-secondary is historically material; source-positive rights at another principal's longitude do not appoint a unique final manners ruler and no personal evidence was used.

Full new [direct original first-print p535 source report](../docs/astrohd/lilly_cvii_1647_p535_secondary_dignified_participants_century_20261123.md), exact [primary versus secondary source-register](../tools/astrohd/reference/research/lilly_CVII_1647_p535_secondary_dignity_source_register_v01.json), SHA-checked [source-anonymous full 9-method UTC/HD/Ptolemy numerical aggregate](../tools/astrohd/reference/research/lilly_cvii_p535_secondary_participants_full_century_public_v01.json), reproducible `tools/astrohd/scripts/lilly_cvii_p535_secondary_dignity_participants_century_v01.py`, invented-data regressions and branch-bound active-task acceptance. Original first-edition facsimile and raw full original numeric receipt, owner or third-party natal/birth/interviews/historic personal scores remain PRIVATE; older original public research numbers and individual source outcomes were never overwritten.

**NEXT root task still OPEN:** source-qualify relative primary-vs-secondary manner effect (original first print p535 benefic/malefic, dispositor and aspect requirements and missing p115 full fortitude), original p536 “forcibly” and unresolved SX/SY historical paths, complete Ptolemy III.13 fifth-phase/aspect and sect/contrary testimony; only then preregister and independently test NONBESPOKE chart-to-observable-human traits across the full declared candidate universe against privately consented blinded outcomes and non-astrological baselines. No historical unique natal #1 established.


## 23 November 2026 — FIRST real full-original-CVII ordered S1/S2/S3/SX/SY/S4/S5 stage-and-planet coverage on source-verified century (NEW)

**Owner parent original outcome OPEN:** this is NOT a historically complete 1647 Lilly manners ruler, a full source-qualified Ptolemy III.13 soul governor, a non-bespoke human trait prediction model, or independent participant predictive validation. The original previous PR22–31 methods separately scanned S1 occupant, S2 Moon/Mercury joined, S3 dispositing and SX/SY original-source gaps, and genuine-LATER S4 partile/S5 positive original Mercury/Moon place dignity; this new pass unifies the **entire ORDERED original first-print Lilly *Christian Astrology* III CVII pp535–536 procedure** in **ONE ACTUALLY RUN, source SHA-checked, strict chronological stage-and-provisional-planet engine**, verifying every prior immutable source stage count and labeling historical unknowns rather than converting them into winners. Original full-source 1647 p535/536 facsimiles, p106 partile and p104/p115 dignity/strength source evidence verified, author did not define a unique p536 “FORCIBLY” cutoff. Source 1647 pp178–180 original worked figure directly read (original PDF page212/213/214 rendered SHA `6ac0a509e0bb6b89e8c813e86af2aaa110cd40e66b5da4b0ffa819c668ce4f8a`/`723cfade9026d261b16342958d700e39a0bcd4d4287d4248e44204b286745012`/`c7589432f3a3b38532f3d4e64e485ed040d6df6be74add7357e5c509bb81f480`): Lilly truly sums p104 essential and p115 accidental fortitudes and subtracts debilities, compares daily speed to mean planetary speed, but **that other-chapter worked example supplies NO uniquely source-authorized p536 “forcibly” numerical cutoff**.

**ACTUAL full clock:** original **3,506,400** quarter-hour 1926-11-19 through 2026-11-19-exclusive UTC samples at **ONE frozen reference research location**, all original **36 Western planet +36 source site-angle +36 HD lookup** binary SHA256 source shards checked, independent **288,908** HD structural intervals and **125** near-root clock unknowns, prior Ptolemy possible four-mode common Mercury/Moon leader **4,553** conditional timestamps unchanged. Three competing first-place variants ×2 original p107 moiety envelopes ×2 S2 joined candidate inclusion scopes ×2 original ASC-lord dispositor aspecting ray variants ×2 OTHER traditional planet aspects lord variants ×2 original p106/p536 partile rules **= 96** independent complete ORDERED ORIGINAL-STAGE coverage interpretations, each S5 uses **six** independent three printed term witnesses ×two modern combine-at-Mercury/Moon-places policies. Each source method produces exactly ONE of **11** distinguishable codes: S1 sole PRIMARY; S1 multiple (all retained), S2 sole joined; S2 multiple, S3 ASC lord if DISTINCT actual dispositor sees; SY own-domicile self-dispositor SOURCE UNKNOWN; SX other-aspector without distinct disposing ray SOURCE UNKNOWN; S4 one/multiple geometric possible partile with **historical FORCIBLE strength UNKNOWN**; S5 common strictly unique POSITIVE ESSENTIAL AT MERCURY/MOON PLACES six-witness candidate; or S5 source tie/unknown. No other dignity-bearing p535 participant falsely removed, S1/S2 multi never forced to ruler, S4 geometry never called historically forceful or assigned a final ruler. Source-conditional single-primary candidate only in S1 sole, S2 sole, S3 ASC lord and six-way positive S5; **a source-variant-stable stage does NOT by itself imply a source-variant-stable PLANET**.

**NEW exact numerical source-stability full 96-variant result:** **816,703** UTC samples have **same original stage and same PROVISIONAL single PRIMARY planet across all 96** (142,977 distinct original HD structural intervals); **679,971** have all96 same STAGE but no same single provisional body, and **2,009,726** have differing STAGE/category depending on one of the historic source alternatives. The all96 stage-stable S1 sole-primary cohort totals **462,833** original UTC instants, but **82,533** identify a DIFFERENT planet across rival sign/quadrant/intercepted first-place readings, leaving only **380,300** same S1 primary body. All96 S2 sole and same planet **300,237**; stable S3 real ASC lord **135,214**; stable S5 six-positive Mercury/Moon-place body **952**, together exactly **816,703**. All96 S1 plural **238,507**, S2 plural **155,888** still retain multiple original participants without final strength; all96 own-dispositor SY **36,731**, other-aspector SX **165,651** are explicit HISTORICAL unknowns, and all96 S5 tie/uncertain **661**. All96 geometric possible S4 0 (different any/both source rules prevent stable S4 category), which DOES NOT mean forceful original aspect fails in reality. The prior conditional Ptolemy possible four-mode common 4,553 cohort overlaps all96 same-stage/same-body only **454** UTC timestamps, of which only **52** choose same symbolic planet; shared astronomical source input is NOT independent human behavior evidence.

Original full [ordered source and first-print worked-example study](../docs/astrohd/lilly_cvii_1647_full_ordered_stage_coverage_20261123.md), exact [source/unknown provenance register](../tools/astrohd/reference/research/lilly_CVII_1647_ordered_stage_source_and_uncertainty_register_v01.json), [source-anonymous all96 numerical UTC/HD/Ptolemy full census](../tools/astrohd/reference/research/lilly_cvii_ordered_stage_coverage_full_century_public_v01.json), original SHA-checked runnable `tools/astrohd/scripts/lilly_cvii_ordered_stage_coverage_full_century_v01.py`, invented-data regression and branch-bound source whole-task acceptance. The original first-print scanned book, full private numerical evidence and ALL owner/third-party natal source/chart/interview and historical person ratings remain exclusively PRIVATE, never loaded or published. All previous original public case-independent source mathematical receipts preserved untouched.

**NEXT owner goal still OPEN:** original p115 COMPLETE fortitudes including historically mean motion source thresholds, partile benefic/malefic aspects, Sun visibility/orientation, nodes, fixed stars and historic possible stacking; source-critical adjudication of p536 “forcibly”, p535 secondary dignity-bearing manners participants, SX/SY cases and Luna/Sun qualifiers; Ptolemy III.13 missing original fifth phase/aspect/sect/contrary testimonies; then preregistered non-bespoke HUMAN observable trait scoring over declared full astro candidate universe and independent PRIVATELY consented BLINDED real-person outcomes with chance/non-astro baselines. Partial structural source consensus cannot establish unique natal #1.


## 23 November 2026 — original Lilly CVII p536 S4 possible partile and S5 original 1647 most essential dignity AT Mercury/Moon places, corrected genuine-LATER full source century (NEW)

**OWNER ROOT OUTCOME STILL OPEN**, no complete historical Lilly CVII manners or Ptolemy III.13 soul governor, no non-bespoke full-century human observed-trait scoring or independent private blinded validation. Actual DIRECT original first-edition source Lilly 1647 printed **p106** original rendered PNG SHA `3f68efad136edd40fe4dfdb83f352be5b0aa644f3b2a61fb03739d9940bebb39`, original p536 PDF570 original rendered SHA `4cdd11d5cf468e20f38fed7889e42f2e6298540e05f7f196c9b916e28bb57b24`, original scanned PDF SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`. p106 defines *partill* exact matching numbered degrees in an appropriate traditional aspect vs wider platick. Original p536 requires the partile aspect to Mercury/Luna be *FORCIBLE*, not an automatic strength qualification from source zodiac position. If none partile, the next source candidate is body with most **essential dignities AT THE PLACES of Mercury and Luna**, not candidate's own natal place. Original 1647 first printing p104 five positive dignity points 5/4/3/2/1 already recorded, independent printed Robbins Loeb Ptolemaic/Egyptian 1940 term alternative and two openly researcher-derived SUM vs MAX of place claims; missing receptions and full fortitudes remain OPEN.

NEW actually executed **all 3,506,400 original quarter-hour UTC source times 1926–2026 at ONE fixed research place**, 36 original Western planetary SHA+36 site-angle SHA+36 independent HD source-index SHA, original 288,908 HD structural intervals, 125 near-HD-root unknown clock samples and frozen conditional Ptolemy four-source four-mode possible common-lord 4,553 UTC times. **Corrected original S3 from PR30 is mandatory**: only source class LATER with no first-stage occupant, no Moon/Mercury S2 join, no qualified distinct ASC-lord natal dispositor aspect, NOT self-dispositor SY, NOT third-case other-aspector SX, and NO other planet aspects lord, is source-qualified for later S4/S5. 3 first-stage S1 readings ×2 original 1647 p107 planet moiety envelopes ×2 S2 joined planet narrow/broad ×2 dispositor seeing sign-ray/orb-ray ×2 all-other-aspects ray/body = **48** prior source stage methods; then 2 original any-reference or same-planet-both-reference numbered-degree PARTILE interpretations = **96** eligibility scenarios; each no-geometric-partile S5 crossed with **3 independently printed historical terms ×2 openly researcher-specified two-place score aggregation** = **576** full source/mechanical conditional comparisons. S4 is merely **GEOMETRIC POSSIBLE** because historical *forcibly* not operationally source complete; S5 no partile qualifies only under declared p106 *geometric* interpretation. Multiple qualified S4 bodies all remain candidates; cannot claim full manners ruler from any numerical positive-only S5 source witness.

ACTUAL illustrative Ascendant-sign S1, smaller p107 original moiety, narrow four external joined S2, disposer sign ray, other nonbodily: Genuine new **LATER=16,186** original UTC times. If one body partile to EITHER Moon or Mercury, source-geometric S4 **1,625** (1,591 exactly one, 34 multiple), S5 no geometric partile **14,561** (same five-positive S5 source candidate across all six term/place policies **8,562**, unresolved **5,999**). If strictly SAME planet partile to BOTH, S4 **12**, S5 **16,174** (stable six-source positive candidate **9,499**, unresolved **6,675**). Old previous 96-source study S4/S5 correctly reconstructs by ADDING the original SY *self-dispositor with no-other-aspect* cases that had wrongly been included in old last-stage numbers: former any-partile old S4 **1,769 = 1,625 + 144 SY**, old S5 **15,583 = 14,561 +1,022 SY**; former both old S4 **18 = 12 +6 SY**, old S5 **17,334=16,174+1,160 SY**. Original old outputs UNCHANGED, and their conditional Ptolemy subsets reconciled too.

Across **all 48 historical stage method alternatives**, just **1,823** original UTC samples consistently are **genuinely LATER** (344 independent HD intervals), of which **210** S4 *possible* by EITHER but source S5 by requiring same body to both (60 HD interval set), **0** meet the same planet partile to both, and **1,613** have NO geometric partile to either (321 HD intervals). Among the latter **952** have the SAME strictly unique positive essential-dignity candidate across all SIX historical printed terms/modern place aggregation policies (191 HD intervals), leaving **661** source-tied/uncertain. **0 of all48 genuine-LATER time instants overlap the original 4,553 conditional Ptolemy common-source cohort**; shared sky geometry is NOT independent human prediction and not a true ancient soul governor.

Source research [direct original source/condition report](../docs/astrohd/lilly_cvii_1647_s4_s5_genuine_later_partile_essential_20261123.md), [first-print p106/p536 source evidence and uncertainty ledger](../tools/astrohd/reference/research/lilly_cvii_1647_s4_partile_s5_essential_genuine_later_source_register_v01.json), [de-identified full 576-method finite century original numeric aggregate](../tools/astrohd/reference/research/lilly_cvii_s4_s5_genuine_later_full_century_public_v01.json), new source-hashed full-century runner `tools/astrohd/scripts/lilly_cvii_s4_s5_partile_essential_genuine_later_century_v01.py`, and fail-closed exact original stage-reconciliation gate plus synthetic tests. The source-bound private full original computational receipt, original p106/p536 source facsimiles, owner/third-party chart birth/interview and prior human ratings remain PRIVATE, never read or published.

**NEXT open historical/owner task:** adjudicate original “forcibly” from fuller p115 planetary fortitudes and multiple possible manner significators including p535 secondary dignity claims, solve p536 own-dispositor SY and other-aspector SX with credible historical variants or abstain, Ptolemy III.13 fifth-mode/contrary/sect testimony. Then create predeclared non-bespoke trait-to-symbolic-method mapping and **independent privately consented blinded human observed outcomes** with non-astro baselines and complete candidate coverage. Source rarity does not establish a first-ranked person/chart.


## 23 November 2026 — original Lilly CVII p536 ASC lord's dispositing aspect, OTHER aspect gap and OWN-dispositor ambiguity source-checked across FULL century (NEW)

**Parent root Ptolemy III.13/Lilly CVII and all Western/HD/other astrology HUMAN personality comparison remains OPEN.** Direct original first-edition 1647 *Christian Astrology*, CVII printed **p536**, original image SHA `4cdd11d5cf468e20f38fed7889e42f2e6298540e05f7f196c9b916e28bb57b24`, scanned PDF source SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`, says to take the **ASCENDANT LORD** when no S1 occupant or S2 Moon/Mercury joined planet is eligible, *provided its natal domicile DISPOSITOR beholds it with some aspect*, else “If no Planet aspect him” moves to forceful partile/final dignity source tests. Source text does NOT supply the case **SX** where *a different planet aspects the lord but the actual distinct dispositor does not*. Further newly clarified case **SY**, when ASCENDANT LORD is in its OWN domicile and hence is its OWN dispositor; a planet cannot cast an ordinary distinct-planet aspect to itself, and original text does not clearly prescribe whether self-fortification automatically qualifies or later aspect rules apply. Both remain source UNRESOLVED, not a single appointed ruler.

**Actual NEW source SHA-bound 3,506,400 original quarter-hour UTC sample full 1926–2026 century one fixed research site:** original SHA checked 36 Western planet+36 site-angle+36 HD-index binary source shards, independent HD original **288,908 structural intervals**, **125 HD root-margin sample abstentions**, frozen conditional Ptolemy possible four-mode Mercury/Moon common planet cohort **4,553**, all aligned. Three source S1 spatial interpretations × two original p107 printed lower/upper orb-envelope policies × two narrow/broad Moon/Mercury S2 candidate sets × two *dispositor beholds* definitions (traditional sign ray or orb-near-ray) × two *ANY other classical planet aspects lord* classes (nonbodily rays versus rays including bodily conjunction) = **48 independently source-conditioned p536 stage partitions**. Exact domicile ASC LORD body index, its natal domicile DISPOSITOR body index, and ALL individual OTHER aspecting classical planets computed at each original UTC row. The new exhaustive stage conditions are S1, S2, S3 **distinct aspecting dispositor**, SY **self-dispositor UNKNOWN**, SX **other aspecting planet but no qualifying distinct dispositor UNKNOWN**, and LATER **neither qualifying original aspect**. This is only an original-source manner *stage selector*, not complete historical planet fortitude or empirically supported human traits.

**Illustrative fully declared variant** S1 ASC sign, original smaller moieties, S2 four external, dispositing sign ray, all-other nonbodily rays: prior old six-stage S1 **1,428,060**, S2 **891,641** and S3 **593,535** remain EXACT. Earlier old SX count **575,812** is now separately explained as **486,223** source SX with a distinct dispositor absent but ANOTHER classical planet aspecting the lord, **plus 89,589** SY self-as-dispositor WITH another aspect. Earlier old S4+S5 **17,352** source clock rows now split into **16,186** properly LATER after no qualified dispositor or any-other aspect **plus 1,166** SY self-dispositor with NO other planet aspecting. Overall self-disp SY **90,755**, in neither case should it automatically be forced to p536 later fallbacks. Within SX **86,889** have exactly one other aspecting planet, **399,334** have multiple other classical aspectors. Original prior 96 six-stage source variants and both original different partile readings EXACTLY reconciled for all clock rows **and** original conditional Ptolemy overlaps without overwriting old original historical data.

Across **ALL 48** original stage source variants, **135,214** sampled original UTC instants consistently have a qualified S3 with distinct aspecting dispositor (24,320 HD structural interval set), **36,731** consistently remain SY self-dispositor ambiguity (7,755 HD intervals), **165,651** consistently remain SX other planet/no qualifying dispositor (28,321 intervals), and **1,823** consistently reach LATER (344 intervals). These sets do **not** partition entire 3.5m samples, because S1, S2 or variant disagreement remains elsewhere. Of prior conditional Ptolemy 4,553 shared four-mode source candidates, **five** reach S3 under all48 and **zero** name same conditional planet; shared astronomy is NOT evidence of independent human prediction or fully historical Ptolemy governor.

Source-safe [actual source/century report](../docs/astrohd/lilly_cvii_1647_s3_dispositor_self_other_aspect_full_century_20261123.md), direct first-edition [historical source/policy and split register](../tools/astrohd/reference/research/lilly_cvii_s3_dispositor_other_aspect_self_source_register_v01.json), anonymous [full original numerical census](../tools/astrohd/reference/research/lilly_cvii_s3_original_dispositor_self_other_aspect_full_century_public_v01.json), reproducible `tools/astrohd/scripts/lilly_cvii_s3_dispositor_other_aspect_self_gap_century_v01.py`, branch task and fail-closed original source 96-variant conservation audit + invented tests. Original 1647 scanned facsimiles, original numerical execution receipt and ALL private owner/third-party birth/interview/individual scores remain exclusively in authorized PRIVATE source store. Previous full original source results not modified.

**NEXT historically meaningful in-scope OPEN:** original CVII p536 S4 forceful **partile** to Moon and Mercury and S5 essential dignity rights in Mercury/Moon places only for properly LATER S1/S2/S3/SX/SY source-dependent candidates; do NOT force self-dispositor/SX unresolved cases into these. Other original 1647 accidental fortitude and luminary/secondary dignity participation, Ptolemy III.13 fifth phase/aspect and contrary/sect testimony, genuine full non-bespoke participant-observable traits, entire declared comparison universe and independent blinded/private human validation remain OPEN. No person #1 claim.


## 23 November 2026 — original CVII p536 S2 joined candidates compared by eligible-only partial fortitude across 864 methods, ACTUAL same-UTC century (NEW)

**Root owner outcome remains OPEN:** no fully historical Lilly CVII manners or Ptolemy III.13 soul governor, no non-bespoke full-population HD/Western/other-systems human trait model nor independent behavioral validation. Direct original first-print Lilly *Christian Astrology* p536 (original page render SHA `4cdd11d5cf468e20f38fed7889e42f2e6298540e05f7f196c9b916e28bb57b24`, original PDF SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`) requires Moon/Mercury joined-planet candidates ONLY when the earlier first-stage p535 principal occupant is ABSENT. S2 joined candidates can be several or a single planet joined to BOTH references; the source does NOT authorize choosing the globally strongest nonjoined natal planet nor a particular modern numeric orb or single full manners ruler. Source p535 permits other dignity-bearing participants, original full fortitude and luminary condition remain incomplete.

**New actually executed source SHAs full century:** all original **3,506,400 quarter-hour UTC samples 1926–2026 at ONE fixed research place**, original 36 classical planet +36 site/angle +36 HD source index binary shards individual SHA256 verified, original **288,908** HD structural intervals, **125** root-margin unknowns, **5,049** near-day/night sect abstentions, conditional Ptolemy possible Mercury/Moon four-mode common-candidate cohort exactly **4,553**. Now calculate actual original S2 source-ELIGIBLE joined classical planet identities under **3 original p535 S1 initial place interpretations × 2 original p107 lower/larger printed orbital envelope alternatives × 2 competing narrow-four-external vs broad-all-classical S2 candidate interpretations = 12 S2 qualification methods**, then intersect with ALL **72** previously sourced partial natal essential+house+motion and uncertainty policies. Therefore **864** explicitly named source/method conditional algorithms evaluated on each ORIGINAL UTC source row. For multiple joined bodies, only a strict partial-strength winner whose LOW score bound beats every other ELIGIBLE candidate's HIGH bound with known sect is recognized, unknown motion bounded [−5,+4]. A single qualifying S2 body stays a sole provisional candidate regardless of near-station strength uncertainty. **All several joined bodies continue to be source participants even if a provisional top scorer is found**. No final historical original manners ruler asserted.

**New exact conditional S2 strength result:** **532,695 / 3,506,400** UTC timestamps have the **same STRICT sole-or-bounded-top provisional joined planet under ALL 864 source/method variants**, spanning **68,408 distinct original HD structural intervals**. In the earlier conditional Ptolemy four-source common 4,553 timestamp subset, **299** have that stable S2 candidate, only **83 choose the same body** as conditional Ptolemy and **216 choose a different planet**. This is shared celestial geometry, NOT independent human predictive validation. At original ASC-sign S1, original SMALLER p107 moieties and four-external narrow S2 scope, **707,636** exactly-one S2 candidate instants (always provisionally retained), **184,005** multiple S2 candidate instants, of which **114,090** retain the same STRICT strongest PARTIAL natal planet across all 72 fortitude variants; 69,915 multi remain unresolved, and **1,186,699** S1-empty records also S2-empty must enter later S3. Broader same-source possible classical-body S2 scope: **832,683** sole, **553,051** multiple (of which **370,337** stable all 72), **692,606** zero for S3. Original all twelve S2 zero/sole/multiple and conditional Ptolemy cohort counts EXACTLY reproduced earlier immutable source S2 full-century aggregate. Source moiety, participation, planet scope, HD unknown and privacy boundaries all preserved.

Source-safe [actual 864-scenario integrated S2 report](../docs/astrohd/lilly_cvii_s2_joined_partial_strength_century_20261123.md), original [historical source/limits register](../tools/astrohd/reference/research/lilly_cvii_s2_eligible_partial_strength_source_register_v01.json), [anonymized source numeric receipt](../tools/astrohd/reference/research/lilly_cvii_s2_joined_partial_strength_full_century_public_v01.json), runnable `tools/astrohd/scripts/lilly_cvii_s2_joined_partial_strength_full_century_v01.py`, tests and bounded original-task acceptance guard `tools/astrohd/scripts/audit_lilly_cvii_s2_partial_strength_scope_v01.py`. Original PRIVATE full source execution receipt, first-print source PDF/images and every owner/third-party natal or interview record remain only in authorized private storage; previous public original historical evidence and personal scores not changed.

**NEXT owner original-goal OPEN:** original p536 S3 Ascendant lord and dispositing-planet actual identity/conditional witnessing after S1 and S2 empty, exact historical aspect to lord with separate “other planet aspects but dispositor does not” SX source gap, then S4 forceful partile and S5 true dignity at Moon/Mercury and all competing eligible strength/secondary participation; Ptolemy III.13 fifth phase/aspect and contrary testimonies and independently blinded non-bespoke human trait validation. Geometric rarity never equals a unique natal #1.


## 23 November 2026 — original first-print Lilly CVII p536 S2 Moon/Mercury JOINED candidate identities after S1-empty, full source century (NEW)

**Original owner root O1/S/R remains OPEN** for historically completed Ptolemy III.13/Lilly CVII manners and soul governors, full non-bespoke HD+Western+other-system behavioral scoring and independent PRIVATE empirical human validation. Actual first-edition Lilly *Christian Astrology* 1647 CVII **p536** (PDF one-based 570, original rendered SHA `4cdd11d5cf468e20f38fed7889e42f2e6298540e05f7f196c9b916e28bb57b24`, original full PDF SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`) says **ONLY when NO planet is posited in the Ascendant, observe which planet is joined to Moon OR Mercury**. A planet joined to BOTH is a special source condition; differing manners and strongest lasting longer are not uniquely source-selected from longitude alone. First-edition printed **p107** contains original planet-specific alternative orb moieties, which do not dictate a single historically unique joining width for p536. Original p535 first-stage eligibility stays prior to S2, and prior S1 source results remain unchanged.

**New ACTUALLY executed 3,506,400 original 15-minute UTC sample full-century run at ONE fixed research location:** all 36 original Western planetary +36 angle/site +36 independent HD lookup SHAs verified, original 288,908 HD structural intervals, 125 HD root-margin unknown instants, conditional Ptolemy four-mode shared Mercury/Moon common leader 4,553 source candidate instants. **THREE** prior original S1 spatial scopes (ASC sign, Regiomontanus house, ASC or intercepted sign) × **TWO** original p107 lower/upper printed orb envelope policies × **TWO** candidate inclusion scopes (four external nonluminary Venus/Mars/Jupiter/Saturn versus all other traditional bodies including Sun and conditional mutual Moon–Mercury) = **12** distinct source-sensitive S2 eligibility policies. Instead of old yes/no S2 joining flags, this study computes the actual identities of ALL seven possible joined classical planets, zero/one/several qualified candidates, single planet joined to BOTH Moon and Mercury, and subsequent no-S2 case requiring S3. Every one of the previous standalone five-stage S2 yes/no cohort counts and Ptolemy same-UTC overlap counts EXACTLY reproduces its frozen original source-neutral baseline.

**Source-conditioned example S1 ASC SIGN + original SMALLER printed moieties:** S1-empty originals **2,078,340**; conservative FOUR-external S2 **1,186,699 still NONE (go S3), 707,636 ONE, 184,005 SEVERAL**, of which **34,072** timestamp cases contain a planet joined to BOTH Moon and Mercury. Under broader all-other-classical candidate scope **692,606 none, 832,683 one, 553,051 several**, **80,208** cases have one planet joined to BOTH. Under p107 larger source orb envelope, same S1 mode conservative four external **1,127,396 none / 737,707 one / 213,237 several**; broader seven-body **619,920 none / 839,327 one / 619,093 several**. Such material source variant differences are NOT a trait accuracy statistic. Original conditional Ptolemy common candidate cohort S2 when S1 ASC sign empty: smaller-orb narrow 1,363, broader 2,625 timestamps; same celestial sources, not independent psychology evidence.

All 12 S2 variant source candidate identities, historical source/no-single-orb caveats, original source SHAs and HD/Ptolemy interval structures recorded in [full reproducible source report](../docs/astrohd/lilly_cvii_1647_second_stage_joining_full_century_20261123.md), [source register](../tools/astrohd/reference/research/lilly_CVII_S2_original_1647_joined_candidates_source_register_v01.json), anonymous [full original computational aggregate](../tools/astrohd/reference/research/lilly_cvii_s2_original_joining_full_century_public_v01.json) and [source-bound runnable S2 implementation](../tools/astrohd/scripts/lilly_cvii_s2_actual_joined_planet_candidates_century_v01.py), with exact source baseline scope audit and synthetic tests. PRIVATE original S2 run receipt, original first-edition page images and all personal case interviews/birth records/natal ratings remain strictly private, prior source results and human scores unchanged. Neither S1 nor S2 independently gives a complete *Lilly manner* planetary leader or any validated chart-to-behavior model.

**NEXT OPEN**: actual source-qualified competing partial strength and multiple-influence interpretation among S2 joined planets; then Lilly CVII p536 S3 Ascendant lord/dispositor and other-planet-aspecting-lord ambiguous SX cases, forceful partile/final-dignity criteria and original p535 secondary dignity participation; finally Ptolemy III.13 fifth phase/aspect and contrary testimony, whole-century behavioral scoring with independently blinded consented PRIVATE respondent evidence and nonastrological baseline. No unique natal #1.


## 23 November 2026 — direct original Lilly 1647 CVII p535 S1 actual eligible occupant population before partial strength (NEW)

**Original owner project OPEN:** source-complete Ptolemy III.13 / Lilly CVII planetary governors, Human Design/Western/other-system non-bespoke behavioral scoring and independent validation not delivered. Actually READ first-print Lilly *Christian Astrology*, original p535 (one-based PDF569; full original PDF SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`, direct p535 image SHA `49efe26a167fcdd6d0f1f08d3c7a69faaf87939b41cab02341ef6dc2500f4708`). Original wording permits first-stage occupying planets in ascending sign or intercepted sign, several occupying horoscope all participate in manners, stronger planet's influence lasts longer, luminaries may have weaker generic influence unless fortified, and *other dignity-bearing nonoccupants may participate*. This first-stage qualification **MUST be computed before ranking incomplete partial planetary strength among all seven classical planets**. Source text's later “Horoscope” usage gives an independently retained Regiomontanus first-house alternative to ascending sign or rising sign+fully intercepted first-house sign. Secondary dignity-based participants and true source complete power are not silently removed or assumed.

**NEW actual full source-bound century scan** checked all original **3,506,400 fifteen-minute UTC instants at one declared fixed research location**, individual SHA-256 rechecked **36 planet +36 angle +36 HD join source binary shards**, original **288,908** HD structural intervals and **125** unknown root-margin instants, original near-day/night source uncertainty **5,049** and previous Ptolemy conditional four-mode common candidate **4,553** untouched. Source S1 first-stage 3 independent spatial interpretations × previous 72 fully source-labelled *PARTIAL natal strength* policies = **216** distinct original-space/modern-source-conditioned model comparisons of first eligible planets, using unknown motion interval [−5,+4] rather than false certainty. **Sole** source qualifying occupant counted regardless of incomplete relative strength (luminary and secondary-participation source caveat), **multiple** occupants all retained as source participants and one *partial* strongest only if robust across interval bound against all other ELIGIBLE bodies; **zero** original S1 occupants always proceed to Lilly's *later fallback stages*, not negative human evidence.

**First-stage original UTC-source clock counts** for ASC sign: **2,078,340 no S1 occupant / 959,209 sole / 468,851 several**. Regiomontanus 1st house: **2,096,989 empty / 946,858 sole / 462,553 several**. Ascendant-or-intercepted sign: **1,990,027 empty / 978,162 sole / 538,211 several**. Of multiple occupancies, same strictly strongest partial eligible body across **all 72** source policies: **301,352 / 278,647 / 345,670**, respectively. Total stable sole or qualified partial S1 conditional candidate **1,260,561 / 1,225,505 / 1,323,832**. Across ALL three possible S1 geometry interpretations and all 72 source variants, **582,597** source clock instants identify the SAME provisional S1 body (covering **137,643 HD structural intervals**); **203,403** yield variant-stable S1 bodies within each geometric reading that nevertheless DISAGREE across the three geometric readings. Conditional prior Ptolemy common-candidate **4,553** cohort intersects all-216-agreement S1 at **623** UTC samples, of which **99** choose the same Ptolemy conditional planet. These are clock/source-mechanics only, NEVER 3.5m independently observed people or human trait accuracy.

Full [original primary source report](../docs/astrohd/lilly_cvii_1647_s1_eligible_partial_strength_century_20261123.md); historically bounded [original first-print registration](../tools/astrohd/reference/research/lilly_cvii_s1_1647_source_eligibility_partial_strength_register_v01.json), [deidentified public original numerical receipt](../tools/astrohd/reference/research/lilly_cvii_s1_eligible_partial_strength_full_century_public_v01.json), [source-reproducible S1 stage+fortitude code](../tools/astrohd/scripts/lilly_cvii_s1_eligible_partial_strength_century_v01.py) with synthetic independent tests, and [branch-bound scope acceptance](../tools/astrohd/scripts/audit_lilly_cvii_s1_scope_v01.py) plus stable task record. Original personal natal scores, birth data, questionnaires, interviews, first print facsimile images and original execution receipt remain PRIVATE. Prior public source versions and numeric results preserved.

**NEXT owner task OPEN:** original p535 other nonoccupying planets with dignity in occupant's place still participate; historical source complete fortitude and luminary qualification; actually compute CVII p536 joined-Moon-or-Mercury S2 candidate eligibility for the ~two-million S1-empty source clocks, followed by S3 dispositor/other-planets and forceful partile stages. Ptolemy III.13 actual fifth mode, sect, opposite testimony and source-complete soul governor and all human predictive validation remain OPEN. No natal first-place claim.


## 23 November 2026 — integrated original Lilly natal BODY partial essential + house + motion, exact same-UTC century (NEW)

**Original owner O1/S/R full source-qualified, non-bespoke HD+Western+other-systems HUMAN chart-to-observable-behavior outcome remains OPEN.** A new source-based **actually executed all 3,506,400 original 15-minute UTC sampled instants** (one declared fixed research location, NOT all continuous birth times worldwide) combines the previously SEPARATE original 1647 Lilly essential 5+4+3+2+1 points and detriment/fall/peregrine/strict geometrical possible mutual reception, source p115 natal 12-house accidental fortitudes, and source p115 direct +4/retrograde −5 for Mercury/Venus/Mars/Jupiter/Saturn. **Sun/Moon not graded for direct/retrograde** as original table specifies. The original source categories are summed only into a *partial body-strength* diagnostic: original text DOES NOT make this complete historical planetary fortitude, matter-significator, a CVII “manners” ruler, the CVII separate last-fallback dignity-at-Mercury-and-Moon-places calculation, or a Ptolemy III.13 actual soul governor.

**Actual source-method cross-product = 72**: **three independently printed term traditions** (Lilly original 1647, Loeb 1940 Ptolemaic/Egyptian) × **four visibly different essential/peregrine/possible reception policies** (positive only; plus intrinsic negative; plus possible strict mutual reception clearing peregrine; plus same possible reception retaining intrinsic peregrine) × **two house systems** (originally source-checked Regiomontanus vs cached Placidus) × **three modern engineering station uncertainty tolerances** (0.01/0.02/0.05° per day, not Lilly-authored). Real original **36 Western planetary+36 site/angle+36 HD lookup SHA256 source shards**, independent **288,908 HD structural states**, **125 HD root-margin abstentions**, **5,049 original sect-horizon abstentions** verified. The new engine independently reproduced ALL earlier original source planetary-motion counts at all three thresholds, **1,088,009** instants with any natal classical planet assigned different 12-house between house systems, and **4,553** original Ptolemy conditional four-source-variant Mercury/Moon common candidate instants. Near-station source unclear -> model motion is bounded [−5,+4], not zero-imputed; strict candidate only if lower partial strength beats every other body's upper, and only if day/night sect known.

**New specific result:** **1,677,330 / 3,506,400** samples select the SAME strictly unique natal body *partial-strength* planet across all 72 source/engineered policies, spanning **200,569 HD structural intervals**. Of the 4,553 conditional Ptolemy four-mode candidate samples, **3,057** have an identical 72-policy partial Lilly planet, with **2,039** selecting the SAME planet as the conditional Ptolemy witness and **1,018 DIFFERENT**. At 0.02°/day within the printed Lilly1647 terms and source negative+peregrine/no reception policy, 3,013,806 sample times give unique partial planet under BOTH Regiomontanus/Placidus, of those 2,949,504 SAME and **64,302 DIFFERENT**. If allowing geometrically possible reciprocal-house/exalt reception to clear peregrine, 2,988,802 both unique, 2,922,237 SAME and **66,565 DIFFERENT**. All figures are source-conditioned astronomical method agreement, **not measured natal trait accuracy or real persons**.

Source-safe [integrated executed study](../docs/astrohd/lilly_1647_integrated_partial_fortitude_full_century_20261123.md), [source assumptions/limitations register](../tools/astrohd/reference/research/lilly_1647_integrated_partial_fortitude_source_methods_v01.json), SHA-identical [de-identified full original source aggregate](../tools/astrohd/reference/research/lilly_1647_integrated_partial_fortitude_full_century_public_v01.json), and reproducible `tools/astrohd/scripts/lilly_1647_integrated_partial_fortitude_full_century_v01.py` plus invented-data tests. Actual source-execution receipt, original PDF source images and *all* owner/third-party chart/interview/historical personality evidence remain PRIVATE, never entered the public computation. Earlier original source records and published numbers unchanged. New source method integration is a **completed bounded subtask only**.

**Root research NEXT OPEN:** rebind genuine subject-specific Lilly CVII stage eligibility and which planets qualify as **matter significators**, additional original fortitudes (swift/slow/orientation/aspects/nodes/dated stars) with source-critical rules, Ptolemy III.13 original fifth phase/aspect and contrary testimony, then preregister a full-coverage non-bespoke observable **human behavioral** trait mapping with independently consented PRIVATE test outcomes and suitable baselines. No natal unique #1 or independent astrology predictive validity has been established.


## 22 November 2026 — original Lilly p112 reception/peregrine & p115 negative essential dignities, new natal BODY full-century sensitivity (NEW, source-conditioned ONLY)

**The owner-parent behavior comparison and all historically complete governors remain OPEN** as shown by `state/RESEARCH-COMPLETION-SCOPE.json`. New direct original-first-edition source examination of Lilly *Christian Astrology* printed **p112** (one-based PDF146, page-render SHA `37455e68b9eedcbd46f5819b42a9282eac70b570b351f1bf304b81c94546cda1`) confirms a **reception** requires two planets as *significators of a question/matter* situated in one another's dignities; actual original example Sun Aries / Mars Leo for reciprocal-house relation. The same printed page defines **peregrine** as lacking essential dignity at the planet's **own degree**, giving Saturn 10° Aries peregrine vs 27°/28° Aries in its term, and Sun Cancer. The original first-printed **p115** (SHA `fe75468d8eaf129a1f643d6d652455e81eb95b0aedd3016091e3ce7c204e4aab`) awards domicile OR potential mutual house reception +5, exaltation OR potential mutual exaltation reception +4; detriment −5, fall −4, peregrine −5. An original natal body is not automatically *the significator of the question* simply from its longitude. The historically contested question whether house/exaltation reception lifts the peregrine penalty is preserved as TWO explicit model policies, not silently decided.

**Actual new source-bound 3,506,400 original 15-minute UTC 1926–2026 census:** original **36 planetary +36 site-angle +36 HD-index** shards SHA checked and 288,908 independent HD structural intervals retained with **125 near-boundary HD abstentions**. Full source-neutral natal seven-body own-zodiac-position essential conditions computed across **three independent original printed term tables** (Lilly1647/Loeb-Ptolemaic1940/Loeb-Egyptian1940) × **four separate interpretation policies** (five positive essential only, plus debilities/peregrine no reception, strict reciprocal house/exalt possible receptions allowed to clear peregrine, same possible reception without clearing intrinsic peregrine). Five positive + detriment/fall/peregrine changes the unique top **Lilly1647-source** planet at **59,222 of 2,916,441** cases where both methods select one. Adding strict potential mutual reception changes the top planet at **396,693 of 2,767,742** both-unique cases. This is SOURCE/METHOD sensitivity, NOT personality predictive validity. Across all twelve historic-print/model variants **1,998,041** samples retain a unique SAME partial natal essential body candidate (touching **170,375** HD structural intervals). Frozen original **4,553** conditional Ptolemy four-mode possible shared-candidate instants preserved; 3,711 have a same 12-policy natal body candidate, of which **2,986** choose that same conditional Ptolemy planet and **725** choose different. Shared celestial inputs do not produce independent validation. **5,049** near-horizon sect samples abstain.

**Important category distinction:** This new tally of each natal body's own essential condition is NOT Lilly CVII's earlier final fallback **dignity rights at Mercury and Moon's places**, not complete Lilly's own natal/horary actual reception (valid matter-significators may be absent), not total essential+accidental fortitude, and not Ptolemy's completed III.13 soul ruler. Real original-source p112 reception can involve triplicity, term or face; mixed/other kinds remain unmodeled. True behavioral scoring and independent respondent validation are NOT attempted. No private natal source, user chart, biography, historic prior personal score or interview was loaded.

Public [original p112/p115 research report](../docs/astrohd/lilly_1647_p112_reception_peregrine_full_century_20261122.md), [first-print source/policy register](../tools/astrohd/reference/research/lilly_1647_p112_reception_peregrine_source_register_v01.json), original full [source-neutral numerical aggregate](../tools/astrohd/reference/research/lilly_1647_mutual_reception_peregrine_body_source_century_public_v01.json), reproducible source-bound script `tools/astrohd/scripts/lilly_1647_reception_peregrine_essential_body_century_v01.py` and invented-data regression including original Saturn peregrine and Sun/Mars reciprocal-house examples. Original PDF/page images, original numerical receipt and personal evidence archived only in separately authorized private owner research storage. Prior source results and public numeric aggregates not overwritten.

**Next OPEN:** validate historic selection of actual significators for the matter, mixed dignity receptions vs source p115 house/exaltation scoring, and source-qualified natal body fortitudes including original motion/house and debility comparisons; then Ptolemy III.13 contrary/phase aspects and true complete non-bespoke human trait scorer/independent evaluation. Do not call this partial source model an actual historic unique natal personality rank.


## 22 November 2026 — owner correction: “completed” meant limited stages, overall astrology research OPEN (NEW)

The user correctly challenged repeated claims that astrology research had been “done” while major original-source rules kept surfacing. The correction is formal: **reading/extracting some source chapters was not a complete governing-planet algorithm**; **scanning 3,506,400 quarter-hour UTC instants at one fixed research location was not all possible natal charts, nor a complete trait-scoring comparison**; **source-limited five-positive-dignity, house-only and motion-only candidates are not complete original Lilly/ Ptolemy soul/manners governors**; hosted/unit tests demonstrate bounded method reproducibility, **not actual natal predictive validity**. Original parent O1/S/R source-qualified HD+Western+other systems and independently rated human behavioral comparison remains **OPEN**, and no unique natal #1 is established.

Public human-readable correction and completion history: [Which astrology milestones were actually complete](COMPLETION-CLAIM-AUDIT-20261122.md); new [eight-lane machine-auditable completion-scope contract](RESEARCH-COMPLETION-SCOPE.json), defended by `tools/astrohd/scripts/audit_astrology_completion_scope_v01.py` plus synthetic mutation tests. The completion guard ties exact source claims to actual numerical artifacts and refuses promoting documentary or finite-astronomical coverage into full historical rules or predictions. Earlier numeric source receipts and user-private evidence are unchanged.

## 22 November 2026 — source-limited ORIGINAL 1647 Lilly direct/retrograde full-century motion classified (NEW)

One *real* additional historically sourced computation was completed: Lilly 1647 original p115 direct **+4** and retrograde **−5** accidental-strength component for the nonluminary traditional planets (Sun/Moon special exception). Reused the **actual original 3,506,400** quarter-hour UTC samples, original 36+36+36 SHA-checked Western/site/HD source shards, independent 288,908 HD structural states, 125 near-state-transition HD assignment abstentions and the original source-conditional 4,553 four-mode Ptolemy common candidates. **Original Mercury cached exact speed** was used for all times; Venus/Mars/Jupiter/Saturn signed speeds were reconstructed from adjacent original frozen longitude records with 15-minute centered differences crossing original source shard edges; only the two absolute endpoints and original source-UNSPECIFIED conservative station tolerances 0.01/0.02/0.05° per day abstain. Independent pinned Swiss Ephemeris 2.10.03 exact longitude/speed checks across **1,620** source-control points validated the source geometry and no direct/retro sign mismatch outside near-station bands; full original Mercury speed column also verified for 3,506,398 finite-difference internal samples.

**At 0.02°/day engineering near-station exclusion:** Mercury direct/retro/unknown **2,822,770 / 662,552 / 21,078**; Venus **3,245,489 / 248,704 / 12,207**; Mars **3,164,298 / 314,680 / 27,422**; Jupiter **2,344,807 / 945,094 / 216,499**; Saturn **2,009,399 / 1,066,348 / 430,653**. Multiple planet counts overlap by UTC, not independent human groups. Direct/retrograde are **one original accidental fortitude component**; historical swift/slow, receptions, detriment, fall, peregrine, all early Lilly stages and Ptolemy III.13 opposite/sect/phase testimony remain UNFINISHED. Source-neutral [full method report](../docs/astrohd/lilly_1647_source_motion_direct_retrograde_century_20261122.md), reproducible `tools/astrohd/scripts/lilly_1647_source_direct_retro_motion_century_v01.py`, SHA-matched public aggregated numerical receipt `tools/astrohd/reference/research/lilly_1647_direct_retrograde_full_century_public_v01.json`, and invented-data tests. The original private full receipts, ephemeris files, case charts and interviews remain separate in authorized private research storage.


## 22 November 2026 — ORIGINAL Lilly 1647 p115 house-only accidental fortitude full century, Regiomontanus versus Placidus (NEW)

**Parent O1/S/R full Ptolemy+Lilly+HD behavior-ranked owner outcome OPEN.** Beyond PR21 source-defined five POSITIVE essential dignity rights and PR22 source-gate for actual complete fortitude, a SECOND actually executed, **source-verified 3,506,400 original 15-minute UTC sample scan** now computes the original Lilly *Christian Astrology* 1647 printed **p115 HOUSE-POSITION accidental fortitude only** (original first-print PDF source SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`, p115 PDF149 image SHA `fe75468d8eaf129a1f643d6d652455e81eb95b0aedd3016091e3ce7c204e4aab`). The original p115 house scores by houses 1..12 are **[+5,+3,+1,+4,+3,−2,+4,−2,+2,+5,+4,−5]**; historical house method **Regiomontanus versus Placidus** remains a separately labeled source-sensitive variant, NEVER a chosen final original method. Sun/Moon/Mercury/Venus/Mars/Jupiter/Saturn each assigned one house at each timestamp with original cusp-inclusive semantics; **24,544,800 classical planet-house assignments per house system** checked; original 36 SHA planet + 36 SHA location/angle + 36 SHA HD-source lookup shards independently verified, original 288,908 HD structural states, **125 HD transition-margin abstentions** unchanged. No natal, survey, correspondence, interview or behavior evidence loaded.

**NEW actually computed original source mechanics:** At **1,088,009 / 3,506,400 UTC timestamps**, at least one classical planet belongs to a DIFFERENT house across Regiomontanus and Placidus. Actual first-house any-planet presence **1,409,411 Regiomontanus vs 1,407,259 Placidus**, differing as previously independently certified at **84,004** timestamps. Ranking ONLY the original p115 **one house-point component**, Regiomontanus yields **1,501,326** strictly unique maximum-score planets, Placidus **1,500,814**. Both source systems agree on a strictly unique house-only planet at **1,354,001** UTC times, disagree at **23,729**, and at least one system ties/lacks a strict unique maximum at **2,128,670**. These partition the full clock. They are NOT complete essential+accidental planetary fortitude, true Lilly manners ruler nor human psychological evidence, and house-only maxima cannot be promoted to actual governor. The broader 12-house source-convention disagreement is much larger than first-house-presence-only mismatch.

**Exact same UTC cross-check:** The earlier conditional **4,553** four-variant Ptolemy Mercury/Moon common four-mode possible-leader samples remain unchanged; within them Regiomontanus/Placidus both uniquely agree on the house-only maximum planet for **1,776** sample instants (touching **377 HD structural intervals**) and differ for **49** sample instants (touching **45 distinct HD intervals**); remaining **2,728** have no strict unique house-only leader under at least one source system. These numbers are astronomical source alternatives and have NO human natal #1 or predictive interpretation; neither Ptolemy's actual soul governor nor complete Lilly's merits are solved.

Source report: [Original 1647 p115 actual 12-house accidental one-component comparison](../docs/astrohd/lilly_1647_original_house_accidental_strength_century_20261122.md). Public source ledger `tools/astrohd/reference/research/lilly_1647_house_accidental_fortitude_source_register_v01.json`; runnable full original-century source SHA-checker `tools/astrohd/scripts/lilly_1647_house_accidental_fortitude_century_v01.py`; exact source-bound source-neutral anonymous aggregate `tools/astrohd/reference/research/lilly_1647_house_accidental_fortitude_full_century_public_v01.json` and synthetic tests (all 12 cusp arcs, exact boundary wraps, full 3.5m denominator, earlier first-house 84,004 differences and no personal records). All private input binaries, exact execution receipt, source PDF pages and earlier individual charts remain ONLY in authorized private archive.

**NEXT still-open historic ruler tasks:** source-bound remaining p115 motion/retrograde, swift/slow thresholds, planetary receptions and debilities, node/stars, orientation and solar condition; full Lilly S1–S4/SX original strength and competing testimony and Ptolemy III.13 fifth mode; true non-bespoke observable human chart-to-behavior scoring with full declared century candidates and independent private outcome validation, or a justified source-incomplete/ambiguous abstention. No unique highest-rank natal chart is established by mechanical house score.


## 22 November 2026 — original Lilly 1647 p.115 accidental fortitude and full essential debility source-coverage correction (NEW)

**Parent owner outcome O1/S/R remains OPEN:** no historically complete Ptolemy+Lilly governing-planet selection, full HD+Western non-bespoke behavioral score or independently validated human natal #1. Immediately after merged PR #21 original 1647 positive five-dignity points and full 3,506,400 same-UTC S5 source-bound scan, direct visual inspection of Lilly **original 1647 printing p115** (source scanned PDF one-based 149) and context p116 (PDF150) disclosed a fuller **fortitude and debility** table with numeric **mutual reception by house/exaltation, detriment, fall, peregrine, house location, retrogradation, speed, orientality, combustion/Sun beams, benefic/malefic aspects, lunar nodes and epoch-sensitive stars**. Original page 115 rendered source SHA `fe75468d8eaf129a1f643d6d652455e81eb95b0aedd3016091e3ce7c204e4aab`; original p116 SHA `7e893801999b5d221addb3b7f5a8ac021bf229fa707d09945ddcfa3359b9894c`; full first-print source PDF SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`. These direct image source files remain only in authorized PRIVATE historical-source archive.

**Important source-scope correction:** The PR21 reported **9,089 source-robust strictly unique candidates** in a fixed Lilly S5 branch is valid ONLY for **five POSITIVE essential components** (domicile 5, exaltation 4, sect-triplicity 3, terms 2, face 1) and its three original printed terms x two researcher-disclosed Mercury/Moon-place combine policies. It **DOES NOT** constitute *complete* Lilly 1647 essential-dignity adjudication because p115 includes **reception +5/+4 and detriment −5, fall −4, peregrine −5**; it certainly does not include accidental strengths and penalties. Earlier source result, original aggregate SHA `e095a691b0c2d9f92c657bcf8a73a13144ff5b8d62f513dd5454852275d78467`, 3,506,400 original quarter-hour UTC samples, 288,908 exact HD states, 125 transition-margin abstentions, and conditional 4,553 Ptolemy four-mode shared candidates remain mathematically UNMODIFIED. This follow-up is a direct **source-coverage audit**, **not** another executed century candidate scoring or a revised personal ranking.

**Verified new source inventory/gate:** Directly inspected p115 and p116; registered **39** distinct original first-print scored fortitude/debility rows in `tools/astrohd/reference/research/lilly_1647_accidental_fortitudes_debilities_source_coverage_v01.json`, with source hashes, numeric signs, missing data, and ambiguous glyph entries honestly left unscored. Required astronomical data **not** all in existing source-neutral cache: seven planetary longitudes plus ONLY Mercury's speed, site ASC/MC/cusps/solar altitude; full other-body speeds, nodes, epoch-correct fixed stars, solar thresholds and source-qualified house conventions needed for an original complete fortitude ranking. Fail-closed gate `tools/astrohd/scripts/audit_lilly_1647_accidental_strength_admission_v01.py` refuses fake full-historical-ruler or human-accuracy admission and checks old receipt SHA; synthetic tests require source-row, score-sign, original page and identity preservation. [Original first-print source and scope report](../docs/astrohd/lilly_1647_original_fortitudes_debilities_source_coverage_20261122.md). No personal natal, interview or private evidence has been published; prior test outputs preserved and unmatched details abstain.

**NEXT owner-root action:** separately source-verify and obtain missing motion and other ancient fortitude inputs with a pinned ephemeris, reconstruct plus/minus candidate strength with source-defined scope and honest unknowns, and settle original Lilly CVII prior-stage unresolved fortification and Ptolemy III.13 sect, phase and contrary testimony. Only then attempt the preregistered full-century **human-behavioral** matching and independent validation; original sources may justify no unique winner.


## 22 November 2026 — original Lilly 1647 p101–105 five essential dignity point values and independent terms table; completed full final fallback (NEW)

**Root O1/S/R owner goal OPEN:** the full source-qualified non-bespoke Ptolemy–Lilly–HD chart-to-observable-behavior prediction/rank and private independent human validation are NOT complete. New primary historical advance: actually visually inspected the first 1647 printing of William Lilly, *Christian Astrology*, chapter XVII, **pp101–105**, chapter CV **pp531–532** and manners chapter CVII **p536** (original PDF SHA256 `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`, printed +34 one-based PDF mapping). These source pages **explicitly specify 5 domicile / 4 exaltation / 3 sect triplicity / 2 term / 1 face essential-dignity points**, and a complete original 12-sign zodiac term and decan table headed “according to Ptolomy.” This first printing's term positions are **NOT identical** to the separate 1940 Loeb Ptolemaic or Egyptian term tables already encoded. Original first-print source table is separately transcribed and tested, not silently substituted for another edition. Lilly CV p531–532 reports a Greek custom of ruling by dignities in Moon/Mercury places, but personally favors **essential AND accidental strength**, angularity and qualitative mixtures; CVII p536 is a later fallback specifically comparing essential dignities at Mercury/Moon places. Planetary accidental power and strength/priority unresolved; do NOT claim a unique historical manners ruler.

**Actual NEW full century exact same-instant source computation finished:** All **3,506,400** 15-minute 1926–2026 UTC samples, the original SHA-pinned **36 planet +36 site/angle +36 HD indexed** shards, 288,908 independent HD structural intervals and **125 near-HD-transition abstentions** source reverified. At Moon's longitude Lilly's 1647 original terms differ from Loeb's 1940 Ptolemaic printed terms at **818,854** timestamps, at Mercury's at **832,853**; vs Loeb Egyptian term table **1,705,152 Moon** and **1,744,068 Mercury**. Three historically independent printed term schemes × two explicitly *unlicensed as unique* place-combination policies (**sum of dignity scores at Moon and Mercury** vs **strongest of two places**) were applied ONLY to the final S5 stage of all **96** previously verified Lilly source-conditioned six-stage models. Every earlier S5 total and same-time Ptolemy common-candidate reference was independently checked against frozen prior public receipts; no case record, interview or private natal evidence entered.

**Source-conditioned representative S5 branch** — ASC sign, original small joining moieties, four external joined, dispositor-sign ray, Moon OR Mercury partile, all-other-planet rays-only: **15,583 S5-eligible UTC samples**. Using original 1647 terms and *sum* of Mercury/Moon essential points, **13,825 strictly unique candidate / 1,744 tied / 14 near-sect-unknown**; using original table and *max* of the two places, **12,894 unique**. Only **9,089** have the **same unique candidate** under all **3 printed term schemes × 2 place-combination policies**, spanning **1,562 distinct HD structural states**. The previous conditional Ptolemy four-source-variant four-mode Mercury/Moon common candidate cases remain **4,553** across whole century; only **23** of those reach this particular Lilly S5 source branch, and all 23 happen to retain a common strictly unique *essential dignity candidate* across six comparison policies. These are NOT true Ptolemy soul governors nor source-complete Lilly manners rulers or validated human personality matches. Across all 96 source-conditioned S5 branches, eligible counts range **2,754–137,590**, source-consensus dignity candidates **1,675–77,493**; source choices can radically change final eligibility and no unique owner natal #1 is warranted.

Source-safe [full research report](../docs/astrohd/lilly_1647_essential_dignities_original_table_full_century_20261122.md), source-first-edition hash/critical-scope register `tools/astrohd/reference/research/lilly_1647_original_five_dignities_and_terms_source_register_v01.json`, runnable original source reproduction `tools/astrohd/scripts/lilly_cvii_original_essential_dignity_final_fallback_century_v01.py`, exact SHA-matched anonymous source-neutral aggregate `tools/astrohd/reference/research/lilly_cvii_original_essential_dignity_final_fallback_public_v01.json`, and synthetic regression tests including a causal 8-bit zodiac sign multiplication overflow fix. All scanned first printing pages, private source-execution receipts and personal case/response/chart scores remain in authorized PRIVATE research storage. Earlier public source reports and historical scores left unchanged.

**Next historically defensible continuation:** source-specific complete accidental dignity, fortification/sect/angulation, explicit equality/dominance/tie arbitration for earlier Lilly stages, Ptolemy III.13 fifth-mode and contrary testimony (Wolf 1559 original commentary's 15-degree/speed meaning unresolved), plus a preregistered non-bespoke behavioral feature/observable and whole-century candidate comparison with honest abstention and private independent human criterion, rather than escalating geometric rarity to personality prediction.


## 22 November 2026 — original Wolf 1559 Greek/Latin p51 “15 parts” commentary directly examined (NEW)

**Owner's parent goal Ptolemy III.13+Lilly CVII historically source-qualified chart-to-behavior and entire same-instant century comparison remains OPEN.** The earlier original 1940 Robbins Loeb editor footnote 129 cited an anonymous commentator in **Wolf 1559 p51** as the origin of a **15° maximum**, but until this pass only the editor's statement had been examined. Now **Wolf's actual original 1559 Basel printed Greek-plus-facing-Latin pages 50–52** were obtained from the authoritative [Ptolemaeus Arabus et Latinus critical bibliographic collection](https://ptolemaeus.badw.de/print/11/2/51), directly visually inspected, and individually SHA-256 hashed. Exact original edition images: p50 `a9ba1c57fbe357245952b51519fbcde00f04c0da1110449c5fca65ac1936d209`, p51 `1996a430eb23ee1fa443dc67deccfc7e0dae77c3e6d58b28e6dc0a6db350db9a`, p52 `0bd016f77498947ca62278295540cf97f16ce4650a35440f543b6dfe3a32f48a`. Source scans remain locally archived PRIVATE, not duplicated in public Git.

**Important historical qualification:** The original Wolf 1559 p51 Latin *“Modo ne longo intervallo distent”* discussion **mentions fifteen zodiacal parts** (short text **“sed ad minimum à 15. partibus”**) **AND also explicitly distinguishes slow and fast planets** (**“tum tardarum, tum velocium”**). Original Greek stands alongside and was visually inspected but not independently fully translated or compared across manuscripts. The printed Latin **“ad minimum” versus Robbins editor's later “maximum” gloss needs philological adjudication**; neither supplies Ptolemy's OWN numeric orb. Adjacent p50 includes speed-relative examples with 2, 3, 5 zodiacal parts, not a single universal planetary-pair interval. Source-layer order is **Ptolemy original I.24: small unspecified interval**, **ancient anonymous commentary as printed by Wolf 1559: 15 parts qualified by relative speed and editorial manuscript selection**, **Robbins editor 1940: reported “maximum 15°”**, **our modern 1/3/5/10/15°: explicitly ENGINEERING sensitivity choices**. The author/editor/context must never be collapsed into one historical rule. PAL confirms Wolf used a late Munich BSB Gr.59 manuscript and that critical edition remains in preparation; surviving independent manuscripts are NOT collated here. There is no adopted historically unique fifth-mode numeric orb or Ptolemy governor.

**No needless numerical rerun:** The already genuine **3,506,400 original quarter-hour UTC 1926–2026 samples**, original 36+36 Western SHA source-bound shards, separate 36 HD lookup shards, **288,908 HD structural intervals/125 root-margin abstentions**, Ptolemy conditional 4,553 shared-four-mode candidate samples, certified body-latitude 1/3/5/10/15 screen, and new Lilly CVII six-stage 96-variant census ALL remain original-valid *for their declared source and engineering variants*. The new philological evidence changes source attribution and blocks falsely asserting 15° as the original universal Ptolemaic maximum, **not** the underlying astronomy or actual human behavioral prediction. No personal natal evidence or historic original scores were changed.

Public source report: [Wolf 1559 p50–52 original commentary Greek/Latin collation](../docs/astrohd/ptolemy_i24_wolf_1559_original_commentary_orb_adjudication_20261122.md). Versioned full source-adjudication register `tools/astrohd/reference/research/ptolemy_iii13_five_domination_mode_source_adjudication_v04.json` retains *all* previous v03 evidence and links original full-page image hashes, without overwriting v03. Fail-closed `tools/astrohd/scripts/audit_ptolemy_wolf1559_source_adjudication_v01.py` and synthetic regression tests require Ptolemy own orb to stay **UNSPECIFIED** and historically different testimony classes to remain independent.

**Remaining original owner O1/S/R:** Qualified Greek manuscript collation/translation and whether speed-dependent distance rule can be made algorithmic without inventing cutoff; Ptolemy III.13 sect/fortification and contrary testimony, Lilly original manners significator with unresolved dispositor/other planets and final dignities; non-bespoke preregistered source-to-observable-behavior mapping applied to *all declared same-instant century candidates* and independently checked human evidence, or a defended no-source-unique-rank conclusion. **No participant-specific first-place human chart or predictive accuracy established.**


## 22 November 2026 — original Lilly CVII p536 other-planet-aspecting-Ascendant-lord SOURCE GAP computed across full century (NEW)

**Owner's original O1/S/R full source-qualified Ptolemy+Lilly+HD chart-to-behavior comparison remains OPEN.** Direct original first-edition Lilly *Christian Astrology* Book III, CVII **p536** (source SHA `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`, scanned PDF one-based 570) states the Ascendant lord must be beheld by its DISPOSITOR, then says **“If no Planet aspect him”** before the forceful partile fallback. A third case had remained unmodeled: *some OTHER planet aspects the ASC lord but the dispositor does not*. The text does NOT unambiguously select a manners ruler for this case. New source-conditional **SX abstention** separates it from the earlier R4 partile and R5 last-dignity candidates, while preserving the older five-stage historical outputs exactly.

**Actual full century, independently source-aligned:** Reused authentic 3,506,400 original 15-minute UTC clock timestamps (1926-11-19 inclusive to 2026-11-19 exclusive), SHA256 rechecked original 36 Western planet +36 site/angle +36 HD lookup binary shards and certified original 288,908 HD structural states. **125 near-state-transition HD clock samples remain unresolved**, never imputed. Evaluated **96 independently labeled source branches** = 3 first-stage sign/Regiomontanus/sign+intercepted interpretations × 2 source original smaller/larger orbital envelopes × 2 joining-source scopes × 2 dispositor-beholding geometries × 2 partile-Moon/Mercury meanings × 2 broader-any-other-planet aspect geometries (rays-only; rays plus source moiety-qualified bodily conjunctions). The original 48 five-stage source variants are exactly recounted and compared to the old frozen aggregate for every original row. No human-profile or natal datum was loaded.

**Strong historical-method sensitivity, one fully declared comparable branch:** With ASC sign, smaller 1647 orbs, four external joined planets, dispositor sign-ray and Moon OR Mercury partile, original five-stage geometric cohort **1,428,060 / 891,641 / 593,535 / 88,670 / 504,494** splits under broad-literal **rays-only** to **S1=1,428,060, S2=891,641, S3=593,535, SX=575,812, S4=1,769, S5=15,583** (still sums 3,506,400). Under rays **plus bodily** SX=585,966, S4=867, S5=6,331. Original strength and any source-based one-planet selection remain UNSCORED; these are conditional geometrics and the broad reading is not affirmed as historically unique.

**Exact same-instant Ptolemy/HD overlap recomputed:** Prior four-source-variant Ptolemaic *conditional possible shared four-mode Mercury/Moon leader* remains **4,553** (NOT source-complete soul governor). In the same Lilly branch as above, older five-stage Ptolemy allocation **1,746 / 1,363 / 772 / 88 / 584** becomes **1,746 / 1,363 / 772 / SX=649 / S4=0 / S5=23** under rays only; rays+body **1,746 / 1,363 / 772 / SX=664 / S4=0 / S5=8**. Rays-only Ptolemy SX occupies **116 distinct HD structural intervals**, rays+body **121**, not 116/121 distinct persons or validated matches. Existing source-normalized 3-degree Ptolemy latitude-certified 162-UTC-sample study is a separate earlier sensitivity, not a jointly multiplied likelihood.

Public original-wording register [Lilly CVII all-planet source branch](../tools/astrohd/reference/research/lilly_cvii_all_planet_aspect_source_adjudication_v03.json), [full original-source comparison report](../docs/astrohd/lilly_cvii_all_planets_aspecting_asc_lord_full_century_20261122.md), SHA-reproduced anonymous [full numerical aggregate](../tools/astrohd/reference/research/lilly_cvii_all_other_planets_full_century_public_v01.json), runnable script `tools/astrohd/scripts/lilly_cvii_any_planet_aspecting_asc_lord_century_v01.py` and invented-data source tests. All original page images, source-bound execution receipts, private interviews/birth records and old individual scores remain exclusively in the authorized PRIVATE store, and earlier public historical source versions/results remain untouched.

**Next owner O1/S/R safe in-scope work:** Resolve competing original Ptolemy governor strength and testimony, Lilly essential dignities and fortification, multiple simultaneous aspects and “and/or” in the partile criterion, Wolf's anonymous original phase commentary; then define an independently auditable, NONBESPOKE observable trait map and compare all declared same-time century candidates or defend a historically underdetermined abstention. No synthetic astronomical rarity substitutes for actual psychological predictive validity or a unique natal #1.


## 22 November 2026 — original Lilly 1647 partile/platick source rules and full same-instant Ptolemy/HD ordered fallback (NEW)

**Owner's original O1/S/R complete source-qualified human chart-to-behavior ranking remains OPEN.** A new **direct original-1647 page-image reading** of Lilly's printed *Christian Astrology* **pp.106,107,110** (one-based scanned PDF 140,141,144; original scanned PDF SHA-256 `2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b`) establishes **Partile** as an exact-numbered-degree traditional aspect, **Platick** as a ray accepted within the planets' moieties (half the SUM of their orbs), and **Lilly's own explicitly alternative planetary orb table**. This materially corrects the impression that no source-based candidate conjunction distances can be computed: CVII itself gives no unique numerical joining orb, but the SAME original book specifies general orb options. Preserved two **componentwise bounding bundles**: Sun 15/17°, Moon 12/12.5°, Mercury 7°, Venus 7/8°, Mars 7/7.5°, Jupiter 9/12°, Saturn 9/10°. Their mixed historical choices, `partile` minute rules, conditional “forcibly” strength, and the original CVII sign/house wording remain unresolved; previous 1/3/5/10-degree engineering studies are preserved unchanged.

**Two genuine full-century computations, source-hash checked:** All **3,506,400 original exact-UTC quarter-hour timestamps**, the original 36 planet/36 site shards, and the original certified **36-HD-join-shard/288,908-HD-interval** structural cache were revalidated, with **125 HD transition samples left unresolved**. Using **Ascendant sign**, **four external joined planets**, **dispositor seen by sign aspect**, and **Moon OR Mercury source-numbered-degree partile**, Lilly's smaller-orb geometry partitions all clock instants: **1,428,060 first-stage / 891,641 joined / 593,535 dispositor-aspect / 88,670 partile / 504,494 still later-dignity-unresolved**. The larger original printed-orb variant instead produces **1,428,060 / 950,944 / 565,796 / 84,473 / 477,127**, increasing joining-stage membership by **59,303 instants**. All THREE first-stage variants (ASC sign, actual Regiomontanus first HOUSE, ASC sign OR fully intercepted first-house sign), external-four versus broader seven-body joining, two dispositor-beholding geometries and Moon AND/OR Mercury numbered-degree partile are independently enumerated and source-labelled; no final Lilly manners significator is assigned.

**New exact same-instant Ptolemy/Lilly/HD comparison:** The previously source-preserved conditional, all-four historical-variant Ptolemy four-mode common Mercury/Moon candidate filter reproduced its expected **4,553 exact UTC samples** (no HD transition-boundary records imputed). Under the narrower Lilly source case above, these 4,553 divide **1,746 / 1,363 / 772 / 88 / 584** in Lilly's five respective stages, with **300 / 198 / 148 / 20 / 107** distinct HD intervals represented *within* those stages. The HD intervals can overlap across stages; only per-time stage counts form a partition. Under Lilly's larger orb bundle, the same UTCs divide **1,746 / 1,393 / 756 / 85 / 573**. Alternative sign/house and AND/OR readings can change an individual stage; this is historical astronomical model sensitivity, **not evidence of independent psychological prediction or a unique natal #1**.

Source-qualified public report: [Lilly's original 1647 moiety/partile and full century](../docs/astrohd/lilly_1647_original_orb_moiety_partile_full_century_20261122.md); source original-page hash/provenance ledger `tools/astrohd/reference/research/lilly_cvii_original_moiety_source_variants_v01.json`; source-only re-run script `tools/astrohd/scripts/lilly_cvii_ptolemy_same_instant_ordered_fallback_v02.py`; public de-identified exact-source aggregate `tools/astrohd/reference/research/lilly_cvii_ptolemy_same_instant_ordered_fallback_public_v02.json` and invented synthetic tests. All raw numeric source receipts, directly rendered original page images, prior case/HD scores and private birth/interview evidence remain in authorized PRIVATE storage. Prior historical source reports/registries have not been edited.

**Explicit additional original-source limitation:** CVII p536 additionally says “If no Planet aspect him” after the specific dispositor qualification, potentially including OTHER planetary aspects to the ASC lord. Those alternative R3/R4 gates were NOT computed; all five-stage outputs are conditional procedural sensitivities, not the final historical algorithm.

**Remaining actual owner gap:** QUALIFY a true Lilly manners significator using source-backed relative fortification, dignities, sect/dispositor and partile strength; Ptolemy's phase/aspect/contrary testimony and original Wolf commentator alternatives; construct the actual source-qualified non-bespoke chart-to-observable-behavior rule set and evaluate **ALL declared same-time century candidates** against private independent human evidence, or issue a defended nonunique/abstention result rather than an arbitrary top chart. Synthetic/geometry counts do not satisfy the human behavior ranking goal.


## 22 November 2026 — original Lilly 1647 direct first-print collation, Ptolemy I.24 actual latitude source correction (NEW)

**Owner research O1/S/R still OPEN.** Original 1647 William Lilly *Christian Astrology* III CVII physical **pp.535–536** were for the first time actually visually inspected in the preserved Wellcome original 894-page scanned book, original PDF SHA-256 **2cb53e20e122ffc6e47917ba10241f6c49687cd7a4696f3b5db655a2a1aab28b**, p535 one-based PDF 569, p536 PDF570. The 1647 first printing **CONFIRMS** the exact qualifying phrase **“Sign ascending, or which is intercepted”**; p536 additionally confirms fallback joining Moon or Mercury, conditional ASC lord/dispositor aspect, partile and essential dignity/fixed-star qualifications. Therefore the earlier Regiomontanus-only interpretation is source-unjustified, although all old house results remain mathematically intact. Sign vs house/horoscope and quantitative strength arbitration remain historical variants.

Original **1940 Robbins Loeb printed Greek I.24 p112 and English pp113/115**, printed Greek/English III.3 and English III.13 direct page images were also read, source SHA-256 **10b44f40e47409215aa3d6c4ec2863ebc3982b81d33b4d4e5e2a065761ab7fec**. Bodily Moon or Mercury contacts need compatible ecliptic latitude side, while nonbody rays do not; anonymous commentary 15° is NOT a Ptolemy-authored orb. Source zodiacal precedence and sampled-velocity approach are distinct methods (they happened to agree at all now-qualified original-grid witnesses).

**New actual complete declared century computation:** all **3,506,400** original quarter-hour UTC instances source-shard SHA-256 rechecked, all 36 HD join index shards and 288,908 structural intervals reverified with 125 HD-boundary unresolved instants. Separately hash-pinned strict Swiss 2.10.03 `sepl_18.se1` and `semo_18.se1` calculated LATITUDE for **248** selectively source-qualified timestamps, observed max old longitude difference **1.363e-7 degrees**. All-four source-variant 4-mode Mercury/Moon common leader remains **4,553** samples. After actual SAME-ECLIPTIC-SIDE body validation, 1/3/5/10/15 degree SOURCE-UNSPECIFIED sensitivity yields **15 / 162 / 270 / 658 / 1,027** candidate dual witnesses versus previous nonbody-only 15/115/200/575/944. At 3° **3 of 165** wider longitude-only possible candidates fail the bodily latitude side, yielding **162 matching UTC instants across 19 distinct HD intervals**. At 15° 165 of 1,192 possible are excluded, leaving **1,027 across 123 HD states**. All thresholds are exploratory, not original Ptolemy source orbs. No human character prediction is validated; no actual Lilly manner ruler or Ptolemy soul governor selected. Neither these counts nor the prior sparse rules supports an actual #1 natal personality rank.

**Saved and verified on active public canonical branch:** [full original 1647/1940 print and latitude report](../docs/astrohd/lilly_1647_ptolemy_i24_original_print_latitude_20261122.md), source provenance/variant register `tools/astrohd/reference/research/ptolemy_lilly_original_print_and_latitude_source_adjudication_v02.json`, SHA-confirmed source-neutral aggregate `tools/astrohd/reference/research/ptolemy_i24_source_bound_latitude_and_phase_public_v01.json`, runnable full century `tools/astrohd/scripts/ptolemy_iii13_latitude_certified_same_instant_century_v01.py` and synthetic tests. Source-bound input files, page renders, private previous personal research and exact scan receipts are retained only in authorized private archive; no private natal or respondent data in public.

**Next OPEN:** original source numeric strengths and competing testimony, original Moon lunar application/phase ambiguity including Wolf manuscript, Lilly dignities/joining/partile/fixed-star arbitration, then a non-bespoke source-qualified behavioral feature model with honest abstentions, the entire declared candidate universe and independent empirical verification. Existing old case scores stay unchanged.


## 22 November 2026 — Ptolemy original-source voting/phase, Lilly sign-language correction, exact HD same-UTC full century (NEW)

The **full declared finite** century comparison has now been executed at all **3,506,400** original quarter-hour UTC source timestamps, joining all 36 hash-checked planet and 36 angle shards with the separately certified **288,908-interval HD** structural index. HD join original source/36 shard SHA-256 and 512 earlier production-source parity controls verified; **125 HD transition-margin instants abstained**. This is a complete SOURCE-QUALIFICATION/GEOMETRY comparison on the declared sampled clock, NOT all continuous births nor a complete behavioral ranking.

Ptolemy *Tetrabiblos* III.2/3/13 and I.24 **does not uniquely specify a numerical fifth-mode phase/aspect vote, orb, planetary strength or contrary testimony arbitration**. Two Loeb printed term traditions crossed with primary vs multiple co-ruler triplicity produce 7,058 / 11,880 (Ptolemaic) and 8,222 / 13,878 (Egyptian) same Mercury/Moon four-mode leaders resistant to a **hypothetical single extra fifth vote**. Only **4,553 timestamps (557 HD intervals)** preserve the same conditionally robust lord under ALL four variants. Further experimental simultaneous non-conjunction aspect/ray screen leaves **115 timestamps (15 HD intervals) at 3°**, **944 (116 HD intervals) at 15°**. 1/3/5/10/15° are engineering tolerances, NOT historical orbs; lunar applying/separating derivative is approximate and bodily conjunction lacks required latitude checks. No actual historical Ptolemy soul governor or predictive human trait was assigned.

**Correction to the earlier Lilly CVII 'house replaces sign' attribution:** Modern reproduced original chapter p.535 expressly begins with a planet in the **“Sign ascending, or which is intercepted”**. Our previously valid Regiomontanus first-HOUSE census does NOT uniquely settle this textual rule. Three first-stage interpretations were separately computed on the SAME full UTC grid: **ASC sign** 1,428,060, **Regiomontanus house** 1,409,411, **ASC sign OR fully intercepted first-house sign** 1,516,373. The exact 1647 Wellcome first printing pp.535–536 remains **uncollated**; original dignity, conjunction priority, partile and fixed-star qualifications remain open. The old house geometry/result is retained, not rewritten.

**Cross-system joint classifications at identical instants:** Ptolemy 4,553 all-variant robust conditional four-mode cases overlap the Lilly ASC-sign branch in **1,746**, first-house branch in **1,920**, and sign-or-intercepted branch in **1,865** cases. These are mathematical overlapping classifications, not independent personality evidence, and no personal birth/experience input was used.

Public source-checked report: [Ptolemy–Lilly–HD same-instant census](../docs/astrohd/ptolemy_lilly_hd_same_instant_century_source_arbitration_20261122.md). Immutable source-neutral aggregate `tools/astrohd/reference/research/ptolemy_lilly_hd_same_instant_public_census_v01.json`; independently versioned historical variant ledger `tools/astrohd/reference/research/ptolemy_lilly_original_wording_source_variants_v01.json`; actual full century runner `tools/astrohd/scripts/ptolemy_lilly_hd_same_instant_century_v01.py` and synthetic tests. All source-bound receipts and private historical person evidence remain in authorized private storage.

**Owner's original O1/S/R human predictive/ranking objective remains OPEN**: freeze source-contested governing-planet decisions and a legitimate non-bespoke behavioral scorer, apply to the full declared universe, with independent human evidence. Neither a 4,553 geometric count nor 115 ray cases is evidence a chart is psychologically best.



## 22 November 2026 — original Lilly CVII first house and joined-fallback source mechanism

**Original owner research O1/S/R still OPEN, with verified new real calculations.**
Lilly *Christian Astrology* III chapter CVII pp.535–536 was read from a
modern reproduction (not the original 1647 first-edition printed copy).
It requires planets in the Ascendant/first-house or intercepted signs,
then their dispositor, dignity and strength; when no planet occupies
the Ascendant, **joined Moon or Mercury planets**, then the Ascendant
lord if its dispositor sees it by aspect, then partile Moon/Mercury
contacts and essential dignities, plus fixed-star/other modifiers.
A source register `tools/astrohd/reference/research/lilly_cvii_ordered_manners_fallback_source_register_v01.json`
preserves this priority and what has not been implemented.

**Material source-proxy failure resolved with actual data:** Earlier
calculations only asked whether a planet occupied the 30-degree ASC
ZODIAC SIGN. This is NOT equivalent to historical 1st HOUSE occupancy.
New full-century fixed-location Swiss 2.10.03 scans computed actual
**Regiomontanus first-house cusp1-to-cusp2** membership for all
**3,506,400 original 15-minute UTC sampled instants** (1926-11-19
inclusive to 2026-11-19 exclusive). Source original 36 planetary and
36 cached location/angle binary shards were individually SHA256
rechecked; 14,176 recomputed source Placidus/ASC cusp comparisons
showed max discrepancy **7.64544×10⁻¹²°**.

Any classical planet physically inside:
- **ASC sign only:** 1,428,060 samples (40.73%);
- **Regiomontanus 1st house:** **1,409,411** (40.20%);
- **Placidus 1st house:** 1,407,259 (40.13%).

**These similar total rates hide a major individual-chart mismatch:**
Regiomontanus first-house occupancy vs zodiac ASC sign classification
DIFFERS at **835,699 (23.83%)** instants: 408,525 Regio-only, 427,174
sign-only. Placidus vs Regio switches 84,004 instants (2.40%).
Thus older AstroHD Western judgments using just the ASC sign cannot
claim Lilly's first house has been calculated.

Among **2,096,989 actual Regiomontanus first-house-empty samples**,
potential joining of one of four nonluminary external traditional
planets with Moon or Mercury within **1/3/5/10°** gives respectively
**137,535 / 379,725 / 597,721 / 1,029,627** sampled instants. These
distances are **engineering sensitivities, not original Lilly source
conjunction orbs**, and Sun/mutual Moon–Mercury variants are retained
separately. Still missing: intercepted sign selection qualifications,
planetary essential dignity/dispositor strength, correct Moon/Mercury
orb and priorities, partile aspects, fixed stars, and actual manners
significator selection. NO human character score, original Lilly ruler,
source-complete HD/Western rank, or predictive validation is claimed.

Public source-neutral report and source code:
`docs/astrohd/lilly_cvii_regiomontanus_manners_two_branches_20261122.md`,
`tools/astrohd/reference/research/lilly_cvii_regio_house_and_joined_fallback_public_aggregate_v01.json`,
`tools/astrohd/scripts/lilly_cvii_regiomontanus_house_century_v01.py`.
All raw source-bound numerical receipts and the owner-specific old
HD-filtered 15-chart audit remain authorized **PRIVATE** only.
This correction follows the successfully merged Ptolemy III.13
double Mercury/Moon source-configuration study; the two schools
are never pooled as independent psychological evidence.



## 22 November 2026 — Ptolemy III.13 simultaneous Mercury/Moon aspect source qualification

**Owner objective O1 / source Track S and ranking Track R remain OPEN.**
The original *Tetrabiblos* III.13 says Mercury and the Moon have different
roles and gives special prominence to planetary governors that are BOTH
configured to Mercury by aspect and in a lunar separation/application.
Earlier large four-mode "common potential ruler" frequencies (85.75% and
84.56%) are mathematical prerequisite frequencies, NOT evidence that
the more specific **dual configuration** exists or that any planet
governs human character. The source has now been checked against
actual Loeb III.13 opening/pp.337–339 and I.24 pp.113–117 plus Robbins
editor notes. Ptolemy does NOT specify a unique numeric orb here.
An **anonymous commentator's 15° reported in Robbins note 129** is
distinct from Ptolemy, as are later Ashmand orb conventions.

The new `docs/astrohd/ptolemy_iii13_double_configuration_angular_sensitivity_20261122.md`
and public JSON/source engine `tools/astrohd/` count a restricted
subset: a single **external non-Mercury/nonluminary** planet that is
a common four-mode candidate AND within a separately declared angular
distance of BOTH Mercury and the Moon by traditional aspects. All
**3,506,400 15-minute original UTC samples** were scanned with 36+36
original binary source shards SHA256 reverified. Because the old cached
source lacks ecliptic latitude, non-conjunction aspects are a separate
conservative witness and conjunction-inclusive results remain **UNVERIFIED**.
5,049 solar-horizon cases and 72 shard-boundary derivative cases abstained.

Ptolemaic 1940 printed terms, all original triplicity co-rulers:
 - 1° **5,294 (0.151%)** confirmed non-conjunction geometry samples;
 - 3° **46,006 (1.312%)**;
 - 5° **123,192 (3.513%)**;
 - 10° **463,182 (13.210%)**;
 - 15° **968,436 (27.619%)**.
Egyptian terms give 4,881 / 45,176 / 120,306 / 449,595 / 943,172,
respectively; 15° schemes disagree at **292,086** sample instants.
ALL these degree thresholds are `ASSISTANT_RESEARCH_EXPERIMENT`
sensitivity values, **NOT** Ptolemy authenticated rules. The explicit
"especially" source condition is not asserted necessary for every reading;
Mercury self-governance and several other original source routes are
unevaluated. No personality score, actual soul governor, human
predictive rate or final natal #1 rank exists.

An independent, nonparticipant calculation tested the 30-minute
central-difference Moon velocity proxy at **9 UTC times × 4 planets**
against a separately hash-pinned strict Swiss release: all 36 relative
motion directions agreed, max velocity difference
**0.00007458 degrees/day**. The old grid and new Swiss binary planetary
files are NOT identical, though agreement is a useful check.

Public source-relation contract:
`tools/astrohd/reference/research/ptolemy_iii13_dual_relation_source_contract_v01.json`;
current versioned source adjudication **v03** supersedes v02 without
editing historical source registers; actual full-repository tests and
privacy/hosted audit must pass at the merge boundary. All participant
profile and exact midpoint comparison remains in owner-private
local store, NOT GitHub; old predecessor `humandesign` stays archived.

**Remaining open:** resolve historically justified aspect-nearness and
actual original governor selection (including sect, familiar houses,
latitude, angles, strength and conflicting testimony), the separate Lilly
manners-significator algorithm and HD/modern-Western character rules,
then impartial same-time all-candidate century comparison or a defended
no-source-determined-unique-rank conclusion. Untouched human prediction
validation is a separate outcome, not a prerequisite for a qualified
descriptive development report.



## 22 November 2026 — direct original printed Ptolemaic terms source correction and four-mode century counts

The 490-page original **Robbins 1940 Loeb *Tetrabiblos*** was obtained and
the printed Greek/English parallel tables (Egyptian terms pp. 96–97 and
Ptolemaic terms pp. 106–107) **actually inspected as page images**.
The prior web transcription had mistakenly duplicated Saturn for the
last Libra Ptolemaic term; original Greek AND English show **Mars, 6°**.
A reflow secondary PDF lost Virgo's Jupiter **5°**; both original
printed languages preserve it. Historical manuscripts and Egyptian vs
Ptolemaic term systems still differ. This corrects a text-transcription
defect, **not** every term tradition or primary manuscript.

Using those two independently validated **12-sign × five-term** tables,
a new source-neutral fourth-mode Mercury/Moon geometric census was
actually performed on all **3,506,400** cached 15-minute UTC instants
(1926-11-19 inclusive through 2026-11-19 exclusive). Every original
planet and location-based solar-altitude source shard SHA256 was verified.
Existing 3-mode all-co-ruler shared candidates: **2,142,360 (61.10%)**.
Adding Ptolemaic 1940 terms: **3,006,871 (85.75%)**; using Egyptian
1940 terms instead: **2,965,122 (84.56%)**. The distinct source terms
schemes disagree on eligibility at **341,721 instants (9.75%)**, even
though their total proportions differ by just ~1.19 percentage points.
The Ptolemaic and Egyptian rulers themselves differ for Mercury at
**43.41%** and the Moon at **42.52%** of samples. A shared ruler is too
prevalent to imply a distinctive natal character by itself. The five-mode
Ptolemaic soul governor is **NOT** selected and no personality prediction
or source-qualified whole-century rank is established.

Current public source register
`tools/astrohd/reference/research/ptolemy_iii13_five_domination_mode_source_adjudication_v02.json`
supersedes original edition-uncollated v01 **without altering v01**.
See `docs/astrohd/ptolemy_1940_terms_four_mode_census_20261122.md` and
`tools/astrohd/reference/research/ptolemy_iii13_four_mode_terms_aggregate_v01.json`.

A separately source-pinned strict-SWIEPH Moon–planet aspect event finder
was also **actually run** on a source-neutral 2000-01-01 control case,
finding **8 exact geometric aspect roots** within ±3 *research-defined*
days (4 before, 4 after, angular residual below 6.34e-8°). This is
NOT Ptolemy's unquantified historical aspect-proximity criterion and
does not settle applying/separating governance. The currently
downloadable Swiss planetary ephemeris file has a DIFFERENT binary
SHA256 from the old century cache; seven source-neutral cross-check
dates showed maximum geocentric longitude difference ~1.86e-6° with
unchanged SWIEPH source flags. Old source and newer pilot therefore
remain explicitly distinct.

**Remaining S/R OPEN:** true qualifying aspect/phase/sect and
Moon application/separation, governing-planet selection among five
modes and competing testimony, full original Lilly manners, HD and
modern-Western source-qualified behavior rules, then impartial
same-time all-candidate century comparison or an honest no-defensible
unique-rank conclusion. Public file changes do not revise private
respondent data or historical scores. Original scanned Loeb pages,
raw ephemeris file and individual owner-specific comparator results
remain in authorized private local evidence store. No human prospective
predictive validation has been established.



## 22 November 2026 — Ptolemy III.13 first three original ruler modes computed across full century

**New genuine source-bound numerical computation:** Two full-source-hash-
reverified Swiss/angle grid scans at **3,506,400 UTC fifteen-minute sampled
instants** on the declared 1926-11-19 to 2026-11-19 end-exclusive horizon.
Ptolemy I §§17–19/III §§2,13 defines FIVE relevant domination modes.
We now calculate first two candidate families, **domicile and exaltation**,
plus **day/night triplicity** both as one principal ruler and as all source-
declared co-rulers. Solar altitude within ±0.1° of the horizon remains
**UNKNOWN** under the triplicity extension (5,049 grid samples).

The Mercury/Moon source-only shared-ruler *candidate* geometry gave:

- **1,026,641 samples (29.279%)** with candidate overlap via domicile/
  exaltation only;
- **1,844,501 (52.604%)** with candidate overlap after adding the
  principal-only day/night triplicity rule;
- **2,142,360 (61.099%)** with candidate overlap after including all
  source-declared triplicity co-rulers;
- **297,859 samples (8.495 percentage points)** where the latter two
  variants disagree mechanically.

These are **candidate astronomies**, not selections of Ptolemy's final
soul governors, source-licensed behavior rules, person-level matches,
probabilities of astrology being true, or a full chart-to-profile rank.
Original **terms** and **phase/aspect** and lunar applications, sect,
orientations, co-ruler arbitration and competing testimony remain
**uncomputed** (research Track S/R OPEN). A specific source warning:
the online Robbins terms table has a Libra terminal glyph inconsistency
and historical variants, so we have NOT silently selected a terms scheme.

Public research report:
`docs/astrohd/ptolemy_iii13_three_mode_century_source_audit_20261122.md`.
Source code, tests, versioned scholarly issue register and neutral
aggregates live at `tools/astrohd/`. Original source-bound immutable
receipts are **private** SHA256
`987065144f8e500abcf9127b3af52dbce347753eda484d689fcde30e18b03b5e`
and
`dc058a08b2172707633c024654964c578c21d007f31cf2876596f858c2f8e201`.
No source respondent data enters the public repository.



## 22 November 2026 — source-safe reflective use and meditation/journaling policy

Owner explicitly wants astrology presented as a **prompt to consider a possibly useful
hypothesis**, not as a predictor to design life around. A person might notice an
ordinary difficulty (for example, explaining ideas clearly) after a reading
mentions it, consider evidence and contrary explanations, and try a small,
voluntary improvement without granting the birth chart any predictive credit.

The public guide `docs/astrohd/reflective-practice/USING_ASTROLOGY_WISELY.md`
contains reader-ready examples, an evidence-for/against journal, a voluntary
two-minute attention practice, an alternative-explanation check and practical
safety limits. It is informed by NHS thought records and the Forer/Barnum
bias research, **not** proof that astrology is effective psychotherapy.
The guiding rule applies to all public astrology/HD, Gene Keys and related
source-qualified interpretations. No private participant record is in it.

Claude's actual participant astrology-page builders and personal journal data
are held in the separately authorized **private** `astro-private` repository.
This public method is complementary to that private author's guide. A public
documentation change does not republish a private live page; the Claude page
owner must separately build and verify any new reader-facing content.



## 22 November 2026 — new owner-authorized fourth forum source sweep and actual century census

**This is a distinct new owner-authorized forum follow-up**, not an alteration of the
previous three-wave completed audit. Newly sampled original public observations
with both supportive and mismatching experiences: **22 new source units from
17 distinct discussions/pages**, bringing the combined *purposively selected*
source ledger to **26 claim constructs / 81 observations / 66 discussion pages**.
Eleven new units were read via original opened pages and eleven via original
result excerpts. Zero independently corroborated prospective forecast records,
zero representative respondent denominators. Preserve the distinction between
purported predictor mismatch, changes in behavior caused by following advice,
and a source that never made an objective natal prediction. Read
`docs/astrohd/forum_wave4_lilly_and_structural_century_results_20261122.md`;
source ledger `tools/astrohd/reference/research/disputed_predictor_forum_wave4_v01.json`.

**New verified original-data computation:** existing hash-verified historical
planet-grid and location-conditioned ASC archives were traversed at all
**3,506,400 fifteen-minute samples** on the declared 1926-11-19 to
2026-11-19 horizon. Lilly CVII's preliminary `planet in ASC zodiacal sign`
condition held in **1,428,060 samples (40.73%)**; **2,078,340** had none.
The source's intercepted signs, strength, Moon/Mercury testimony, and several
fallbacks remain uncomputed and **no manners significator or trait score has
been produced**. New source register, executable and tests are under
`tools/astrohd/reference/research/lilly_cvii_initial_manners_source_register_v01.json`
and `tools/astrohd/scripts/lilly_cvii_initial_geom_grid_census_v01.py`.

**New true full-century structural overlap:** joined the same 3,506,400
15-minute fixed-location samples to the **288,908 exact HD stable structural
states**, verified per-shard source SHA256, left **125 near-HD-boundary samples
unresolved**, and found **207,549 HD states (71.84% of all enumerated states)**
with **two or more DISTINCT Western rising signs sampled within the same HD
state**. These states contained **3,258,443 resolved grid samples (92.93% of
resolved sample instants)**. The result confirms an HD stable interval is not
one fixed Western chart. This is astronomical structure, not interpersonal
accuracy or continuous rising-sign verification between grid points.
Source-neutral script `tools/astrohd/scripts/audit_hd_western_rising_sign_overlap_v01.py`
and aggregate `tools/astrohd/reference/research/century_mechanical_lilly_hd_asc_aggregate_v01.json`.

**Current stopping distinction:** The new F4 source pass and the two partial
century *mechanics* tasks are complete. Ptolemy III.13 and Lilly CVII's full
source-priority/behavior rules, all other HD/Western interpretation rules,
and a fair actual complete same-instant century ranking remain **S/R OPEN**.
There is still no empirically valid chart-to-person accuracy conclusion.
The private source-bound full receipts are preserved outside public Git, SHA256
`9e4db09dc0ef16c28560351073c7206d9cd908612def76cb434ec12e2089583e`
and `5dd77c4d5f1acad6f64e1d789db87c09351be52bf732d37e3c6fd92c053fb200`.



## 22 November 2026 — source-neutral HD and Western comparison scope correction

A new independent-model peer critique led to documented source-interpretation
refinements in `docs/astrohd/cross_system_peer_review_reconciliation_20261122.md`.
The source audit confirms that an exact birth timestamp must not be compared
unfairly against a time-varying HD interval using whichever Western midpoint
looks most favorable; the original Ptolemy III.13 governor and Lilly manners
significator rules are not equivalent to a count of essential dignities;
and HD's distinct prenatal 88° solar-arc calculation does contain additional
astronomical structure, but its **incremental behavioral information is unknown**
until measured against a defined temporal candidate population and independent
human outcomes. A new source freeze after earlier profile exposure remains
provisional and cannot retroactively become blind validation.

The registered 100-year search window is **1926-11-19 inclusive to
2026-11-19 exclusive**, not an interchangeable 1900–2000 century. Existing
finite fifteen-minute Western samples are not certified continuous coverage.
A small **metadata-only** public scope checker at
`tools/astrohd/scripts/audit_cross_system_claim_scope_v01.py` and eight
invented-data tests expose these category errors; it neither computes a real
chart rank nor proves the existence of human predictive signal. The substantive
source-complete Western/HD interpreter and declared full-century comparison
remain OPEN. A full prospective untouched human validation is a separately
required study **only for claims of empirical predictive superiority**, not
for closing a qualified descriptive development report.


## Current canonical repository and AstroHD recovery (21 November 2026)

**All new public astrology methods, research and Human Design work belong to
`u-dont-existDOTcom/astro-research`.** The predecessor private HD repository
is superseded, not an active destination. An older chat or repository-local
handoff claiming otherwise is stale. Before any write, run
`python3 scripts/verify_active_astrology_repository.py --root .`.

A source-qualified migration audit indexed **123** additional old-repository
branch files, of which **86** public-safe methods, protocols, scripts and test
sources are ported under `tools/astrohd/`; **37** original files are retained
in a verified owner-private recovery archive and **not** published. More
details and the exact SHA manifest are in `docs/astrohd/README.md`.

The bounded three-wave astro-forum source-screening phase produced **22**
claim definitions and **59** purposively selected public-source observation
units, **49** distinct discussions/pages, zero verified prospective natal
prediction records and zero representative error-rate denominators. It is
complete **with evidence gaps**, not scientific proof about chart accuracy.

Source-specific Western + HD full character rules and a comprehensive neutral
candidate ranking remain **uncompleted**. The recovered public code includes
historical methods that require separate source/engine reconciliation; passing
synthetic tests does not validate forecasts or personality claims.

The existing Mastro source/reanalysis and timing-test history below remain
valid and are preserved unchanged.

**Migration test and publication review:** Using the destination's own
Python 3.12 pinned research environment, 138 repository unit tests passed.
The migrated AstroHD core unit suite passed 130 tests with four skips because
the local external Swiss/grid assets were deliberately not provided.
The canonical deterministic audit had **zero errors** and retained four
pre-existing repository warnings (GitHub protections not verified and no
license declared). This is code/data-contract verification only, **not**
predictive accuracy for astrology in humans. Every one of the 123 predecessor
branch changes is in the hash-indexed migration inventory and/or exact
owner-private recovery archive.

> **Source-correction follow-up, 17 November:** The original arithmetic is verified; the first chart run was not a source-verified exact historical replication. The [follow-up](../docs/mastro/source-corrections.md) records three UTC corrections, two substantive location corrections, an unchanged control and the original one-sided convention. It uses four newly generated pairs and 137 explicitly reused pairs; binary counts remain 24/73 North and 49/68 South.

Updated: 17 November 2026. The 141-person current-source reanalysis is complete.

## Goal

Complete the requested current-source calculation, preserve source uncertainty,
and retain the results and a conditional inversion procedure for future use.

## Authority / baseline

The owner authorized the 141-person reanalysis, repository instructions and
reviewable results. The retained eight attachments and technical demonstration
define the baseline; current owner instructions take precedence. The owner
explicitly authorized sending the reviewed results and recording conditional
method use on 17 November 2026.

## Completed

The first 141-person run passed its recorded-instant planetary, rotation,
complete-tree and hash-binding gates. Those checks did not certify the
correctness of every supplied birth-source UTC or location. Historical arithmetic reconciles
all 41,940 cells, 282 scores and 141 classifications. Current inversion wins are
24/73 North and 49/68 South, versus historical 26/73 and 48/68, with no ties and
three winner changes. Full numerical review independently reconstructed all
scores and the fixed million-draw BIO reassignment result.

A first forecast-curve test is also complete (17 November 2026, a separate
line of work on the same 7.8.5 build): one person, 41 dated events, one theme
per event sealed in advance, the published rule of the year's five highest
points. Result: 2 hits where chance expects 3.2. The same dates were scored
with ninety other timing techniques under four controls; all came out at
chance. See [forecast curves](../docs/mastro/forecast-curves.md) and
[timing tests](../docs/timing-tests/README.md).

Read the [results](../docs/mastro/reanalysis-results.md),
[operating guide](../docs/mastro/operating-guide.md),
[research assessment](../docs/mastro/research-value.md) and
[analysis tools](../tools/mastro/README.md). The durable task is the
[source reanalysis](https://github.com/u-dont-existDOTcom/astro-research/issues/2).

## Current checkpoint

All source generation, frozen analyses and independent numeric review are
complete. The original results and instructions are merged with passing hosted
checks. The reviewed results reply was sent and independently read back; the
approved body is preserved and the message has the sent label. No pair or
score is pending. The conditional-use policy records where to test inversion
and what new evidence would support adoption.

## Blockers / unresolved

The frozen input policy uses 73 numbered Northern tutorial records, 23 supplied
Southern records and 45 Southern reconstructions from pinned official sources.
Fourteen reconstructions retain source cautions. Four supplied records had first-run clock-readback discrepancies. Follow-up
source checks identified three incorrect UTC values; the fourth effective UTC
was correct. A separate published-main-entry sensitivity regenerated those four
pairs, including location and precision changes. One source-note conflict
remains; the original first-run exclusion analysis is preserved separately. Historical input equivalence remains
unverified for all 141; no current rating certifies historical eligibility.

Original and current vectors differ: 459 added rows, 304 removed rows, 9,624
changed shared-row weights. Displayed zero rows are retained in denominators.
No exact historical vector-pair equality or cause of the mismatch is claimed.
The binary contrast is strong, while the magnitude-based BIO reassignment
p=0.05327595 warrants a narrower conclusion. Latitude associations are near
zero. This known-cohort work contains no new blinded human or forecast test;
all reported statistical diagnostics are unadjusted for multiple comparisons.

The forecast-curve test covers one person with an estimated birth time; it is
not a cohort result. The Maximums tables have no export and were read by OCR
from screenshots (three readings, majority kept, 22 of 7,455 cells disputed).

## Evidence / artifacts

The private owner package retains original attachments, accepted raw trees,
source/clock/position evidence, completion hashes, source reconstructions,
full results and private UI source. The original delivered databases were
hash-checked unchanged. Four initial pilots were independently validated and
bound retrospectively, with original generation timestamps retained. Public
content is authored methods, analysis code, invented fixtures and aggregate
findings; raw private inputs are not hosted CI fixtures.

## Verification and review

The local declared suite passed 118 tests; the canonical repository audit had
zero errors. The hosted bootstrap, tests and deterministic audit passed on the
code publication candidate. The final publication is reviewed and checked at
its exact pull-request head. Independent numeric review used a separate parser,
exact Fraction scorer, integer-tick BIO cross-scoring and SciPy references;
all 282 current vectors, historical/source-BIO scores, evidence hashes,
sensitivities, four latitude reports and million-draw counts reconcile.

The profile keeps branch rules, secret scanning, push protection and code
scanning unverified. Existing missing reuse-license and hosted-control warnings
remain explicit; no license grant or hosted protection is inferred from files.

The forecast and timing code was checked by reproducing the private results
exactly from the published code (89 of 89 technique scores) and by an
invented-data test of the rule counter.

## Lesson closeout

Project-specific Wine automation requires effective-output checks in addition
to field text: real typing/focus changes for numeric settings, actual menu
popup targeting, exact record selection plus main date/time checks, cleared
and stable complete trees, independent astronomy and atomic hash-bound pairs.
Native checkbox-state messages did not establish the .NET state. Displayed
zero rows belong in the scorer denominator. Keep these observations scoped to
this tested application/build; no universal control reliability claim or
cross-project guidance promotion is made.

## Next safe action

The results reply was sent on 17 November 2026 and asks for exact historical
birth records/time conventions, archived executable/corpus/settings and the
demonstrated evaluator to isolate remaining differences. Follow
[the conditional inversion policy](../docs/mastro/inversion-use-policy.md) for
new comparisons and adoption decisions; retain standard and inverted variants
until a specified independent comparison supports a task-specific choice.
For forecasting, the next step is a second person with dated events and a
verified birth time, with themes sealed before the curves are read.
A new blinded validation needs its own frozen protocol and controls. These are follow-up research questions, not missing
current-run outputs.

## Source-correction lesson and remaining questions

The three source-time cases and unchanged control were regenerated from
pinned official main entries with strict UTC/coordinate checks. One main
entry still conflicts with its source note; preserve that uncertainty. The
first supplied-database/ADB split meant 96 supplied and 45 reconstructed inputs,
not only 45 entries available in ADB. The 14 cautions are conservative source-note
labels, not demonstrated historical mismatches. An Excel comparison workbook
was received; the exact reusable lookup-template filename/workflow remains
to be reconciled. Ask for one concrete database-folder/display-label example
rather than a nonexistent consolidated 141-chart file.

Source-correction verification: the current declared suite passed 123 tests and
the canonical audit had zero errors with four existing warnings. Independent
checks rescored all 282 assembled arms, verified all baseline hashes unchanged,
confirmed 137 reused/four fresh pairs and four original pilots, checked the
unchanged-input control and replayed the fixed million-draw counts exactly.
No source-input choice was made from keyword outcomes.
