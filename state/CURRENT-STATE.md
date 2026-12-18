# Public astrology research checkpoint

## Goal

Maintain a broad, source-qualified, reproducible library of astrology and Human Design methods. Preserve materially different historical readings; implement only explicit rules; use synthetic tests for public code; and distinguish discovery, selection adjustment and independent validation.

## Authority / baseline

- Active public repository: `u-dont-existDOTcom/astro-research`.
- The former `humandesign` repository is archived and is not an active destination.
- Personal birth records, private interviews, event histories, response codings, individual rankings and private forecast outputs remain outside public Git.
- Public artifacts are limited to source-derived research, generic methods/code and synthetic tests.

## Current checkpoint

- **Latest research increment (17 December, second checkpoint):** primary Manchukuo Gazette decree 133 (1936-08-06, issue 715 p236) directly confirms 135°E from 1937-01-01; State Council notice 3 (1936-12-05, issue 813 p89) directly defines old Dec 31 23:00 as new Jan 1 00:00, derived 15:00 UTC. Conditional exact-gap diagnostic never selects record basis; a date-only string is refused. Edited Jielan Life-start major limit, monthly/daily/hourly ordinal coordinates, current-year Wen Chang and natal twelve-star layers recovered, with separate childhood candidate. Quanshu named relations and literal natal pair impossibility checked; new Xudaozang context/character checks. 849 full tests passed after the explicit clock precision guard; no prediction validation. See dated checkpoint below.

- **Previous research increment (17 December):** Guangxi provincial standard UTC+07:20 introduced 1933-09-15 (direct preface; date precision only); national railway operation UTC+08 reference from 1935-07-25 excluding northeast, with two stations using UTC+07 local clocks. These are scope-qualified dated candidates, neither household time nor universal civil defaults. Comparative Quanshu Dipper classification and explicit major/minor subdivisions, clamp and childhood-sequence diagnostics, and selected Xudaozang natal and birth-hour image collation expand the unscored source-qualified method library. 840 tests passed in the project virtual environment. See the dated checkpoint below.

- **Previous research increment (16 December):** direct 1607 twelve-branch zodiac labels, source-separated hour landmark/polarity/ke/limit-stage witnesses and 37-occurrence ordinal lookup; selected birth-hour domain/paraphrase repairs. High-resolution 1948 circular reinspection withdraws the earlier double-Changbai transcription error and verifies five policy meridians. A separate postal/telegraph instruction explicitly sets 1948-07-01 as its prescribed start; the Pingjin railway bureau order (1948-05-04) now distinguishes train schedules using Zhongyuan UTC+08 from office hours permitted to use regional time. No household-clock adoption, exact segment minutes, generic functional-house direction or outcome scoring inferred. See the continuation below.

- The public main branch contains generic timing controls, source/method documentation and synthetic tests.
- PR #52 is a draft containing blank interview instruments and a person-specific model-selection protocol; it contains no participant answers.
- PR #54 is a draft for expanded timing-method source coverage; its detailed source-collation work remains on that branch until reviewed and merged.
- No personal event scoring or personal lifespan calculation is part of the public main branch.

- China historical civil-time recovery: Harbin Time is confirmed as a distinct Chinese Eastern Railway standard from 1903–1932, but no single absolute offset is established for the full period. JACAR records B12081037400/B12081039400 establish a one-hour relative advance/restoration in 1917/1918, not UTC+08:23; B12081048900 gives Harbin +90 minutes relative to Irkutsk in 1919, not proof of DST. The 1924 guide and 1925 timetable support UTC+08:26 for those editions only. The 1926 Bradshaw +1h23 relation is direct; +09:23 is conditional on an unproven equivalence of clock labels. The legacy 1928–1932 +08:30 candidate remains low confidence. JACAR B04011418700 confirms the 1932 government/Harbin-area/CER sequence; the 2019 almanac study confirms 135°E from the 1937 almanac.
- Zi Wei source additions: Quanshu Vol. III's 36 annual clauses have source-bound natal-star bindings; dignity lookup remains diagnostic-only because same-volume examples conflict with a simple binary application. Jielan/Jingxiang Ji is a separate competing method; the current Shixingji witness is a 2025 modern edited composite, and its annual-table attribution to the claimed 1581 base remains editor-attributed pending facsimile collation.
- The 1607 Xudaozang text remains a separate 18-Flying-Stars system, not merged with modern 14-star Zi Wei. NLC shelf volumes 167/168/169 covers were checked as 卷之一/之二/之三. The Volume I birth-hour passage on PDF pages 11–24 has 36 distinct branch/position slots and 37 source occurrences. A first selected-glyph collation confirms four Wikisource transcription variants: 寅中 輕快/輕怏; 午末 先剋母/先剋毋; 戌中 快樂/怏樂; 戌上 closing 續/績. The 戌上 anchor 先刻父 agrees. The full transcription search found two 怏 hits (both scan 快), two 毋 hits (one birth-hour hit scan 母; the other in Volume III p.51 has now been checked and agrees with 毋), and one 績 hit (scan 續). Both 亥 upper occurrences are visible on NLC p.23 under 天貫分宮 and 又天貫分宮 and remain distinct. Full clause-by-clause collation remains incomplete; no minute conversion or outcome scoring is admitted.
- 15 Dec Xudaozang construction/limit-section checkpoint: directly inspected NLC Volume I pp.25–34 and Volume III pp.51–67. The p.29 verse assigns the natal hour label at Tian Zhang then counts forward to 卯; p.31 example assigns 申 at 子 and gets 未. The verse-based Life-palace coordinate is executable for an already-known hour branch (144 combinations independently step-counted); printed 印時 is kept unresolved, not emended to 寅. P.27 reads 天壽、天空; pp.29–30 confirm 貴/實 and the worked-example 貴; p.32 confirms 王 and reversed stem polarity; pp.28/33 confirm 太陰/大陰 are same-edition differences. The raw wikitext snapshot re-count is 3,111 logical lines, not 3,039 (hash in registry); all three searched glyph occurrence counts/positions are unchanged. Volume III p.51 agrees with 毋 in the second occurrence. Under 星行限吉凶論, all 18 star sections on pp.52–67 are now located and editorially summarized, adding six omitted stars (紫微、天杖、天異、毛頭、天刑、天刃). The earlier 12-section subset and unreliable unpinned line spans are superseded. No 天空 section is invented; natal year-sequence and limit sections are not conflated. Contact geometry, timing-layer identity, detailed outcome clauses, annual anchor and clock conversion remain unresolved; no empirical outcomes scored.
- 15 Dec further Xudaozang clause checkpoint: 93 selected candidate clauses mapped across 18 annual/limit sections; each short raw anchor verified at the pinned transcription line. Ten selected scan anchors directly checked on Volume III pp.58–64 (58, 59, 60, 61, 63, 64); 天福 拱 vs raw 供; 天杖 vs raw 天仗; 田莊 vs 田注; 毛頭 富貴 vs 當貴. Explicit 亥卯未 branch set, 天刑 good-star same-palace mitigation, and annual 紅鸞 plus decade qualifier visually confirmed. Reuse source-variable-binding pattern without historical layer defaults. Three-valued diagnostic conjunctions keep unknown separate from false; 12 branch and 144 branch-pair fixtures, no scoring or personal claims. Clauses and inherited conjunctions are provisional editorial interpretations, not full source collation. See [conditional limit-clause bindings](../docs/timing-tests/ziwei-xudaozang-limit-clause-bindings-20261215.md).
- 15 Dec additional source-construction checkpoint: the 1607 annual list's forward direction is now executable for an explicit anchor, with current-year branch as a named candidate corroborated by the directly inspected later Qing Xieji Bianfangshu vol.9 PDF p64 table (ten visible columns, distinct Fu De/Fu Xing; no claim earlier anchor explicit). Source p32 first small-fortune arm executable, four labeled other-arm anchor/direction hypotheses; a separate 運限定論 p110–111 describes opposed small-limit layout and forward/reverse star ordering without clear cycle rate or star order. Direct scan pp34–35 and contemporary zodiac mapping support six-branch opposition; 未便 is negation, not Goat-year marker. External trine comparator remains unselected. Recovered 17 named natal prose sections (including 貫索、毛頭、天刑); mixed 天姚/哭/吊客/破軍 verse block not force-attributed. [Timing geometry notes](../docs/timing-tests/ziwei-xudaozang-timing-geometry-20261215.md).
- China civil-time direct new evidence: 1936-03-26 西京日報 p7 observatory memorandum confirms three concurrent Xi’an clock practices (local apparent solar, local mean solar, 120°E standard); 105°E proposed only, no implemented switch established. 2008 Akester translator introduction (printed x, PDF 10) directly confirms retrospective 1959 Tibet withdrawal, conflicting with later-1960 report; preserve both conditional continuation candidates in 1960. Peking University old-periodical catalogue p195/PDF200 confirms v11 no14 1948 Traffic Gazette holding, not its contents.
- Jielan independent national catalogue entry 4051 (PDF p40, printed title and four juan, Wanli 9 Jinling Wang Luochuan) directly verifies 1581 edition bibliographic identity; 2016 facsimile ISBN 9789888317127 publisher unavailable, distributor and ebook/free preview leads identified but annual page unreadable/unavailable. Independent 2021 authorship study disputes 1550 Luo preface. No purchase or inquiry made; request legible authorized original volume II table and adjacent leaves for verification.
- Latest local verification on the clause increment: 35 focused tests before the selected-anchor regression was added, then 750 full-suite tests passed; audit 0 errors/4 existing warnings. Prior construction increment: 26 focused tests and 740 full-suite tests passed; canonical repository audit 0 errors/4 existing warnings. Prior published remote head was affc8189484a364cae16b03cafc994229bab00aa. The following older 737-test checkpoint is retained as historical evidence; it is not the current test count.
- Previous 14 December public research-content commit 5c983a682d056d60cddfb06c13d2c942fa714332 and final checkpoint affc8189484a364cae16b03cafc994229bab00aa were pushed to research/timing-method-coverage-20261206. PR #54 remains open, draft and unmerged; hosted runs #248 and #249 passed on those earlier heads. The 15 December research increment is a new publication candidate; verify its exact remote head and fresh hosted check in the PR receipt.
- Previous 14 December research-content verification: **737 full-suite tests passed** under the project Python 3.12.3 virtual environment; **14 focused Xudaozang registry tests passed**. Canonical preflight passed; repository audit has 0 errors and 4 existing warnings; changed Markdown relative links: 0 broken; raw email hits: 0; binary hits: 0; personal-identifier hits: 0; two generic negative-test sentinels are intentionally present in a regression test; `git diff --check` passed. Research commit 5c983a6 is pushed; hosted run #248 passed.
- The project AGENTS.md references a privacy/portability manifest, but no such file was found in the active checkout. The root README and docs/astrohd/README.md privacy rules were read and followed; no private evidence store was opened.

