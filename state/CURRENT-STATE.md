## 2026-12-12 — China historical civil time and Zi Wei outcome coverage

- Verified canonical public repository and active task lock: u-dont-existDOTcom/astro-research, branch research/timing-method-coverage-20261206, draft PR #54. Former humandesign repository not used.
- Added a source-indexed China historical civil-clock registry and query helper. It returns multiple candidates and does not silently choose one offset.
- Added primary/near-primary timekeeping evidence: 1917/1918/1919/1932 JACAR records, 1924 NDL travel guide, 1925 national railway timetable transcription, 1926 Bradshaw railway guide, 1938 Guangxi government monograph, 1922 Shenbao newspaper and the 2014 IANA tz mailing-list record quoting Guo Qingsheng.
- Important newly preserved differences: 1900 customs UTC+8 vs 1902 wider coast standard; 1918 five-zone proposal vs 1919 retrospective dating; Changbai 127.5°E/+8:30 vs a 1938 government-source 125°E/+8:30 printed offset (125°E arithmetic gives +8:20); Guangxi provincial 110°E/+7:20 standard; Manchukuo government/almanac +8 through 1936 then +9 from the 1937 almanac; Xinjiang 1969/1975/1977/1986 clock directives; Beijing Time's disputed 1949 +7:56 apparent-solar arm and gradual 1950–1953 transition.
- Added a source-located Zi Wei Vol. II/III event/timing registry. The Vol. III annual branch table has 36 source-located clause records with chart-variable binding contracts. Wikisource, Nanyang Hall and Shidian Guji digital transcriptions were compared; Nanyang/Shidian appear aligned but their edition independence is unknown. Eighteen material/moderate or low-confidence differences and six OCR/transcription anomalies are retained, including the 巳 破財/發財 reversal. Long copied source transcripts were removed from the public registry; authored paraphrases, structured star/birth-year tokens and source locators remain.
- Corrected a source attribution: the cited Quanshu Vol. II lines do not establish a flow-day/flow-hour palace algorithm; the current geometry is now explicitly modern iztro v2.6.5. Added a separate Quanshu Vol. III ten-ke Zi-hour boundary candidate, not converted to modern minutes.
- Focused China/Zi Wei source and binding suite: 90 passed; the two updated privacy-guard modules: 21 passed. Full repository suite: 726 passed under .venv; repository audit: 0 errors/4 existing warnings; changed-document relative links, public-payload privacy scan and git diff check passed. Commit/push remains pending.
- Public artifacts contain no personal birth records, interviews, event histories, private theme mappings or individual scores.
- Next: keep draft PR #54 unmerged; inspect/reconcile its reported conflict with main and obtain a fresh hosted check on the new head, then continue China regional archival recovery (Guangxi 1942, Xi’an/Chengdu notices, Tibet 1959, Macau 1942) and finish glyph-level collation of the Xudaozang birth-hour segment clauses. No personal outcome scoring.
## Goal

Broaden the source-defined astrology timing-method library across traditions, preserve materially different source readings, implement only reproducible rules, and distinguish discovery, selection adjustment and independent validation. Broad method discovery is permitted; a method is not invalid merely because it was discovered among many candidates.

## Authority / baseline

- Active public repository: `u-dont-existDOTcom/astro-research`.
- The former `humandesign` repository is archived.
- Active timing-method branch: `research/timing-method-coverage-20261206`.
- Draft PR: #54.
- Separate interview/model-selection design branch: PR #52; it contains blank instruments and methodology, not participant answers.
- Personal birth records, interviews, event histories, response codings, individual rankings and private forecast outputs remain in the private research environment.

## Current checkpoint

- VedicPupil Chapter 65 is headed Kalachakra Navamsha Dasha; its 108 clauses across 12 Amsa groups align with Goud Chapter 65’s same nine-sign sequences. It is a distinct outcome-witness layer, not a separately specified period-arithmetic engine; all 26 clause-level wording differences remain separate.