## Completed

- Interval-aware timing controls, common circular-shift nulls, chart-decoy aggregation and alert-episode definitions were merged in PR #53.
- Public AstroHD source and method documentation is separated from participant-derived behavioral results.
- Mastro public-source method notes distinguish published descriptions from private software demonstrations and person-specific results.
- Public completion-scope checks distinguish finite source calculations from complete historical algorithms and independent human validation.

- Added source-separated Harbin/CER chronology with primary JACAR records, the 1924 NDL guide, 1925 timetable transcription, 1926 Bradshaw relation and Manchukuo almanac chronology. The registry keeps relative and absolute evidence separate and selects no universal Harbin offset.
- Added a source-located 36-slot/37-occurrence Xudaozang birth-hour outcome registry with NLC Volume I page ranges, short source anchors and editorial paraphrases; long source text is not copied into the registry.
- Added separate Quanshu and Jielan source-bound outcome/timing documentation and synthetic regression tests. No personal outcome evidence was used.

## Blockers / unresolved

- A source transcription or finite astronomical scan is not a complete historical algorithm.
- Synthetic tests do not establish that an astrological method predicts human outcomes.
- No independent blinded human predictive validation is certified by this public repository checkpoint.

8. Harbin's original absolute CER offset before the 1924 guide remains unknown; the 1926 South Manchuria clock-label equivalence and the low-confidence 1928–1932 +08:30 candidate remain unresolved.
9. The original Manchukuo 1936 regulation image underlying the 1937 135°E change remains to be inspected.
10. Complete clause-by-clause glyph collation of all 37 Xudaozang birth-hour source occurrences remains pending. The selected-glyph pass confirms four transcription variants, the 戌 upper anchor agreement, the full-text 怏/毋/績 search results (including the Volume III p.51 毋 agreement), and both separate 亥 upper occurrences. Do not merge the duplicate slot or treat selected variants as exhaustive.
11. The 18-section annual-limit inventory has 93 selected provisional clause bindings; complete all other clause/glyph collation, verify inherited condition/group interpretations, recover contact geometry and timing-layer resolution, annual-star branch anchor and alternate 小運 arm.
12. The 1581 Jielan edition identity is catalogue-verified; an independently inspectable facsimile is still needed to verify the annual-table placement.
13. Retrieve the original 1954 almanac time-zone page and 1948 Traffic Gazette issue (Peking University Library holding confirmed); continue recovering primary Guangxi, Xi'an/Chengdu and Tibet notices. Preserve the already mapped competing regional clock candidates.

## Remaining

- Review and merge the expanded timing-method source work only after the rewritten PR #54 head passes hosted checks.
- Continue the separate PR #52 interview-instrument review; do not use the draft instrument for confirmatory recruitment before independent review and cognitive pretesting.

## Evidence / artifacts

- [Timing controls](../docs/timing-tests/range-controls.md)
- [Timing-method overview](../docs/timing-tests/README.md)
- [AstroHD source research](../docs/astrohd/README.md)
- [Mastro public-source methods](../docs/mastro/README.md)
- [Completion-claim audit](COMPLETION-CLAIM-AUDIT-20261122.md)

- [China historical birthplace civil-time standards](../docs/timing-tests/china-historical-civil-time-standards-20261212.md)
- [Harbin / Chinese Eastern Railway historical clock timeline](../docs/timing-tests/china-harbin-time-timeline-20261212.md)
- [Zi Wei classical event/outcome rules](../docs/timing-tests/ziwei-classical-outcome-rules-20261212.md)
- [Quanshu natal-star binding and Miao-status comparison](../docs/timing-tests/ziwei-quanshu-miao-and-group-binding-20261212.md)
- [Jielan competing annual method](../docs/timing-tests/ziwei-jielan-competing-method-20261212.md)
- [1607 Xudaozang 18-Flying-Stars method](../docs/timing-tests/ziwei-xudaozang-18-flying-stars-20261212.md)

## Detailed research log

## 7–8 December 2026 — Kalachakra Dasha source candidate

- BPHS Chapter 46/64 Kalachakra is a separate source-defined candidate, not conflated with the conditional Nakshatra Dasha systems.
- The Goud Subhakrishna Volume II scan is directly inspected (552 pages; SHA-256 in the source map); its preface identifies Goud as Volume II translator despite the misleading Santhanam catalogue title. This same volume contains both Chapter 64 tables and the 58 outcome verses.
- The 12 Chapter 64 Savya Amsa tables map to eight nine-sign templates, four repeated; the eight Chapter 46 Apsavya rows are exact reversals and receive the separate v.56–58 sign-lord interpretation. The Aries Amsa summary on printed p.799 misprints Scorpio as 17; the source sign-year rule and stated total100 require 7.
- BPHS 46.89 Purna Ayu is separate from the nine-sign Dasha-row total used by 46.90–93. Mrigashira-4 gives Scorpio Purna Ayu 86 and Apsavya row A2/4 Dasha total100; Krittika-3 gives Aquarius Purna Ayu83 and S1/3 row total83.
- The synthetic engine includes the full table crosswalk, Purna Ayu output, three separate birth-balance formulas, Deha/Jeeva, Gati and proportional Antardasha partitioning. All 144 parent-MD/AD rotations are checked with invented data.
- The 54 numbered Goud Chapter 64 Antardasha outcome verses yield 58 individual outcome clauses indexed with source-lord terms, candidate sign occurrences and neutral event-domain tags. Verses 2 and 3 are also split by their separate lord/result clauses. Verse 6 has two distinct clauses: the Sun clause carries forward to Taurus in the table-aligned reading, while VedicPupil and ELS translations assign it to Gemini; Pramana separates the Sun clause before the Gemini marker, and Goud’s Gemini outcome grouping omits Sun. Venus is explicitly Gemini. This resolves the prior Taurus/Gemini lord-set mismatch without event-fit selection. Capricorn Amsa includes a Sun-ruled table occurrence but no Sun outcome clause appears in vv.41–44; record it as not stated. V.25 bandhu/budha and v.38 indu/induja remain variant-dependent; v.41/v.44 are separate Saturn clauses, each retaining both Capricorn and Aquarius AD occurrences because the source does not assign one uniquely.
- Goud Volume II Chapter 65 is separately indexed as 108 ordered Rasi-Dasha-in-Amsa outcomes (12 Amsa groups × 9 positions). VedicPupil Chapter 65 supplies a parallel 32-verse/108-clause witness; all twelve nine-sign sequences align with Goud once clause-level Amsa markers are parsed; five markers occur mid-verse and all 108 coordinates are tested. The 26 VedicPupil/Goud clause-level wording differences remain separate, including the substantive Pisces-Cancer-group difference (VedicPupil happiness versus Goud distant travel). V.65.6 is Vṛṣa/Taurus; the Mṛga/Capricorn marker is at v.65.26. Pramana Chapter 65, by contrast, is the 58-verse Antardasha family labelled Chapter 64 by Goud and VedicPupil.
- Fear of parental death (v.7) is not actual death; Chapter 64 v.56 same-result Apsavya application and v.58 friendship/nature overrides remain distinct; neither is a Chapter 46 vv.56–58 rule.
- No personal birth record, event history, private evidence, individual score or forecast output has been added to the public repository.


## 9 December 2026 — selection-adjustment and shift-null correction

- Added a source-backed statistical-method note distinguishing the global maximum-statistic test from strong family-wise error control. Joint resamples must apply the same transformation to every candidate; a simple max statistic addresses the complete/global null, while strong control needs subset pivotality or valid stepdown/intersection tests.
- Yuan and Shou (2024) establish finite-sample validity for a particular truncated time-shift procedure when at least one series is strictly stationary. Ordinary common circular shifts are not automatically that procedure. Their empirical exceedance fractions are sensitivity diagnostics unless the required shift-invariance/stationarity assumptions are justified.
- For source-defined Dasha periods, “any outcome active” can be 100% coverage by construction. Treat this as a coverage diagnostic, not a predictive hit score. Binary period clauses require direct interval exposure/episode reporting rather than percentile alert thresholds.
- No personal event data or scoring results are included in this public checkpoint.

## 9 December 2026 — executable period-exposure subfamily

- Added generic fractional-day exposure, occurrence-preserving outcome binding and common-shift diagnostics for the frozen Kalachakra longitude subfamily, with invented-data tests. BPHS row-cycle and explicitly experimental Rao cross-row binding remain separate. The three source outcome families, all declared clause alternatives and both projection clocks are separate arms. The two time-based birth-balance methods remain outside this bounded first experiment. No personal inputs or results are published.
- See [period-exposure experiment](../docs/timing-tests/kalachakra-period-exposure-20261209.md). The actual execution and its receipts belong only in the authorized private store.

## 9 December 2026 — time-based Kalachakra birth-balance adapter

- Added the generic astronomical crossing adapter for BPHS 46.90–92. The textual equal-time Bhabhog/4 partition and true angular-quarter crossings remain separate input conventions, each paired with the fixed-15 or quarter-duration formula. The actual angular-crossing convention is a sensitivity rather than a separate historical rule. Invalid elapsed fractions are reported, not clipped or wrapped.
- See [source and implementation boundary](../docs/timing-tests/bphs-kalachakra-time-balance-20261209.md). This is source arithmetic with synthetic tests, not individual predictive validation. Next: bind pinned astronomy to both time methods, retain availability, then compare the same frozen event scoring against chart decoys and independent outcomes. Public data boundary unchanged.

## 9 December 2026 — Sudarshana and reverse-case source frontier

- Added [Sudarshana four-level period calculator and placement flags](../docs/timing-tests/bphs-sudarshana-source-map-20261209.md), preserving the literal 360-day/30-day/2.5-day/12.5-ghatika clock, a normalized 365.25-day sensitivity, three recursive start policies, and explicit English/ELS entry-house translation disagreements. No net score or personal event result.
- [Apsavya outcome binding](../docs/timing-tests/kalachakra-apsavya-binding-boundary-20261209.md): the English witness corroborates the source friendship exceptions. Reverse-row arithmetic alone does not resolve Amsa/occurrence clause binding or event-type changes under polarity reversal. No Apsavya event-specific scoring admitted.
- Generic BPHS Chapter 3 natural, temporary and compound friendship plus conditional planetary nature are now executable and tested in `tools/timing_tests/bphs_planetary_friendship.py`. The relation direction/type, chart epoch and event-clause binding still require source-specific decisions.
- Next: continue source expansion, find worked Apsavya outcome examples, bind Sudarshana entry astronomy and source-specific event semantics, and retain genuine unused-outcome validation. Private experimental progress stays in the authorized private store.

## 9 December 2026 — separate Gati two-wheel outcome family

- Added [BPHS 46.96–111 Gati transition binding](../docs/timing-tests/bphs-kalachakra-gati-20261209.md): all 16 fixed rows; named irregular transitions; orientation-specific results; ordered verse 109–111 clauses; separate Sanskrit/English witnesses and row-wrap/birth-entry policies. No personal records or scores.
- This admits both wheels for this distinct major-period family, without claiming to resolve reverse-wheel Chapter 64/65 event mappings. Next: freeze private Gati scoring and compare both wheels; continue source-defined Sudarshana event/entry binding.

## 9 December 2026 — Sudarshana entry astronomy

- Added [period-entry astronomy and source house-topic bridge](../docs/timing-tests/bphs-sudarshana-entry-bridge-20261209.md), preserving exact unclipped entry boundaries, shared ring snapshots, natural-nature/placement sensitivities and Chapter 11 topics without promoting them to exact events. Moira release verified on invented inputs across all 34 ayanamsa/node combinations, 204 entry assessments.
- Next: freeze a bounded topical scoring and ring aggregation protocol; preserve full doctrine gaps, especially aspects/strength, event-specific rules and Ashtakavarga corroboration. Continue Chapter 64/65 Apsavya and other source families. Private comparisons and event data remain separate.

## 9 December 2026 — Sudarshana topical diagnostics

- Added [vectorized annual/monthly topic masks and explicit ring aggregation](../docs/timing-tests/bphs-sudarshana-topical-scoring-20261209.md), parity-tested against the scalar source adapter. Occupancy, unsigned source flags and direction-sensitive flags remain separate, not exact-event predictions.
- Next: run the separately frozen private retrospective pilot; retain short-period and full Chapter 74 doctrine gaps. Private evidence stays in the authorized private store.

## 9 December 2026 — Phaladeepika separate Kalachakra school

- Added [Phaladeepika 22 source map and verse-10 pada-order arithmetic](../docs/timing-tests/phaladeepika-kalachakra-source-map-20261209.md). First-period fraction scales a single sign's years, not the BPHS nine-row total. Keep verse 11's mnemonic school, uncertain subperiod start, wrap policy and Bharani-3 printed discrepancy distinct. No outcome scoring.
- Located Sharma BPHS volume II chapter 66, pp.472–497, as a lead for explicit Savya/Apsavya tables; available OCR cannot verify cells. Obtain a legible edition before claiming a resolved reverse-wheel mapping.

## 9 December 2026 — shifted-star and natural period families

- Implemented [Phaladeepika 19/21/22 shifted-star periods, Nisarga and actual solar-year clock](../docs/timing-tests/phaladeepika-shifted-stars-nisarga-20261209.md). Three alternative starting seeds plus Janma reference, four explicit balance conventions, complete major/subperiod trees, age-only natural sequence, same-lord overlap diagnostic and actual return clock. Source disagreement over fixed 60 versus measured duration and Lagna placement preserved.
- Synthetic regressions and 162 invented legacy-Janma parity settings passed; real astronomy smoke used only invented epoch and tropical/Lahiri frames. No personal scoring. Next: bind source outcome rules and collate 22.11 mnemonic/subperiod interpretations.

## 9 December 2026 — Phaladeepika ordered outcomes and placement diagnostics

- Added [source-indexed outcome binding and placement diagnostics](../docs/timing-tests/phaladeepika-outcomes-and-placement-20261209.md): separate 12-row general and 9-row Vimshottari lists, all 81 ordered MD/AD positions with a separately conditional 21.4 branch, distinct 21.41 schools, corrected three printed labels, partial witness sensitivity, and explicit unknown facts.
- Added exact generic 120-year topic exposure; broad spouse and wealth coverage demonstrates why background time must be retained. No individual event, risk, or personal fit score.
- Added lunar bands, relative sign counting, dignity and combustion, vargottama, and competing dusthana pair readings as separate diagnostic modifiers. Remaining Chapter 20 doctrine, deep hierarchy, and exact outcome semantics are not claimed complete. Next: Chapter 20 house-lord and transit-conditioned rules; preserve independent validation boundary.

## 9 December 2026 — Phaladeepika house-lord and transit-gate layer

- Added [Chapter 20 house-lord and transit timing gates](../docs/timing-tests/phaladeepika-house-lords-transits-20261209.md): 24 selective rows, explicit local strength and placement readings; ordinal, relative-house, phase, functional-lord and manifestation flags; 34–38 and bounded 59–62 transit conditions. Verse 62 binds lunar condition to its natal-Lagna house topics. No forced net polarity.
- Added classical sign/relationship chart-fact bridge, exact clipping of supplied intervals and explicit left-held astronomy sampling. Strength, combustion/motion facts, exact crossing policies and broader Chapter 20 dependencies remain open. Invented-input tests and live 16-cell two-frame smoke only, no personal scoring.
- Clarified the original 90-column benchmark versus later source coverage, and recorded a full Chapter 20 verse-status ledger. Next: 15.30/45–54 relationship and node rules, 56–57 and Chapter 26 transit tables; freeze an integrated bounded candidate and evaluate separately from the legacy grid.

## 9 December 2026 — Phaladeepika yoga/strength/Gochara layer

- Added [relationship, strength, yoga and transit rule layers](../docs/timing-tests/phaladeepika-yoga-gochara-20261209.md): five relation predicates, two Jupiter strength thresholds, bounded yoga/node and dignity-arc rules, 36 Vedha mappings, 96 selective topic positions, sign thirds and Latta witness arms. No net polarity or individual forecast.
- 17 new generic regressions; Moira 7.0.0 invented J2000 smoke: 1260 planet-day points, 626 base favourable, 425 after Vedha, 162 after phase; 180 Sripati 20.60 bridge assertions. Live Shadbala failed on unsupported VSOP87+DE441 gravity identity; classifier tested on supplied totals only. Do not relabel provider.
- Next: source-bound Saptashalaka and Anga Graha, then Ashtakavarga/Sarvatobhadra dependencies; freeze bounded integrated candidate and test separately from legacy grid. No personal scoring or retry of earlier blocked operations.

## 9 December 2026 — Phaladeepika star-grid and contributor transit layer

- Added [star grids and contributor-specific Ashtakavarga](../docs/timing-tests/phaladeepika-star-grids-ashtakavarga-20261209.md): 14 Saptashalaka pairs; all five 27-star Anga templates with local witness difference; 81-cell supplementary Sarvatobhadra grid and ray/star contacts; three complete 337-point raw tables plus labeled Kapoor spot hybrid; exact degree Kaksha contributors and distinct threshold arms.
- 14 focused tests; live Moira invented J2000 two-frame smoke on 1,260 planet-day points/table. Phaladeepika Sastri 701 BAV>4, 669 favourable Kaksha, 398 intersection. Seven-target line contact vectors differ in 447 samples under 27/28 counting. No individual scores or predictive claim.
- Next: freeze and exercise bounded integrated Phaladeepika transit/period candidate with invented labels; preserve exact-vs-sampled exposure and unresolved SBC/strength/crossing dependencies. Previous blocked operations not retried.