- BPHS Chapter 61 has a seven-family 32-method Ayurdaya taxonomy. Verse 15's local thirty-kind Ashtakavarga count remains unresolved; the earlier 7×4+2 candidate fails to account for the Karana repeat, and per-table versus combined counting is unknown.
- BPHS Chapter 46 eligibility and sequence engines cover Ashtottari, seven conditional Nakshatra Dasha families, Shasthihayani, Kaala, Chakra and Yogini, with source/translation variants preserved.
- *Bṛhat Jātaka* IX has a source map and synthetic implementations for distinct Ashtakavarga transit, age-year and SAV rules.
- Zi Wei separates branch coordinates from natal palace indexes and has synthetic tests for classical decade/minor-limit and selected annual-star placements.
- Jaimini sign-Dasha duration, Antardasha and sequence variants are mapped; dual-lord hierarchy and direction rules remain incomplete.
- Generic timing controls use invented fixtures only.
- BPHS Kalachakra Dasha has a synthetic source calculator and 144 parent-MD/AD rotation checks. Chapter 64 now has 58 individual outcome-clause records across 54 numbered verses; the separate Goud and VedicPupil Chapter 65 witnesses each have 108 sign clauses with explicit verse/clause coordinates and all twelve Amsa boundaries mapped. Five VedicPupil Amsa markers occur mid-verse.

## Completed
- The Kalachakra candidate specification now freezes the source-rule contract and keeps every known alternative separate; external astronomical parameters (birth-time uncertainty, coordinates/time-zone, ephemeris/time scale and calendar conversion) remain to be declared in the private validation manifest before scoring; the Moira 7.0.0 ayanamsa set is separately frozen at 17 names for its derived/tropical input paths, while an already-sidereal supplied Moon bypasses ayanamsa calculation. The private parameter/event-coding prerequisites are handled only in the authorized private evidence store; no person-level inputs, narratives, codes, receipts or scores are present in this public repository.
- The Moira 7.0.0 Kalachakra option set is now source-verified: 17 named ayanamsa values (12 base systems plus five apparent star-anchor variants), all retained with no default. Moira Santhanam profile covers the 46.93 longitude-balance arm only; its two other source balance formulas remain separate candidates. The 17 ayanamsa options apply to derived-Moon and supplied-tropical input; supplied-sidereal input bypasses ayanamsa. Remaining external parameters are birth-time source/uncertainty, location/time-zone, actual ephemeris/time-scale receipt, and projection-clock choice. Moira’s Kalachakra result does not expose the UTC-to-UT1 source_mode, so the private runtime run must capture utc_to_ut1_with_truth and delta_t_from_jd_with_truth separately.
- Latest Moira/candidate-spec validation: 171 focused BPHS tests passed; 364 full repository tests passed; 526 AstroHD unit tests passed (6 optional skips) under the existing Python 3.12.3 project environment; audit 0 errors/4 existing warnings; canonical preflight, local links, privacy-marker scan and git diff checks passed. System Python lacked optional analysis dependencies, so full validation used the existing project virtual environment.


- Apsavya outcome instructions are correctly attributed to Chapter 64 vv.56–58 (Pramana Chapter 65 vv.56–58), separate from Chapter 46 row orientation. The same result framework applies to Apsavya; an already-Apsavya row is not reversed twice. The friend/malefic and enemy/benefic overrides have synthetic tests; the friendship taxonomy and natural benefic/malefic classification remain unresolved.

- Iyer's Chapter VII cross-references are to *Bṛhat Jātaka* Chapter VII, not BPHS Chapter 7. The Yavanacharya planetary values match *Bṛhat Jātaka* VII.1; Jeevasarma is cross-referenced to VII.9. Badarayana remains commentarial-only pending a primary witness.
- BPHS Chapter 66 v.69 defines Karana/Bindu and Sthana/Rekha; vv.70–72 describe construction and mark placement. The complement applies only to raw marks before purification.
- Interval-aware timing controls, common circular-shift nulls, chart-decoy aggregation and alert-burden calculations are implemented and tested with invented inputs.