## 9 December 2026 — bounded Phaladeepika integrated synthetic experiment

- [Frozen specification, runner and full synthetic results](../docs/timing-tests/phaladeepika-integrated-synthetic-20261209.md): 582 arms per chart/frame, eight artificial chart/frame settings, 4,656 arms and 18,624 score rows; ten new tests, 515 total. Actual rational period boundaries intersect daily held transits; definite/possible conditions and structural noncoverage separate.
- Planted arm hit all three available synthetic labels (3/9 fixed slots), z 2.4903, excess 26.7062 pp; best z 4.5132 matches only one label on a different invented origin. Grid-shift exceedance 38.19% planted, 91.79% negative definite. Do not treat synthetic checks as independent validation or choose methods only by z.
- Next: extend the source library to Jaimini and Zi Wei, preserve multiple score metrics and genuine unused-evidence validation. Previous private scoring/transfer blockers not retried.

## 9 December 2026 — Jaimini and related sign-period calculation layer

- Recovered interrupted implementation; [source audit and bounded calculator](../docs/timing-tests/jaimini-sign-periods-20261209.md) includes Chara count/sequence/dual-lord variants, exact subperiod partitions, supplied-seed Sthira/Yogardha/Trikona, separate modern Narayana progression/exception/second-cycle/AD rules. Corrected unsupported reversed modality attribution to Rao. Source and engineering choices separated.
- Twelve focused tests; invented two-frame 576 schedules and 13,824 child partitions, 80 distinct schedules summed within settings. No personal scores; earlier blockers unchanged. Next: source-specific non-mortality sign-Dasha outcomes (BPHS 50, Jaimini 2.4), remaining Navamsa/Kendradi/Drig and Zi Wei source coverage.

## 9 December 2026 — BPHS and Jaimini sign-period outcome binding

- Added [bounded source outcome registry and exact interval adapter](../docs/timing-tests/bphs-jaimini-sign-outcomes-20261209.md): BPHS 50 selective major/child thematic predicates, Paka/Bhoga alternatives, JUS 2.4 Dvara/Bahya and cancellation, phase/point interpretations. Source-specific translation/coordinate differences retained; missing facts unresolved; no actual events or personal inputs.
- 12 focused tests; invented 8-setting Moira smoke 384 major arms, 6,912 pieces, 2,688 exposure checks, 64 Dvara arms, 16 closing-sutra arms, 18,432 child configurations. All 192 matched witness and 128 coordinate comparisons changed at least one selected topic duration vector. No predictive validity established.
- Next: complete remaining Navamsa/Kendradi/Drig and Zi Wei civil-age/annual-star methods; keep source and independent-event evaluation separate. Full strength/Argala, exact transit composition and earlier private blockers remain open.

## 10 December 2026 — additional Jaimini/BPHS sign-period families

- [Navamsa/Kendradi/Drig/Lagnadi source calculations](../docs/timing-tests/jaimini-additional-periods-20261210.md) implemented. Source/engineering readings remain separate. Classical Drig literal 9/10/11 retains 12 occurrences but 10 unique signs for dual Lagna; later Rath repair restores 12. Three direction alternatives, two durations; no silent deduplication. Navamsa nine-year/Abhimukha seed, unresolved progression sensitivities; Kendradi ordered house groups/strength tie permutations; Lagnadi measured/angle seed and exact partial period with supplied years.
- Ten focused tests; invented Moira smoke 168 schedules (24 Navamsa, 96 Drig, 32 Kendradi, 16 Lagnadi), 288 nine-part partitions and 8 crossing pairs. No real-event scores or predictive validity. Prior frozen results untouched. Next: Zi Wei civil-date/virtual-age and remaining annual-star families; retain unresolved Jaimini strength, Mandooka/Karaka and outcome dependencies.

## 10 December 2026 — Zi Wei annual families and calendar bridge

- [Annual star families, decade progression and civil date](../docs/timing-tests/ziwei-annual-families-calendar-20261210.md): two distinct twelve-star annual sequences; corrected branch-order decade walk with legacy reproduction; bounded modern childhood, three separate age/natal/annual boundary selectors, date-only Li Chun ambiguity. No personal scoring.
- 32 Zi Wei tests; 562 full tests passed; 200-year two-library sweep, 1,600 boundary assertions, zero Lunar New Year date disagreements, max term difference 53.991302 seconds. Audit zero errors and four existing warnings.
- Next: source-separated annual transformations/mobile-star rules, upstream lunar-month/hour and leap-month chart coherence, generic period interval binding; extended childhood and lunar-birthday comparator remain open.

## 10 December 2026 — Zi Wei natal binding and transit overlays

- [Four Transformations, mobile stars and natal binding](../docs/timing-tests/ziwei-transformations-transits-20261210.md): four complete source table arms (one provisional transcription), two Kui/Yue placements, optional moving Qu, explicit current-year Lu/Yang/Tuo and Jie Shen versus retained legacy reading. Coherent 18-target natal core, separate annual/decade transformations, month/day/hour palace geometry, two monthly stem readings.
- 12 new tests; 574 full repository tests passed. Generic 207,360 configurations and 414,720 bitmask parity assertions against old vectorized core. 46,080 annual overlays; 10% or 20% target changes depending on table; 90% monthly-stem differences on designed grid. No predictive evidence or personal inputs.
- Next: civil lunar date/hour and leap-month witness coherence, exact interval binding and source-defined event-domain clauses. Nanyang coarse transcription remains provisional; separate scanned Geng variant not admitted after screenshot failed. Prior private blockers unchanged.

## 10 December 2026 — Zi Wei civil birth conversion and exact event intervals

- [Dual-witness civil conversion and period intervals](../docs/timing-tests/ziwei-civil-calendar-intervals-20261210.md): 96 birth-chart arms across clock, late-Zi, year boundary, leap month, calendar date provider and year-boundary provider. Exact half-open event interval segments at decade, annual, month, day and hour resolutions; DST and ambiguous date-only windows preserved. Four Transformations bound across all time cycles; mobile stars restricted to source-supported scopes.
- Full 1901–2100 daily audit: 73,057 dates, 0 day-pillar disagreements, 30 lunar-date disagreements in one near-midnight 2057 new moon, 0 hour-bin disagreements, 240 direct hour checks, 2,448 solar-term boundaries, 0 year/month pillar disagreements. This is one astronomical event, not 30 independent discrepancies.
- New exact interval regressions cover late Zi/LNY, Li Chun, leap month day 16, DST, 23/25-hour date windows, the 2057 month conflict, exposure conservation and major-decade transition. No event scoring.

## 11–12 December 2026 — Zi Wei historical meridians and integrated clock/date axes

- [Historical calendar meridians, time scales and birth-clock bases](../docs/timing-tests/ziwei-civil-calendar-intervals-20261210.md): published date labels use UTC+8 before 1914, Beijing LMT UT1+7:45:40 in 1914–1928, UT1+8 in 1929–1971, and UTC+8 from 1972. The Qing calendar's underlying pre-1912 calculation used a 1742 method and Beijing apparent solar time; its issued date labels are reproduced by UTC+8. Keep that historical algorithm distinct from the modern apparent-solar reconstruction.
- Added date-only issued solar-term overrides for Minor Snow 1912, Autumn Equinox 1913 and Major Cold 1979, with explicit Jie/Zhongqi classification. All three are Zhongqi; their computed and issued dates remain in the same lunar month, with unchanged lunar-year, Li Chun-year and solar-month labels. They are not Zi Wei lunar-month/year boundary shifts. Exact Li Chun comparisons reject mixed UT1/UTC scales; the 1971/1972 crossover fails closed.
- civil_birth_candidates now crosses independent clock and calendar-meridian axes; the compatibility default remains 96 candidates. ziwei_period_axes.py supplies matching point-state and half-open interval adapters. It uses a 15-minute detection grid with microsecond bisection, verifies exposure conservation, and fails closed at ambiguous historical meridian windows.
- Birth-clock alternatives remain separate: birthplace civil, DST-removed standard, local mean solar, local apparent solar, Beijing UTC+8 and explicit fixed offset. Swiss Ephemeris time_equ is reused; NOAA comparison remains 2,400 noon samples, 52.13 s maximum and 18.86 s mean absolute difference.
- Full third-witness audit: ChineseZodiac Open Chinese Calendar Data v1.0.0, CC BY 4.0; 24 consumed files hash-verified; 73,049 daily rows and 4,800 solar-term labels. sxtwl 2.0.7 matches all compared fields including solar-year pillars. lunar-python 1.4.8 differs on 30 lunar-day rows and one lunar-month field in the single 2057 new-moon event. The three issued Zhongqi corrections do not change any Zi Wei lunar-month/year or solar-month pillar in their respective dates. Compact report: tools/timing_tests/ziwei_third_calendar_witness_audit_20261212.json. Dataset files were not copied into the repository.
- HKO's current 2057 table and ChineseZodiac v1.0.0 assign lunar month 9 day 1 to September 28, matching sxtwl. lunar-python and modern DE440/Moshier/DE442 timings favour September 29. HKO's table is provisional; preserve both the issued-date and ephemeris forecasts.
- Verification: 636 full-repository tests passed under Python 3.12.3; repository audit 0 errors/4 existing warnings; active-repository preflight, Python compilation, changed-document relative links and git diff check passed. The independent third-witness audit hash-verified 24 dataset files, compared 73,049 daily rows and matched all 4,800 solar-term labels. No personal inputs, private birth records, event scoring or individual results are included.
- Remaining: recover source-backed regional historical birthplace clock standards; continue source-defined annual/month/day/hour outcome clauses; then freeze private evaluation and use only the authorized private evidence store.


## 2026-12-12/13 — Harbin historical clock intervals (corrected 2026-12-13)

- Harbin Time is confirmed as a distinct Chinese Eastern Railway standard from 1903 to 1932, with multiple adjustments; no single absolute offset is established for the whole interval.
- JACAR B12081037400 and B12081039400 establish a one-hour relative advance from 1917-07-16 and restoration from 1918-01-11. Neither record gives the base UTC offset; the earlier +08:23 claim is withdrawn.
- JACAR B12081048900 places Harbin time 90 minutes ahead of Irkutsk time in August 1919. This is a relative timetable comparison, not evidence of a Harbin DST interval.
- The 1924 NDL guide and the 1925 national timetable transcription support UTC+08:26 for those editions only.
- The 1926 Bradshaw +1h23 CER/SMR relation is direct; UTC+09:23 is only a conditional candidate if the two differently named South Manchuria clocks are equivalent.
- The 1928–1932 +08:30 legacy database candidate remains low confidence.
- JACAR B04011418700 documents the 1932 sequence: Xinjing-time announcement from April 1, implementation in the Harbin-centered area from November 15, and CER transition at midnight November 17.
- The 2019 Manchukuo almanac study confirms the change from the 120°E to 135°E reference meridian beginning with the 1937 almanac. The original 1936 regulation image remains uninspected.
- No default Harbin offset is selected. Full chronology: docs/timing-tests/china-harbin-time-timeline-20261212.md.

## 2026-12-12/13 — Quanshu, Jielan and Xudaozang source binding

- Quanshu Vol III: all 36 annual clauses bind their named stars to natal star occupancy at the target palace; Tai Sui/minor limit remain separate moving coordinates. Natal Life is required only when the source says 守命.
- All 24 favorable/adverse clauses have source-group-specific birth-year filters. Repeated groups and ambiguous continuation tokens remain separate. The 12 annual Tai Sui star lists have no birth-year filters.
- Recovered the same-volume per-star dignity table for 21 stars (Vol III lines 463–742). The helper remains diagnostic-only because same-volume examples conflict with a simple binary join to annual 入庙/不入庙 headings.
- Jielan/Jingxiang Ji remains a competing method. The current Shixingji text is a 2025 modern edited composite with an attributed 1581 base; annual-table placement in Jielan Vol. II remains editor-attributed pending direct facsimile collation.
- The 1607 Xudaozang text remains a separate 18-Flying-Stars system, not merged with modern 14-star Zi Wei. NLC shelf volumes 167/168/169 covers were checked as 卷之一/之二/之三. The birth-hour section on Volume I PDF pages 11–24 has 36 distinct branch/position slots and 37 transcription occurrences because 亥时上四刻 appears twice under 天贯分宫 and 又天贯分宫. The two wordings are preserved. The public registry uses short source anchors and editorial paraphrases, not long copied clauses. Upper/middle/lower is ordinal only; no minute conversion or equal-duration assumption is admitted. Scan presence is verified, but glyph-level collation is incomplete.
- No personal birth records, interviews, private event histories or individual outcomes were used or added.


## 2026-12-13 — Harbin / Zi Wei continuation verification

- Full repository suite: **726 tests passed** under the project Python 3.12.3 virtual environment.
- Focused China/Zi Wei source and binding suite: **90 tests passed**. After replacing literal personal-name strings in privacy guard tests with generic markers, the two affected test modules also passed all **21 tests**.
- Repository audit: **0 errors, 4 warnings**. The warnings are the existing unverified hosted branch-protection/secret-scanning/push-protection controls and missing repository licence.
- Canonical repository preflight passed; active exclusive task lock still matches the timing-method-coverage branch and draft PR #54.
- Changed-document relative-link check passed for 13 Markdown files. The exact public-payload privacy scan checked 32 changed/new files and found no private birth/name/event markers, no email addresses, and no unexpected data/binary artifacts.
- IANA mailing-list URL with encoded @ was verified HTTP 200. Git whitespace check passed.
- The AGENTS.md reference to a privacy/portability manifest remains unresolved: no such manifest file was found in the active checkout. The public/private boundaries in README.md and docs/astrohd/README.md were read and followed; no private evidence store was opened.
- Public research commit a8b6a0d (a8b6a0dd9cae12ed64c8609fc630d35247f9caa8) was pushed to research/timing-method-coverage-20261206; GitHub remote head was verified to match. PR #54 remains OPEN and DRAFT. GitHub reports mergeable=CONFLICTING with main and no new hosted checks on this head; the earlier hosted run is from an older commit and does not validate this head. No PR merge was performed; main was merged into the research branch to reconcile the three shared documentation files.

## 2026-12-13 — Guangxi, Macau and early PRC regional-clock source recovery

- Guangxi 1933: inspected the NLC primary report *廣西省採定標準時刻之經過*. It contains provincial approval instruction 秘字第五七八四號 dated 1933-09-01 and selects 110°E / UTC+07:20; no separate first-use day is stated. The 1938 monograph (printed May 1938) still documents 110°E.
- Feng Lei 2020 reports Guangxi's later wartime sequence as 1938 Zhongyuan UTC+08, 1939 Longshu UTC+07. The cited Gazette footnotes document the 110°E standard, not the local 1938/1939 transition orders; those exact dates remain secondary/year-level candidates.
- A handwritten, undated and unsigned annotation on PDF p.3 of the 1938 Guangxi monograph reports approval to use 120°E from 1942-11-01. The note is not the original 1942 order; author/provenance are unknown, and the final phrase is not securely legible. Registry keeps the rule non-default.
- Macau primary scans: DIL 764 (BOCM no.9, 1942-04-30) confirms a one-hour advance at 23:00 on April 30. DIL 781 (BOCM no.21, 1942-10-10) revokes DIL 764 and says clocks should be set back at 23:00 on “o próximo dia 17”, without naming the month. Project Armillary reads October 17; the 2018 IANA chronology reads November 17. Both candidates remain.
- Xi'an: Xinhua 2015 reproduces the 1949-11-02 municipal notice effective 1949-11-03; original signed notice not yet found.
- Chengdu: the 2010 IANA discussion reproducing Hassid’s translation of Guo 2003 reports 1949-12-27 as the announcement date, but also identifies it as liberation and says the change was announced about ten days later. The 2014 correspondence quotes the more specific 1950-01-06 Garrison Command instruction and daily-noon-siren procedure. Original notices not yet found.
- Tibet: the 1954 almanac exemption is reported but the original page is not inspected. IANA's tzdb note cites Tubten Khétsun memoir translator's introduction for a 1959 withdrawal; a 2010 IANA discussion reproducing Hassid's translation of Guo 2003 reports Beijing Time in the latter half of 1960; Feng Lei 2020 says after 1959; the 2014 IANA correspondent calls the second-half-1959 date conjectural. Preserve a 1959 Beijing-Time candidate and a latter-half-1960 candidate against UTC+06.
- Added primary-source provenance records and tests; no personal birth records, interviews or private evidence were used.

## 2026-12-13 — China regional-clock final pre-publication verification

- Full repository suite: **729 tests passed** under the project Python 3.12.3 virtual environment; focused China historical civil-time suite: **26 tests passed**.
- Canonical repository preflight and exclusive task-lock checks passed on research/timing-method-coverage-20261206.
- Repository audit: **0 errors, 4 warnings** (the existing unverified GitHub-hosted controls and missing repository licence).
- Changed-payload scan: **9 files checked, 0 private markers, 0 email addresses, 0 binaries, 0 broken relative links**. Registry source references and the critical Macau/Tibet candidate invariants passed. git diff --check passed.
- No personal birth records, interviews, private outcome evidence or individual scores were used or added.

## 2026-12-14 — 1948 postwar revision and 1954 regional-clock evidence