- Latest exact-branch validation: 162 focused BPHS tests passed; the full repository suite passed 355 tests under the Python 3.12 project virtual environment; repository audit returned zero errors and four existing warnings; local documentation links, privacy scan, Python compilation and whitespace checks passed.

## Blockers / unresolved

1. Resolve BPHS Chapter 61 v.15's thirty-kind enumeration, including whether the count applies per mark table or across both.
2. Map v.12 half/double/add/subtract clauses without guessing.
3. Interpret v.5's 100/120-year scale wording.
4. Locate a matching Jyotisha *Prakriyamala* witness.
5. Obtain an authorized D. P. Saxena copy or a second primary Rashmi witness.
6. Locate an independent primary Badarayana witness.
7. Continue Chapter 70.37–42 input-layer, *guru-sthana* and inherited-remainder questions; complete Jaimini dual-lord/direction rules and remaining Zi Wei annual/childhood limits.

## Remaining

The source-specific blockers above remain open. Continue primary-witness collation and synthetic implementation checks; do not substitute private event scoring for unresolved source work.

## Evidence / artifacts

- [Source-method coverage matrix](../docs/timing-tests/source-method-coverage-20261206.md)
- [BPHS Kalachakra source map](../docs/timing-tests/bphs-kalachakra-source-map-20261207.md)
- [BPHS Chapter 64 Antardasha outcome map](../docs/timing-tests/bphs-ch64-antardasha-outcome-map-20261208.md)
- [Goud BPHS Chapter 65 Rasi-Dasha outcome comparison](../docs/timing-tests/bphs-ch65-rasi-dasha-outcomes-source-map-20261208.md)
- [Machine-readable Kalachakra outcome registry](../tools/timing_tests/bphs_kalachakra_outcomes.json)
- [BPHS Chapter 61 Ayurdaya taxonomy](../docs/timing-tests/bphs-ch61-ayurdaya-taxonomy-source-map-20261207.md)
- [BPHS Chapter 61 Ashtakavarga source map](../docs/timing-tests/bphs-ch61-ashtakavarga-source-map-20261207.md)
- [Generic interval-aware controls](../docs/timing-tests/range-controls.md)
- [Completion-claim scope audit](COMPLETION-CLAIM-AUDIT-20261122.md)

## Next safe action

Freeze the private scoring protocol before any event-period scoring. Separate timing-only coverage from strict and broad domain-specific endpoints; timing-only coverage is expected to be structurally uninformative where every date belongs to a period with an outcome clause. Preserve the core event windows, exact-day sensitivity and supplementary sensitivity. Score the 58 Chapter 64 Antardasha clauses and the two distinct 108-slot Chapter 65 outcome witnesses separately. Retain every declared birth-balance, ayanamsa, software-profile, projection-clock and source-interpretation variant; do not select by event fit. Apply the same resampling transformation to every variant in each joint maximum-statistic row. Common circular shifts remain sensitivity diagnostics, not calibrated p-values, unless stationarity/shift-invariance is independently justified. A single-step maximum statistic under a valid joint null addresses the complete/global no-signal null only; strong family-wise control needs subset pivotality or valid stepdown/intersection tests. Use direct interval exposure and quiet-period episode counts for binary Dasha periods, not percentile thresholds. Then run exploratory scoring only in the authorized private evidence store; independent validation on new people or genuinely unused outcomes remains a separate stage. Do not publish personal event evidence.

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
- Public research commit a8b6a0d (a8b6a0dd9cae12ed64c8609fc630d35247f9caa8) was pushed to research/timing-method-coverage-20261206; GitHub remote head was verified to match. PR #54 remains OPEN and DRAFT. GitHub reports mergeable=CONFLICTING with main and no new hosted checks on this head; the earlier hosted run is from an older commit and does not validate this head. No merge was performed.