- Directly inspected the NLC scan of the 1948 Highway Bureau circular in *公路公報* Minguo year 37, issues 24–25, PDF pages 14–15. Circular 發文總字第七二三○○號 is dated 1948-04-13, issue cover 1948-04-30, and cites Interior Ministry letter no. ○四六九 (1948-03-03) and Transport Ministry order no. 六一○四 (1948-03-30); reinspection corrected prior date/number transcription. The circular says the postwar zone boundaries were revised after restoration of Northeast China and Taiwan and reports Executive Yuan approval; the exact approval date is not printed.
- The attached national zone map is present and visually inspected but not georeferenced. The prior apparent duplicate Changbai was a transcription error; see the subsequent high-resolution reinspection correction below.
- Feng Lei 2020 footnote 55 cites the 1948 rule *跨越中原陇蜀两区各铁路采用标准时间办法* in *交通公報* volume 11, issue 14. The article reports its Ping-Sui/Xiang-Gui-Qian scope, unchanged Longhai cross-zone method, and Zhangjiakou/Dong’an time-change stations. The original Traffic Gazette issue has not been retrieved; this remains a secondary paraphrase and a railway-only candidate.
- Improved the 1954 *天文年历* bibliographic record (Purple Mountain Observatory, catalogue record 10253517); the original time-zone page remains uninspected. Guo Qingsheng 2003 and later citations report that the almanac described temporary 120°E time outside Xinjiang and Tibet while a new formal zone division remained under study.
- Added direct contemporary evidence from *People’s Daily*, 1954-06-22, p.3: the Purple Mountain Observatory eclipse-prediction table states Gansu uses 120°E and Xinjiang/Tibet use 90°E. This is direct evidence for the published astronomical time basis, not every household or institutional clock. The registry records 1954 as a direct PRC astronomical witness; an earlier 1948 ROC administrative telegraph witness was subsequently recovered. Exact customary-clock adoption remains unknown.
- Updated the public registry and China historical civil-time document with separate 1948 policy-map and railway records, 1954 source provenance, and tests preserving the then-reported 1948 transcription reading (subsequently corrected) and 1954 regional clock alternatives.
- Focused China historical civil-time suite: **30 tests passed**; full Python 3.12.3 project suite: **733 tests passed**. Canonical public-repository preflight passed. Repository audit: **0 errors, 4 existing warnings** (unverified GitHub-hosted protections and missing repository licence). Changed-document relative-link check: **0 broken links** across 5 Markdown files; changed-payload email/binary scan: **0 hits** across 7 files; `git diff --check` passed. Fresh hosted CI after the next commit remains pending.
- No personal birth records, interviews, private event histories, individual outcomes or private evidence were used or published.

## Next safe action

1. Run the full test suite under the project `.venv` and the repository audit; resolve only regressions introduced by this change.
2. Run canonical-repository preflight, relative-link validation, exact-payload privacy/source-text scan and `git diff --check`.
3. Review the complete public diff, commit and push to the existing `research/timing-method-coverage-20261206` branch.
4. Verify the exact GitHub head and fresh hosted checks. Keep PR #54 OPEN, DRAFT and unmerged.
5. Continue locating the original 1954 almanac time-zone page and 1948 Traffic Gazette volume 11 issue 14; georeference the reverified 1948 map with historical territorial boundaries and source uncertainty. Continue original Xi’an/Chengdu notices, Guangxi 1942 order and Xudaozang glyph-level collation. Preserve all unresolved dates and clock contexts.
6. Do not score personal outcomes in this public source-discovery task; any later validation must use a separately frozen protocol and the authorized private evidence store.

## 2026-12-14 — Xudaozang primary-scan collation update

- NLC Volume I scan (续道藏第167册) PDF pages 11–24 were visually reviewed. Downloaded scan size: 22,720,525 bytes; SHA-256 `ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760`.
- Four confirmed transcription variants: (1) 寅時中四刻, scan `輕快` vs Wikisource `輕怏` (p.14); (2) 午時末刻, scan `先剋母` vs Wikisource `先剋毋` (p.18); (3) 戌時中刻, scan `快樂` vs Wikisource `怏樂` (p.22); (4) 戌時上四刻 closing glyph, scan `續` vs Wikisource `績` in `損妻換續` / `損妻換績` (p.22). The 戌 upper source anchor `先刻父` agrees across the witnesses; the earlier contrary comparison was withdrawn.
- Full-transcription character search: `怏` occurs exactly twice (lines 109, 173), both in the birth-hour passage, and both corresponding scan glyphs are `快`; `毋` occurs twice (lines 141, 2911), with the birth-hour occurrence at line 141 reading `母` in the scan and the unrelated line 2911 not yet collated; `績` occurs once (line 171), where the scan reads `續`.
- Both 亥時上四刻 occurrences are visible on NLC p.23 under `天貫分宮` and `又天貫分宮`; their distinct wording remains separately represented. The registry and public document explicitly retain full-clause collation as incomplete; selected variants are not claimed to be exhaustive.
- Updated the machine-readable registry, method document, docs index and regression tests. No modern-minute conversion, empirical outcome scoring or personal validation was introduced.
- Focused Xudaozang registry suite: **14 passed**. Full project suite: **737 passed** under Python 3.12.3. Canonical preflight passed; repository audit **0 errors / 4 existing warnings**; changed Markdown links **0 broken**; raw email hits **0**; binary hits **0**; personal-identifier hits **0**; two generic negative-test sentinels are expected; `git diff --check` passed.
- Research commit `5c983a682d056d60cddfb06c13d2c942fa714332` is pushed and the exact remote head verified. PR #54 remains OPEN/DRAFT/unmerged. GitHub Actions run #248 (`Universal repository compliance` / `Deterministic repository audit`) passed on this head.
- No personal birth records, private interviews, event histories, individual outcome scores or forecasts were used or published.

## Updated next safe actions

1. Continue full character-by-character collation of all 37 birth-hour source occurrences, including the other Wikisource 毋 occurrence at line 2911 and any remaining 怏/績/續 confusions, preserving the scan/transcription witness distinction.
2. Retrieve the original 1954 almanac time-zone page and 1948 Traffic Gazette volume 11 issue 14; georeference the reverified 1948 map with historical territorial boundaries and source uncertainty.
3. Continue Xi’an/Chengdu notices, Guangxi 1942 order and Jielan facsimile research. Keep personal outcome evidence in the authorized private store only.
4. Keep PR #54 open, draft and unmerged until the broader source coverage is ready for review.

## 2026-12-15 — verified source-separated geometry and archive recovery

- Implemented explicit annual placements, historical current-year anchor candidate, alternative minor-cycle coordinates, separate limit-layout contract and explicit opposition; trine remains external comparator. No cycle/age or general contact assumptions.
- Corrected natal section inventory and independently checked ten primary-scan opening-prose strength clauses. Unknown branches remain unknown; lookup tested across 120 coordinates.
- Directly inspected Xi’an 1936 newspapers March 26, April 4 and October 3: three simultaneous clock bases, planned rather than adopted 105°E standard, and a 45-minute relative discrepancy. July 28 article heading located, continuation not checked. No absolute time inferred from the last notice. Direct Tibet translator introduction and later competing transition evidence preserved. Peking University catalogue confirms historical holding for 1948 Gazette volume 11 issue 14, not issue contents.
- Independently verified 1581 Jielan edition catalogue entry; no legible annual-table facsimile from public previews, and publisher unavailable. Relevant pages and adjacent leaves must be acquired with authorization. Remaining original Gazette, almanac, general contact geometry/glyph collation and independent validation remain open.
- Full project suite **761 passed**; canonical preflight and audit **0 errors, 4 existing warnings**. Six focused runs and one full run, 17.56s observed test time (3.02% of 582.12s), zero forced redundant-green time. No personal records or private evidence used or published. Keep draft unmerged.

## 2026-12-16 — all birth-hour first anchors, natal openings and remaining Xi’an notices

- All 37 source occurrences (36 slots) direct opening-anchor verification, exact PDF pages and pinned raw-line locators; seven selected variants total, no complete character-level collation claim or conversion to modern minutes.
- All 17 named natal opening prose sections checked; sixteen separable explicit strength groups plus unresolved 文昌 旺樂午戌. Distinct preferred-place summary of sixteen selected groups, Vol I pp102–104, retains broader/combined group names and conflicting branch preferences. Check all 204 prose coordinates; unknown remains unknown. No event scoring.
- Original May 15, July 28, August 1, August 5, October 3 1936 Xi’an primary notices now establish investigation plans, explicit broadcaster 120°E clock, and separate relative 60/50/45-minute reports. No universal local offset inferred.
- Rare-book catalogue entry 4051 maps via institution code 1881 to Anhui Provincial Museum; historic holding, current access and annual-table text unconfirmed. Full historic Tianjin catalogue entry for 1954 almanac verified with call number, not original time-zone page. Nonbinding public-institution requests sent for three outstanding originals; no cost authorized, no correspondence included.
- Full suite **765 passed**; focused suite 35, audit 0 errors/4 existing warnings, canonical preflight. Observer: 13.32s test time (3.75% of 355.58s), one focused and one full invocation, 0 redundant-green time. Continue remaining full clause and geometry collation; independent validation remains unfrozen, no personal records/scores in public repo.


## 2026-12-16 further continuation — auxiliary stars, contact geometry and original time-policy gazette

- Four auxiliary star placements from Volume I pp38–40: direct 龍池/鳳閣 birth-hour directions, and 三台/八座 lunar month/day formulas with separate inherited-forward/reverse day candidates. Age palm-method pp9–10 has six decade anchors fitting reverse sexagenary residue, but no absolute age, epoch, or civil/lunar age default.
- New direct geometry: Vol III pp52–53 四-step 亥卯三方, p57 三合-qualified 拱, p58 limit-place triplet; not universal contact mappings. Vol II p27 四正 verse explicitly names four houses whose Vol I headings are 1/4/7/10; separate consecutive-house coordinate variants, not modern four-contact geometry.
- Nine direct source semantic target/layer records, including at-birth/first-limit distinctions, explicit Body/Life vs limit contact, annual adverse encounter separate from limit-contact and ten-year window. No generic contact mapping or star-layer default. Separate executable preferred-place witness checks 192 coordinates and explicit combined status; no blending or adverse inference.
- Original national government gazette 渝字945, 1945-12-29 p6, directly inspected twice by separate readers. Prior Executive Yuan authorization 1939-05-11, amendment 1945-11-26 and approval by that date; exact separate approval, effective and local clock adoption days unknown. Original and 1946 reprint confirm 82.5E 崑崙區, withdrawing prior OCR Kashi claim; daily agency-clock calibration prescribed. Policy lower bound, five meridians, and public signal rules distinct from actual civil clock use.
- Local full suite **776 passed**; focused Xudaozang 54 before final angular addition, China 35; canonical preflight passed; audit **0 errors / 4 existing warnings**. Telemetry 13.93s of 348.56s (4.00%), two focused and one full, zero forced redundant green time. Exact GitHub publication/CI to be separately verified. No private birth records, individual outcomes, interviews or correspondence published.
- Remaining: original 1948 railway Gazette, 1954 almanac and Jielan pages (nonbinding inquiries outstanding, no fee approval); Guangxi 1942 and 1949–50 regional notices; full glyph/clause collation, exact generic geometry and layers, age/clock-boundary ambiguity. No personal predictive scoring until independently defensible protocol. Keep PR #54 open, draft, unmerged.

## 2026-12-16 — 1948 national-zone transcription and telegraph calibration correction

- High-resolution reinspection of the *公路公報* combined issues 24–25, printed pp.14–15, confirms Changbai 127.5°E, Zhongyuan 120°E, Longshu 105°E, Xinzang 90°E and Kunlun 82.5°E. Earlier duplicate Changbai, 120.5°E and Xinjiang label claims are withdrawn as transcription errors, not source defects. Issue cover says 1948-04-30; dated Highway Bureau order 1948-04-13 cites Interior letter 1948-03-03 and Transport order 1948-03-30 (卅 = thirty). Approval occurred by the Interior letter date, not necessarily on that date; article 8 specifies effective after approval. Attached 中國各地標準時區圖 map remains undigitized.
- Independent *交通部臺灣郵電管理局公報* vol.4 no.1, printed pp.10–11/PDF pp.11–12, circular 1948-06-12, republishes matching five-zone telegraph calibration instructions, including explicit provincial/partial assignments and a relative clock table. Article 14 prescribes institutional implementation **1948-07-01**; the nominal June 1 cover conflicts with the circular date, actual printing date unverified. Articles 6–9 distinguish regional clocks, a common Zhongyuan signal-reference clock and daily calibration; no household/city-clock compliance established. Shaanxi/Sichuan/Guangxi policy candidates and both broad Xinjiang/Tibet regional alternatives preserved, without a default clock. 1954 PRC astronomical-table evidence is separate.
- Original national 1948 Traffic Gazette issue remains outstanding. The Pingjin Railway Administration Gazette catalogue description supplies a new related lead, not yet a verified source record for the national railway order. No original almanac page or private evidence used.

## 2026-12-16 — source-internal zodiac geometry and separate hour/stage witnesses

- Direct 1607 Vol I pp26–27 chart recovers all twelve printed branch/zodiac/region labels, with normalized and modern names separately recorded. The two source chart diagrams (pp25–27) have clockwise increasing branch order but do not establish functional-house allocation direction. Vol III p19 prints 丑 with 金牛 contrary to the table's 酉 Taurus; retain both witnesses without a default.
- All 36 ordinal birth-hour slots / 37 occurrences now retrievable through an explicit branch/segment lookup with source line/page and literal anchor. Across occurrences: mother-first text 13, father-first text 11, explicit no-conflict wording 11, no parental marker in opening 2. Both 亥-upper occurrences remain distinct; no missing label supplied by analogy, mortality prediction or modern-minute conversion. Further selected primary-image review corrected nine paraphrase/domain records, especially the erroneous 午 upper kin-harmony/safety clause. The seven selected character variants remain the same; full collation remains incomplete.
- Vol I p11 twelve traditional hour labels: uncertain 己 in 屬中己 retained with contextual 巳 candidate only. Vol II p5 six day/yang and six night/yin branches explicitly declared, but p16 巳陰 diagram contradicts both prose and raw transcription. Vol II pp3–4 ordinal ke through eight and p12 hundred-ke day are separate scopes without unique conversion. Eight named stage attestations across seven stage names are source metadata only; no age, elapsed year or floor-minute inference.
- Archive enquiries checked at 01:10 UTC, no replies; no paid request authorized. The remaining original railway issue, 1954 almanac, Jielan leaves, Guangxi 1942 and Xi’an/Chengdu notices plus the new Pingjin catalogue lead remain open. Distinct historical timing variants still need a frozen executable and independently validated outcome test before predictive use.
- Verification: 69 integrated focused Zi Wei tests, 36 focused China tests, 791 full suite tests; audit 0 errors / 4 existing warnings. Canonical preflight passed; parent observer 13.79s of 374.62s, two focused and one full invocation, zero forced redundant green time at measurement. Final exact publication receipt follows push. No participant records, interviews, event histories, private outcomes or correspondence were used or published.

## 2026-12-16 — original Pingjin railway order recovered

- Directly inspected *交通部平津區鐵路管理局公報* vol3 no42, combined issues 31–60, PDF p3 index, p148 cover, p149 actual order. Issue and 總文37字第九八號 both dated 1948-05-04. National method reprinted without map, cites March 3 Interior and March 30 Transport notices; Zhongyuan 120°E, Longshu 105°E. The order explicitly notes the Ping-Sui line traverses both zones, permits office hours to follow regional time used by the local administration and prescribes Zhongyuan time for train operations in the bureau jurisdiction. The rule is not a proven actual clock change or all-region civil default.
- Separate candidate rows for scoped Pingjin/Ping-Sui train operations (UTC+08:00) and office hours (no specified local offset), lower bound order date not exact actual adoption. The still-unretrieved national 1948 Traffic Gazette cross-zone railway rule remains separate. No assumption about DST, station time changes or household clock use.
- Prior exact public branch head 3973ea51ff8dafddacf94e83bd6b5c1efcee9bd2, hosted compliance run #255 SUCCESS. The present increment will be separately verified and pushed to PR #54 without merging.
- Focused China suite 37 passed, full suite 792 passed; audit 0 errors / 4 existing warnings. Observer 13.75s of 63.51s, one focused and one full, zero forced redundant greens at measurement. No private records, individual outcomes or correspondence used.

## 2026-12-16 — two-witness Quanshu rules, 1607 houses and Guangxi archive lead

- Quanshu Vol III/Vol V digital transcriptions, birth-year-conditioned branch taboo clauses: compare separately supplied 歲限, generic 限 and 年 coordinates across all twelve birth branches, preserving 未 酉戌 versus 酉亥 and closing 蛇 versus 陀. Eleven birth branches have at least one explicit coordinate atom; 亥 remains an unresolved star/verse-only row. No inferred major/minor/Tai Sui identity, conjunction, outcome or score.
- Both witnesses specify a Zi-hour upper/lower partition; Shidian explicitly states five ordinal positions on each side. Source diagnostic accepts supplied 1–10, identifies Wikisource as parallel-supported normalization, and returns the previous-night/current-day textual side without a civil date or minute conversion. The named Tian Shang (子)/Tian Shi (寅)/歲限 (丑) clamp example is distinct from ordered and unordered adjacent-branch generalizations; neither is admitted as a historical general rule or event prediction.
- Direct 1607 Vol I scan verifies all twelve numbered functional headings and direct seven/five qualitative groups. House 12 is 相貌 (Appearance), not Parents; retain anomalous 五強宮 heading rather than emend it. Source named four angular houses and fifth/ninth trine pair; third textual term and full spatial orientation remain unresolved. All 24 consecutive-direction maps checked, both assumptions unselected; no weights.
- Direct selected image review of all sixteen later birth-hour occurrences (未–亥, pp18–24), restores omitted clauses and separates ambiguous kin/children/authority/marriage expressions. Both 亥 upper entries and seven selected glyph variants remain distinct, 戌 middle raw line pointer corrected to 173; full character-level collation remains incomplete.
- NCCU 2011 acquisition report item A0154 locates 1942 Oct–Dec Guangxi Gazette issues 1500–1576, NII AA12806367 separate 1934–1949 holdings. Neither verified the clock order or changed clock offsets/defaults; access, relevant issue and original text remain unknown. Nonbinding availability/quotation enquiry only; no payment authorized.
- Full project 807 tests passed (focused parent runs 8 and 239; separate lane tests 23 birth-hour, 38 China, 5 house). Parent observer 19.27s / 245.37s, two focused and one full invocation, zero forced redundant-green time. Canonical preflight and audit passed (0 errors / 4 existing warnings); exact remote/hosted receipt to be verified after push. Public-source and synthetic evidence only; no personal records, correspondence or individual outcomes.
- Next: original 1942 Guangxi, national 1948 railway Gazette, 1954 almanac page, Jielan facsimile, local transition sources; full 1607 clause collation and remaining timing geometry; historical clock-unit mapping and method freeze before independent empirical testing. Keep PR #54 draft/unmerged.

## 2026-12-17 — element/stage comparisons, annual-table reconstruction and full selected birth-hour review

- Located Nanyang Hall-labelled Vol V sections 49–52 via actual linked navigation: explicit ten-ke ordinal split, same named clamp, distinct period/Dipper source prose, and branch taboo/closing verse. Its displayed readings align closely with Shidian (including 未 酉亥 and 陀), not a separately verified historical edition. Both display only the final generic warning of the element/trigram verse whose five clauses are displayed in Wikisource Vol III 311–316. Third witness now explicit in coordinate helpers; no source or clock default.
- Quanshu Vol III element–trigram comparisons require an explicitly chosen element basis and supplied trigram, or opt-in partial modern eight-branch bridge. Across 720 synthetic combinations, birth-year Na Yin and Life-palace bureau elements agree 144 and differ 576. Separate Vol II stage text anchors Water/Earth at 申, Wood 亥, Metal 巳, Fire 寅, with explicit direction. Modern stage explanation matches 12/16 mapped branch/direction atoms; Earth 辰/巳 gives four direct counterexamples. No selected element basis, generalized trigram geometry, period layer, outcome or score.
- Annual group/stem table rechecked against 24 direct Wikisource coincidence clauses; restored omitted 天同 after 太陽 in 酉 adverse first group (Vol III line 431, supported Shidian line 163). Existing clause-level token list was complete. Modern reconstruction hypothesis tested against four complete transformation witnesses, two contact geometries, two alias policies, any/all group or Cartesian expansion. Broad Vol II model covers 141/164 listed group-stems (283/325 expanded), contact alone already 110/164, narrow union 96/164. Broad generates 405/710 potential group-stems including 264 unlisted; 23 listed unsupported, 38 simultaneous directional matches, six expanded source tuples on both sides. Unlisted is not false; no exact reconstruction or independent prediction claimed.
- Edited Jielan text: six explicit opposition pairs, four trines, preceding/following clamp candidate, 拱 as 四正 unresolved with two absolute-group readings. Two palace-element maps differ on six branches (one editor-reported alternate); eight explicit star-element assignments, specific natal Na Yin example and two period-priority statements. Do not import into Quanshu or attribute to 1581 primary facsimile. Public Shanghai work record and Jilin-edition bib lead, HKPL item URLs not independently readable; original leaves unresolved.
- All 37 birth-hour occurrences (36 distinct slots) now have direct selected image paraphrase/domain review metadata, with 21 earlier occurrences pp11–18 reviewed and nine prior records rechecked. Seven confirmed glyph variants unchanged. Full character/condition collation and clock mapping remain incomplete, no personal outcomes.
- Exact National Diet Library Xi’an 群眾日報 item reel 4, YB-AC28, Aug 9–Dec 31 1949, brackets Nov 1–3 reported notices; actual text/order unverified. No civil offset/default changed. Additional archival routes still pending lawful access, no fees authorized or correspondence published.
- Full project 831 tests passed (parent focused 18 before final locator regression; separate lanes 24 early birth-hour, 39 China, 26 all-Jielan and 7 final geometry, 8 table mechanism). Canonical preflight/audit passed 0 errors/4 existing warnings. Parent observer 13.70s / 545.46s, one focused and one full invocation, zero forced redundant-green time. Exact public publication/hosted receipt follows push.
- Next: complete remaining character/condition collation, recover 1581 facsimile, exact historic clock transitions and archival pages; investigate Xudaozang functional-house allocation direction and period roles, and freeze distinct candidate methods before independent real evidence tests. The public research remains separate from the private evidence store; PR #54 stays draft/unmerged.

## 2026-12-17 — direct Guangxi/railway dates and Zi Wei source diagnostics

- Guangxi 110°E: report preface dates implementation to 1933-09-15, separately from August application and September approval. A June 1938 monograph colophon and retrospective August directive are distinct evidence. No exact switch hour or household compliance verified.
- Railway Magazine identifies 1935-07-25 national train reference 120°E excluding northeastern railways, Pingdiquan and Tongguan station clocks 105°E, and signed clock differences by travel direction. The direct observation is bounded to its 1935 report, not extrapolated across all regional civil clocks. NLC Press reprint catalogue identifies volumes 76/77 containing targeted 1942 issues; the original notices remain unread.
- Quanshu North/South Dipper ordinal timing (major years 1–5 vs 6–10, minor supplied half only) requires a named witness classification. Six variants, joint/central/unknown distinctions, no automatic choices or event weights. The Vol. III literal clamp examples include a target-overlap anomaly; no silent repair. The Vol. II childhood sequence only supplies ages 1–6 and 15 and contradicts two straightforward unit-step continuations; keep ages 7–14 unknown.
- Xudaozang selected primary-image natal checks: seven verses; three birth-hour condition checks; separate temporal-combination evidence. Preserve raw witness readings and qualifiers, not inferred new sections or ages.
- Verification: 77 focused tests passed, then 840 full tests passed in the established project virtualenv. Initial system-Python full run was invalid due to missing project dependencies, and was corrected rather than treated as a green run. Observer 22.92s/796.78s total, two focused and two full runs, zero forced redundant-green seconds. Canonical audit and hosted exact-head receipt recorded separately. No birth records, interviews, individual evidence, correspondence or scores published.
- Remaining: original 1948 national railway order, 1954 almanac, 1942/1938/1939 orders, original 1581 Jielan table, further primary collation and historical period/calendar/geometry definitions. Freeze candidates before independent human event tests; source diagnostics and synthetic tests are not predictive validation.

## 2026-12-17 — exact Manchukuo clock jump and edited-Jielan timing recovery

- Native NAJ catalogue migration recovered item 719026 (August) and 718839 (December); two independent readers directly inspected both bilingual images. Decree 133 confirms 135°E mean solar domestic standard effective 1937-01-01, not the automated OCR's 130°E or incorrect numbers. Notice 3 sets Dec 31 23:00 old to Jan 1 00:00 new. Conditional official clock diagnostic recognizes half-open missing hour and exact derived UTC transition; explicitly supplied local hour/minute required. Actual record clock still unknown; not a universal civil default. 1932 Gazette and cessation, 1948 national railway, 1942 Guangxi and 1954 almanac still unresolved.
- Shixingji edited Jielan source plus parallel Tianji rendering: explicit first decade at Life and bureau age with two branch directions, separate minor starting age, Dou Jun month/day/hour ordinals and current-year Wen Chang lookup. Reuse modern numeric kernel where arithmetic agrees while retaining source variant. Natal twelve-star Tai Sui positions remain separate from annual meanings. Childhood 7–9 candidate composed from source direction and explicit reverse house mapping; names not literal. Narrow paired-Dipper and priority conflict recorded, not globally applied. Source lineage, effective calendar and 1581 facsimile unverified.
- Quanshu source-specific named Life relationships and Tian Shang/Tian Shi placements support finite geometry diagnostics. Literal Jie/Kong fixture cannot arise from natal same-layer hour formula (four bilateral target-hour matches); modern alternative quotation not an emendation. Xudaozang Tian Ku context contrast and Tian Lu/Tian Yin selected primary-image conditions and glyph differences retained, no universal positive/negative weights.
- Public source catalogue links and delivery-access references identified; outstanding original pages remain unavailable. No correspondence, unpublished record, personal birth data, interview or scores in public files.
- Verification: 7 new focused, 278 affected Zi Wei, 41 China focused then same 41 after explicit hour/minute guard; 849 full twice because material precision guard and registry metadata change between runs. Final full passed, audit 0 errors/4 existing warnings; observer 34.41s/760.88s (4.52%), three focused, one affected, two full; zero forced redundant-green seconds.
- Continue with exact primary archival access, full source collation, explicit calendar/geometry and outcome binding, then frozen independent outcome tests. The current work is source recovery and synthetic validation, not empirical demonstration.

## 2026-12-18 — direct 1932 administrative evidence, distinct Kwantung transition and particular Zi Wei outcome scopes

- Three direct Japanese-translation Manchukuo Gazette notices (April 1 Order 4, April 15 Instruction 10 and April 8 regional Instruction 473) corroborate administrative standardization on Xinjing time and provincial notices / institutional relay. No numerical meridian or exact April clock jump in these documents; 1932 contemporary Journal of Geography p298 equates Xinjing with Dalian, and 1934 official almanac p6 directly sets 120°E mean time. November Harbin and CER adoption remain separate. Chinese edition p7 not inspected.
- Separate Kwantung Bureau Gazette extra Notice 84 (NAJ 1688461 image 5) and September 11 covering letter (images 3–4) identify old 120°E, new 135°E effective 1937-01-01, old Dec 31 23:00 to new Jan 1 00:00, for Kwantung leased territory and SMR attached territory. Two new non-default rule rows with a dedicated gap diagnostic; exact 1907 original adoption day, 1945 cessation and actual record-clock basis remain unknown. No extrapolation to Harbin or all railways.
- Quanshu W II / S III six transformation-period contact candidates, five individually reported Hua Ji exception atoms, and three Dou Jun palace condition arms (wealth month, property/fortune year). Eleven topical palace clauses collated across two digital witnesses; role and adverse classification, spouse wording, scope/geometry, exception precedence and physical collation remain unresolved. Named source/layer/geometry required; combined rules are hypotheses and output no event predictions or scores. Annual moving Chang/Qu existence is attested separately; placement formula unresolved.
- Existing primary-page requests are still outstanding. Continue lawful holdings/fee-quote routes only; no paid request and no correspondence in the public repository. Original 1942/1948/1954 pages, 1581 claimed facsimile, 1907 Kwantung notice and successor-clock directives remain open.
- Verification: 7 focused Zi Wei, 43 affected China, 858 full tests pass in .venv; deterministic repository audit 0 errors/4 existing warnings. Observer: 17.01s testing / 509.53s elapsed, one full run, no redundant green time. Final exact-payload privacy/link/diff and remote publication receipt to follow.
