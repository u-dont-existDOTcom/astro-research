# Timing-method source coverage — 6–7 December 2026

**Status:** INCOMPLETE

**Working branch:** `research/timing-method-coverage-20261206`

**Draft PR:** [#54 — Source-audit timing methods and correct BPHS eligibility rules](https://github.com/u-dont-existDOTcom/astro-research/pull/54)

**Validation:** the pre-rewrite branch head `bb2c04c` passed the hosted `Universal repository compliance` workflow (run 237). The rewritten head must receive a fresh hosted run before merge readiness. Tests use invented inputs only; no personal data or forecast outputs are sent to CI.

## Research rules

- Discover broadly. A large method library is not disqualified merely because it contains many candidates.
- Keep method discovery separate from validation. Selection-adjusted tests quantify the full search null; they do not establish that a discovered method is false.
- Freeze each source-defined rule and its alternatives before any separate validation.
- Do not use personal event outcomes to resolve textual ambiguity.
- This public repository contains source descriptions, generic code and invented-data tests only. Personal birth records, event dates/ranges, narratives, theme mappings, per-person scores and private forecast outputs remain in the private `astro-private` repository.

## Coverage matrix

| Family | Current source coverage | Implementation status | Remaining work |
|---|---|---|---|
| BPHS Ch.46 alternative Dashas | Eligibility clauses re-audited; v.17 and v.23 are Ashtottari, v.24 is Shodshottari | Eligibility screener and synthetic tests | Freeze complete period sequences, start rules and remaining eligibility clauses |
| BPHS Ch.47 Drekkana | Source family identified | Not implemented | Collate exact sign/planet rules and competing translations |
| BPHS Ch.46/64 Kalachakra Dasha | 16 source rows, three separate balance methods, Deha/Jeeva, Gati, proportional Antardashas; 58 individual outcome clauses across 54 numbered verses; 108 Goud + 108 VedicPupil Chapter 65 sign clauses cross-linked with verse/clause coordinates and all 12 Amsa boundaries; Moira 7.0.0 external comparator with 17 named ayanamsa options | Synthetic arithmetic and outcome-registry integrity tests; Moira source/API contract inspected; no personal scoring | Freeze a private scoring protocol with separate timing-only and domain-specific endpoints; preserve all balance, ayanamsa, profile, clock and source-witness variants; apply full-search correction; keep all person-level work private |
| Phaladeepika 19.2–4, 21.1–2, 22.15–17 | Janma and three alternative shifted-star seeds, fixed-60/measured/angle/full-start balance arms; fixed natural periods and solar-year returns | Generic exact period tree, natural coincidence diagnostic and actual solar-return clock; synthetic and prior-engine parity tests | Selected major/subperiod clauses now bound in separate row below; preserve unresolved Lagna and strength-based alternatives |
| Phaladeepika 19.5–26, 20.22/29/30, 21.3–83 | Separate major lists; 81 ordered pairs; two 21.41 schools; spot witness and conditional branches | Selective executable topic registry, exact interval binding and exposure bounds; independent placement diagnostics | House-lord/transit subset below; finish cross-chapter doctrine and deeper hierarchy |
| Phaladeepika 20.2–20, 23–29, 33–38, 41–44, 59–62 | 24 house-lord rows; conditional strength/dignity, relative/ordinal and transit gates; competing source/reference readings | Generic chart-fact bridge and explicit sampled intervals; selective topic binding, separate flags | Relations, dignity arcs and basic transit tables below; exact crossing/strength policies remain open; no personal scoring |
| Phaladeepika 4.9, 22–24; 15.30; 20.39, 45–54, 56–57; 26.2–25, 30–32, 42–44 | Five relation predicates, explicit strength witnesses, yoga/node variants, 36 Vedha mappings, 96 selective topic positions, sign thirds, Latta | Executable generic diagnostic layers; 180 invented daily Sripati bridge checks | Live Shadbala backend incompatible; incomplete body/star-grid methods, exact crossing, full outcome semantics and integrated validation remain open |
| Phaladeepika 23.3–20, 24.37, 26.26–28/35–41/48 | Three complete 337-point tables + hybrid printed spot arm; contributor-specific Kaksha; 14 paired star lines, five Anga partitions, 81-cell supplementary SBC geometry | Generic raw point/threshold, grid-coordinate and limited topic diagnostics; all 1,260 invented astronomical samples evaluated per table | Integrated bounded candidate; remaining SBC name/equivalence/corner doctrine, exact transit times, full strength and event semantics; no personal scoring |
| Phaladeepika integrated pilot | Bounded composition of previously source-indexed period, house, transit and raw-point layers | Frozen 582-arm grid, 8 invented chart/frame combinations; all 18,624 score records saved; 3/9 planted labels available and fully matched, higher z elsewhere | Independent real-event validation remains open; exact time/strength and other source families deferred |
| Goud BPHS Ch.65 Rasi-Dasha outcomes in Amsa | Twelve Amsa categories × nine ordered Rasi-Dasha outcome slots (108 total), aligned to Chapter 64 table templates; distinct from Antardasha outcomes | Goud source-located 108-slot registry; VedicPupil Ch.65 Kalachakra Navamsha Dasha has 108 clauses in 12 groups aligned to the same nine-sign sequences, but is a separate outcome witness rather than a separate period engine; five mid-verse marker boundaries mapped and tested | Preserve the 26 VedicPupil/Goud clause-level wording differences as correlated outcome-witness arms; keep the 58 Antardasha clause arms, v.6 Amsa alternative, Capricorn Sun omission, v.25/v.38 readings and repeated Saturn occurrences unresolved where source does not decide them |
| BPHS Ch.66 BAV construction | Parashara 337 and Varahamihira 337 tables separately transcribed from BPHS Ch.66 and Bṛhat Jātaka IX.1–8; Santhanam English Jupiter omission is only a 54-point diagnostic | Three explicit BAV tables with vector/total tests | Audit all remaining Parashara contributor rows against Sanskrit witnesses and verify edition/transcription differences |
| BPHS Ch.67–68 Shodhana | Parashara Ch.67/68 and Varahamihira Bṛhat Jātaka IX reduction rules are distinct, especially the two-zero Trikona and empty/empty Ekadhipatya cases | Synthetic Parashara, Varahamihira and software-comparator variants with edge-case tests | Verify remaining lineages and occupancy conventions (nodes/other points) |
| BPHS Ch.69 Pinda | Yoga Pinda and multiplier alternatives mapped | Synthetic Pinda functions | Freeze remaining source-specific multipliers and inputs |
| BPHS Ch.70 transit/results | Sanskrit and Santhanam arms separated for verses 5–44, including 27/12 remainders, trines, positive transit rules, Dasha gates and age-year rules | Source-bounded registry and synthetic tests; source planet, transit trigger and BAV input layers are explicit | Resolve guru-sthana; Mercury and Venus inherited arithmetic; BAV/sign-count semantics for 70.37–42 |
| BPHS Ch.71 lifespan | Seven-graha default; Lagna inclusion is a separate sensitivity; raw/reduced input remains open | Synthetic age-level estimator | Resolve raw versus reduced input and translation-specific day tables |
| BPHS Ch.61 Ayurdaya (separate chapter-numbering witness) | Seven families totaling 32: Pinda 12, Dhruva 4, Rashmi 4, Amsa 4, Ashtakavarga 4, Vishaya 2, Nakshatramsaka 2; v.15's 30 is local to Ashtakavarga Daya | Source taxonomy registry/tests; Ashtakavarga procedure/output modes, Karana mark and Iyer Gunakara tables separately registered; no lifespan calculation | Verify 30-output decomposition, v.12 half/double mapping, Pinda schools, Rashmi variant, Prakriyamala and Karana reduction order |
| BPHS Ch.61 broader Ayurdaya taxonomy | Verses 1–3 classify 32 lifespan types across Pinda, Dhruva/Rashmi, Amsa, Ashtakavarga, Vishaya, Nakshatra and Amsaka families | Partial taxonomy recorded; only fourfold Ashtakavarga branch currently has a registry | Complete passage-level enumeration of all 32 variants; do not infer missing categories from the stated total |
| Varahamihira Bṛhat Jātaka IX | Independent Sun/Moon remainder transits, Mars/Mercury zero-Rekha Saturn triggers, Venus maximum-Rekha transit, Saturn/Mars age-year sums and SAV rules; its notes transmit one of four Parashara-attributed Ashtakavargayurdaya variants | Source-bounded registry plus synthetic raw-BAV weighted-year and Saturn-quotient arithmetic; no ephemerides or personal scoring | Resolve age-year endpoint inclusivity, planetary reductions, smaller-unit conversion, final aggregation and Sanskrit witness |
| BPHS Ch.74 Sudarshana | Four period durations and three start policies kept separate; entry-chart placement readings differ | Synthetic four-level period index and separate placement flags | Bind entry astronomy and source-based event semantics; solar-return clock and Ashtakavarga combination pending |
| Jaimini / related sign Dashas | 1.1.28 count/dual ownership/dignity variants; 1.1.34 equal/proportional partition alternatives; 2.3.28 directions; BPHS 46/51 and Rao Narayana | Bounded Chara and Narayana, supplied-seed Sthira/Yogardha/Trikona; 576 invented schedules, 13,824 child partitions | Complete strength/seed selection and additional families; no real-event scoring |
| Jaimini 2.3.1–2 / BPHS 46.175–190 | Navamsa Abhimukha and nine-year length; Kendradi angular groups/strength ties; Drig source direction, repeated signs and later repair; Lagnadi measured/angle seed | Bounded exact sequence/period implementations, 168 invented schedules and 288 nine-part partitions | Complete Navamsa direction, strength/AK selection, Lagnadi year weights, Mandooka/Karaka/Graha and independent outcomes |
| BPHS 50 / Jaimini 2.4 outcome binding | Selected natal-position, Paka/Bhoga, Dvara/Bahya, phase and child-sign clauses; local translation/coordinate variants | Bounded thematic flags with exact union exposure, 384 major and 18,432 child configurations on invented data | Natal/transit composition, full strength/Argala/enemy-sign doctrine and independent event validation |
| Zi Wei Dou Shu | Decade/minor-limit cycles; annual Tai Sui, four flying stars and current-year-stem Lu/Yang/Tuo; Quanshu, Jielan and 1607 Xudaozang competing outcome systems | Synthetic cycle and annual-star module; source-bound Quanshu/Jielan clauses; separate 18-Flying-Stars Xudaozang registry with 36 birth-hour slots and 37 source occurrences | [Annual families and civil-date bridge implemented](ziwei-annual-families-calendar-20261210.md); [dual-witness civil birth conversion and exact decade/annual/month/day/hour interval binding](ziwei-civil-calendar-intervals-20261210.md); [Quanshu natal-star binding](ziwei-quanshu-miao-and-group-binding-20261212.md); [Jielan competing annual method](ziwei-jielan-competing-method-20261212.md); [1607 Xudaozang 18-Flying-Stars method](ziwei-xudaozang-18-flying-stars-20261212.md); remaining historical clock coverage and glyph-level Xudaozang collation; no personal outcome scoring |
| MastroExpert forecast curves | 2018–19 paper and v7.8 manual collated; paper/manual chance arithmetic differs; 7.8.5 UI observations kept separate | Public method note; no personal output | Obtain exact 7.8.5 settings and freeze rank/tie/plateau and event-theme mapping rules |
| Abu Ma'shar, Persian Nativities IV | Candidate source identified | Not implemented | Obtain authorized text and complete passage-level source audit |

## Corrections and additions in this pass

1. **BPHS 46.17:** corrected the Rahu condition to Kendra/Trikona from the Lagna lord, excluding Lagna. The previous opposite-polarity reading was wrong.
2. **BPHS 46.23–24:** verse 46.23 is an Ashtottari clause; verse 46.24 is Shodshottari. The relationship between Ashtottari clauses 46.17 and 46.23 is not explicit, so the screener reports them independently.
3. **BPHS 68:** the source-verse arm preserves unequal both-empty pairs; the common-software both-to-minimum convention is kept separate.
4. **BPHS 71:** the default sum uses seven grahas. Lagna inclusion is optional sensitivity, not the default source reading.
5. **BPHS Jupiter BAV:** Sanskrit 66.53 includes Jupiter in its own 1st/4th contributors; Santhanam's English rendering omits Jupiter, creating the 54-point diagnostic. This is no longer treated as an alternative source method. The Parashara and Varahamihira 337 tables are separately encoded and tested. Varahamihira's primary witness is Bṛhat Jātaka IX.1–8, not Chapter XIII.
6. **Varahamihira reductions:** added the distinct Bṛhat Jātaka IX Trikona and Ekadhipatya rules, including the two-zero trine case and both-empty unequal sign case.
7. **Varahamihira timing family:** added a separate registry for Bṛhat Jātaka IX Sun/Moon Nakshatra remainders, month-of-death calculations, Mars/Mercury zero-Rekha transits, Venus maximum-Rekha transit, Saturn/Mars age-year sums, SAV thresholds and year sums, and two lifespan formulas within one of four Parashara-attributed Ashtakavargayurdaya variants transmitted in the text.
6. **Jaimini:** recorded the commentator's preferred exclusive count and the preserved inclusive alternative, plus the 1949 translation's proportional Antardasha rule.
7. **Zi Wei:** added source-attested annual flying-star and annual Lu/Yang/Tuo placements; the age-one virtual-age rule is primary, with zero-index retained only as a diagnostic.
8. **Mastro:** recorded the published 5×7≈10% versus 4×7≈8% arithmetic discrepancy while preserving the common top-five rule. Ranked rows versus distinct peaks remain separate operational variants.
10. **BPHS Chapter 70:** added separate Sanskrit and Santhanam translation arms for the 27-Nakshatra and 12-Rashi procedures, trines, positive transit clauses and Dasha gates. Sanskrit v.70.13 describes Saturn's natal placement in *guru-sthana* and does not itself state a transit trigger; Santhanam's composite 70.12–14 reading adds a Saturn transit and interprets the place as the 9th from Lagna/Moon. The BAV source for 70.37–40 and exact Pinda identity for 70.41–42 remain unresolved.
10. **Public/private boundary:** public timing materials contain source definitions, generic code, synthetic fixtures and no participant-level outcomes. Personal event data, private theme mappings and private forecast outputs remain in the private research environment.

## Next steps

- Continue Varahamihira IX source collation for age-year endpoint rules and Ashtakavargayurdaya reductions/calendar conversion; complete the remaining BPHS contributor-row audit and resolve Chapter 70.37–42 input layers, guru-sthana and the Venus inherited-remainder question.
- Freeze BPHS alternative-Dasha sequences and Ch.47 Drekkana rules.
- Bind Ch.74 Sudarshana entry astronomy and event semantics; preserve source-start and solar-return alternatives.
- Complete Jaimini dual-lord, direction and other sign-Dasha variants.
- Finish Zi Wei's remaining annual families and the civil-date-to-virtual-age year boundary.
- Obtain authorized Abu Ma'shar PN4 text.
- Freeze the candidate library, then create a separate private validation task. No personal event scoring belongs in this source-review task.


## 7 December 2026 — additional source families and implementations

- **BPHS Chapter 61:** seven-family 32-method Ayurdaya taxonomy registered (Pinda 12, Dhruva 4, Rashmi 4, Amsa 4, Ashtakavarga 4, Vishaya 2, Nakshatramsaka 2). Verse 15's 30 is a local Ashtakavarga count, but its enumeration is unresolved: the 7×4+2 candidate does not account for the Karana repeat, and per-table versus combined counting remains open. Karana is sourced as Bindu/dot from Ch.66 v.69; Iyer 1885 supplies Gunakara factors. Rashmi sequence disagreement is preserved.
- **BPHS Chapter 46:** eligibility and sequence engines added for Ashtottari, Shodashottari, Dwadashottari, Panchottari, Chaturashiti, Dwisaptati, Shatabdika and Shattrimshat, plus separate Shasthihayani, Kaala, Chakra and Yogini engines. Sanskrit/translation variants remain distinct; Shatabdika is 100 years per the two checked witnesses.
- **Zi Wei:** core cycle engine separates branch and natal-palace coordinates, takes nominal age explicitly, and maps Tai Sui/minor limits through a branch-to-palace permutation. A separate annual-star module maps Tian De, Yue De, Jie Shen, Tai Sui-related stars, Flying Three Killers, Dou Jun and a provisional stem-keyed Liu Lu/Yang/Tuo table. Childhood limit is identified but ages 7–14 are not yet operationalized.
- All new computations are tested with synthetic inputs only; no personal chart, birth record, or event score is published.


**Validation:** workflow run [47866021559](https://github.com/u-dont-existDOTcom/astro-research/actions/runs/47866021559) passed on an earlier head before the Chapter 46 Dasha and Zi Wei refactors. The new Dasha/Zi Wei modules and tests passed in the source worktree before publication. Final combined GitHub Actions status for the latest remote head remains to be verified before PR #54 is merge-ready.


## 2026-12-07 source-collation update

- **Pinda school correction:** Iyer's Chapter IX references to Chapter VII are to *Bṛhat Jātaka* Chapter VII, not BPHS Chapter 7. Bṛhat Jātaka VII.1's seven planetary values exactly match BPHS Chapter 61 vv.3–4, strongly mapping that schedule to Iyer's Yavanacharya school. Jeevasarma is cross-referenced to Bṛhat Jātaka VII.9; Badarayana remains commentarial-only pending a primary witness.
- **Karana sequence:** BPHS Chapter 66 v.69 defines Karana/Bindu and Sthana/Rekha; vv.70–72 describe grid construction and mark placement. Chapter 61 vv.13–15 supports applying the same Trikona purification, Gunakara multiplication and Daya divisors to the Karana table. The `8 - rekha_count` complement is a raw-mark construction rule only.
- **Still unresolved:** the v.15 thirty-kind enumeration (the 7×4+2 candidate fails to account for the Karana repeat; per-table versus combined counting is unknown); v.12's half/double/add/subtract mapping; the v.5 100/120-year scale; a matching Jyotisha *Prakriyamala* witness; an independent Badarayana witness; and the Rashmi discrepancy at primary-source level.


## 8 December 2026 — Moira 7.0.0 external baseline and ayanamsa grid

- Verified moira-astro 7.0.0 against the current TheDaniel166/moira main head 57cc7e50602d109314f30d52abbfabef8d0c996e and its pyproject.toml.
- Its Kalachakra contract admits 17 named ayanamsa values: 12 base systems plus five apparent star-anchor variants. The catalogue, discovery response and OpenAPI enum use the same ordered list; all 17 remain parameter arms, with no outcome-based default.
- The date-derived Kalachakra path fixes true mode; base star anchors use astrometric positions and the five apparent variants use apparent positions. Custom offsets and user-defined/doctrinal ayanamsa objects are not admitted by the Kalachakra named-option contract.
- Moira exposes two executable profiles (Santhanam/BPHS longitude-row cycle and Rao 2000 continuous-row cycle). Its Santhanam profile implements BPHS 46.93 longitude balance only; it does not expose 46.90–91 fixed-15 or 46.92 actual-quarter balance variants. The two explicit projection clocks are savana_360 and julian_365.25, with no default.
- Disposition: use Moira 7.0.0 as an astronomical input provider and an external comparator for the 46.93/Santhanam arm, not as a complete replacement for this source candidate or its separate outcome families.

## 7–8 December 2026 — Kalachakra source admission and crosswalk

- Added BPHS Chapter 46/64 Kalachakra as a separate source-defined candidate, not conflated with the conditional Nakshatra Dasha systems.
- Encoded 16 group/pada rows, 27 Nakshatra memberships, sign-year weights, longitude balance, fixed-15 and actual-quarter balance formulae, Deha/Jeeva, named Gati transitions and proportional Antardasha partitions.
- Inspected the Goud Subhakrishna Volume II scan (552 PDF pages; SHA-256 recorded in the Kalachakra source map). Its own preface identifies Goud Subhakrishna as Volume II translator; the catalogue title's Santhanam attribution is misleading. This same volume contains both Chapter 64 tables and the 58 outcome verses.
- Completed the 12 Chapter 64 Savya Amsa-table to eight-template crosswalk (four repeated templates), and linked all eight Chapter 46 Apsavya rows as exact reversals. Chapter 64 vv.56–58 keeps Apsavya interpretation distinct through sign-lord benefic/malefic nature.
- Separated 46.89 Navamsa-based Purna Ayu from the nine-sign Dasha-row total used by 46.90–93. Mrigashira-4 has Scorpio Purna Ayu 86 but Apsavya row A2/4 Dasha total100; this is not a contradiction.
- The Aries Amsa summary at printed p.799 misprints Scorpio as 17; Chapter 46's sign-year rule and the stated total100 support Scorpio7.
- The focused suite checks all 144 parent-MD/AD rotations with invented data. Chapter 64 outcome clauses remain separate from period arithmetic: fear of parental death (v.7) is not actual death; Capricorn/Saturn vv.41 and 44 remain distinct; v.56 applies the same result framework to Apsavya signs, v.57 is explanatory, and v.58 supplies two friendship/nature overrides.
- The 58-clause outcome-to-AD-occurrence mapping is now recorded. Remaining source ambiguities include the v.6 Sun Amsa assignment, Capricorn-Amsa Sun outcome not stated, repeated Capricorn/Aquarius Saturn occurrences, v.25/v.38 textual variants, and the 26 VedicPupil/Goud Chapter 65 clause-level wording differences. No participant data or event scores were added.

## Zi Wei outcome rules (2026-12-12)

Source-backed Vol. II/III outcome clauses and their timing scopes are now indexed in [ziwei-classical-outcome-rules-20261212.md](ziwei-classical-outcome-rules-20261212.md). Coverage includes major/minor limits, annual Tai Sui, recurrence rules, branch-conditioned taboos, the twelve-branch annual table, age-conditioned Red Luan/Tian Xi, Dou Jun, and day/hour coordinates. The twelve-branch table has clause-level source records and coordinate bindings but is not outcome-evaluable; no new Zi Wei candidate has been scored.

### Zi Wei annual outcome clause update (2026-12-12)

The Vol. III twelve-branch annual table has 36 source-located clause records and chart-variable binding contracts. Wikisource, Nanyang Hall and Shidian Guji digital transcriptions were compared; the latter two appear aligned, but their edition independence is unknown. Eighteen material/moderate or low-confidence variants and six transcription anomalies are preserved, including the 巳 破財/發財 reversal. The binding adapter reports coordinate matches only; star-layer, per-star Miao/Xian and birth-year group association remain unresolved. No candidate is scored. See [Zi Wei classical event-outcome rules](ziwei-classical-outcome-rules-20261212.md).

### Modern Zi Wei outcome/timing family (2026-12-12)

Identified a bibliographic lead for Zhou Deyuan's modern manual, but its surfaced full-text scan has unverified authorization. No method details or rules are admitted until an authorized copy or legitimate preview is obtained. See [Zi Wei source registry](ziwei-classical-outcome-rules-20261212.md).

### Jielan competing Zi Wei annual method (2026-12-12)

Added 《紫微斗数捷览》 Vol. II as a separate source family. Its annual branch rules explicitly require Tai Sui and minor limit to coincide at the target branch while the natal Life palace is also at that branch. The same source provides two Miao/Xian lookup witnesses, a Four Transformations palace-strength table, Five-Element moderation examples, and separate annual travel/Yang-Tuo/Qi-Sha/Three-Killers rules. Its editorial provenance is caveated; no rule is scored or used to overwrite Quanshu variants. See [Jielan competing method](ziwei-jielan-competing-method-20261212.md).

### 1607 Xudaozang 18-Flying-Stars method (2026-12-12)

Located all three National Library of China scans of the Ming Wanli 35 (1607) 《续道藏》 text 《紫微斗数》. Added a separate source registry and coordinate-only helper. Its birth-year-branch star sequence, month stars, Tian Zhang Body-palace rule, fixed-申 reverse major-limit arm, separate 小运, annual star list, and 36 four-ke birth-hour outcome clauses are distinct from the modern 14-major-star engine. The source's year-stem polarity, star taxonomies and annual anchor remain unresolved. The Life-palace coordinate is now executable from the scan-confirmed forward count; 18 annual/limit sections are located and source-mapped without scoring; [93 selected provisional clauses and two coordinate predicates](ziwei-xudaozang-limit-clause-bindings-20261215.md) now distinguish candidate conjunctions, missing evidence and independent timing layers. [Further timing geometry and historical comparator anchors](ziwei-xudaozang-timing-geometry-20261215.md) supply explicit-anchor annual positions, four alternate small-fortune paths, a distinct opposed minor-limit layout, and named external trine candidate; source implicit anchor and general lexical equivalence remain unresolved. See [1607 Xudaozang 18-Flying-Stars method](ziwei-xudaozang-18-flying-stars-20261212.md).

### China regional civil-time research — Harbin (2026-12-12)

Recovered a source-separated Harbin/CER chronology. JACAR B12081037400 and B12081039400 establish a one-hour relative advance from 1917-07-16 and restoration from 1918-01-11, not an absolute +08:23 offset in the earlier reading (superseded by the 18 December reinspection below). JACAR B12081048900 places Harbin 90 minutes ahead of Irkutsk in August 1919; this is not evidence of DST. The 1924 guide and 1925 timetable support +08:26 for those editions only. Bradshaw 1926 directly prints a +1h23 CER/SMR relation; +09:23 is conditional on an unproven equivalence of clock labels. The legacy +08:30 value for 1928–1932 remains low confidence. JACAR confirms the 1932 government/Harbin-area/CER transition sequence; the 1937 almanac's 135°E meridian is confirmed by the 2019 study. No universal Harbin offset is selected. See [Harbin / Chinese Eastern Railway historical clock timeline](china-harbin-time-timeline-20261212.md).


### China regional civil-time research — Guangxi, Macau and early PRC local adoption (2026-12-13)

- Guangxi: the 1933 NLC report is now directly inspected. It contains provincial approval instruction 秘字第五七八四號 dated 1933-09-01 and selects 110°E / UTC+07:20; the report does not state a separate first-use day. The May 1938 monograph still prints 110°E. Feng Lei 2020 reports a later 1938 switch to Zhongyuan (+08:00) and a 1939 switch to Longshu (+07:00), but the specific local transition orders/days remain unlocated. An undated, unsigned handwritten annotation on PDF p.3 of the 1938 monograph reports a new 120°E standard from 1942-11-01; it is not the original 1942 order. The registry preserves the 1938/1939 variants as year-level, non-default candidates.
- Macau: the original DIL 764 scan confirms a one-hour advance at 23:00 on 1942-04-30. The original DIL 781 scan (1942-10-10) revokes DIL 764 and says clocks are to be set back on “o próximo dia 17”, but omits the month. Project Armillary reads 17 October; the 2018 IANA chronology reads 17 November. Both candidate dates are preserved; the 1942 overlay has no automatically selected end date.
- The exact-date lookup now marks year-only transition boundaries and enforces source-supported lower bounds such as “latter half of 1960”; it does not treat the lower-bound day as an exact transition.
- Xi'an: Xinhua 2015 reproduces the municipal notice dated 1949-11-02, effective 1949-11-03. The original signed notice has not been retrieved.
- Chengdu: the 2010 IANA discussion reproducing Hassid’s translation of Guo 2003 reports a 1949-12-27 announcement but also identifies that date as liberation and says the change was announced about ten days later. The 2014 correspondence quotes the more specific Garrison Command instruction dated 1950-01-06 and daily-noon-siren synchronization. The original notices remain missing.
- Tibet: the 1954 almanac is reported to exempt Tibet from the 120°E national standard. IANA's tzdb note cites the translator's introduction to Tubten Khétsun's 2008 memoir for a 1959 withdrawal of UTC+06. A 2010 IANA discussion quoting Guo 2003 reports a 1960 transition; the 2014 correspondent's second-half-1959 date is explicitly conjectural. Preserve 1959 and 1960 as competing transition-year candidates; no exact day or primary Tibetan/PRC directive is located.

### Distinct Lilly annual method and independent Zi Wei adjudication (2026-12-18)

[Lilly 1647](lilly-profections-1647-20261218.md) directly specifies degree-retaining annual signs, two lord periods if crossing a sign boundary, and thirteen equal monthly parts. The printed example and selected conversion cells are separated from normalized reconstruction and exact-return interpolation. Existing single annual lord benchmark is unchanged; no completed source judge or predictive score.

[Quanshu/Jielan period adjudication](ziwei-period-adjudication-20261218.md) separates three individual from three paired judgments, literal witness axes, five exact annual oppositions and context-specific Jielan priority claims. Broad pair contact is non-transitive; no unique combining rule or event score selected.

### Further Lilly and competing Zi Wei source coordinates (2026-12-18)

[Lilly printed calendar/revolution](lilly-printed-calendar-revolution-20261218.md) expands literal numeric cells but keeps remaining two uncertain, reconstructs one-based selected calendar separately, shows non-monotone printed contact-date rounding, and implements distinct return interpolation/fortune and source-specific condition atoms. [Quanshu/Jielan trajectories and half witnesses](ziwei-trajectory-half-witnesses-20261218.md) distinguish natal/period scenario conditions and a provenance-qualified supplement abundance split, not original Jielan. [Xudaozang historical hour-order diagrams](ziwei-xudaozang-hour-order-diagrams-20261218.md) compare separate rotation candidates to 24 source rows retaining deviations and no selected physical geometry. No empirical outcome model or score admitted.

### Lilly directional return contacts, competing Zi Wei rosters and period gates (2026-12-18)

[Lilly annual planet contacts and transits](lilly-return-transit-contacts-20261218.md) recovers all 42 directional clauses from directly inspected pp738–741 (six returning actors, seven natal targets, no Sun-return actor), separates sign and exact place, eight conditional pairs, named house and same-actor trigger bindings and chapter 174 daily body/aspect diagnostics. A signed half-open monotonic linear bracket candidate preserves retrograde events; no default orb, exact ephemeris root method or outcome score.

[Quanshu/Jielan bamboo-limit rosters](ziwei-bamboo-limit-rosters-20261218.md) contrasts two versus three named principal actors under explicit contact and limit scopes. Twelve deduplicated natal layouts × 144 limit pairs show equal single-anchor counts for same/trine and broader geometry but 24 additional pairs in the two-actor broader union; the expanded Ju Men candidate requires multiple anchors under these layouts. The reverse-placement rule remains unresolved. [Xudaozang three-configuration conditions](ziwei-xudaozang-three-ju-conditions-20261218.md) directly checks additional source pages and separates same/independent actor bindings, completeness versus disruption, polarity and Tian Yin period-strength conjunction, explicitly no universal natal-configuration veto. No empirical predictive claim.

[Regional clocks](china-historical-civil-time-standards-20261212.md): visually checked 1962 Xinhua newspaper reprint still explicitly excepts Xinjiang/Tibet from general use of 120°E Beijing Time; independent 1957 explanatory text is transcription-only. Later contemporary evidence complicates 1959/1960 retrospective switch claims without a new local numeric offset, public clock rule or transition date.


### Direction concurrence and new historical placement / clock witnesses (2026-12-18)

[Lilly direction concurrence](lilly-direction-concurrence-20261218.md) retains actor-specific condition, contradiction alternatives, weaker/obscure/deferred disjunction, same-significator direction duration candidate, and a distinct weak-direction/no-return-confirmation arm. Three printed dates fit annual windows under a March 25 year label alternative; not a calendar conversion. [Xudaozang period neighbors](ziwei-xudaozang-period-neighbors-20261218.md) isolates both front/back directions and a non-permutation monthly sequence; star–palace agreement is not birth-hour–palace mismatch. [Regional time standards](china-historical-civil-time-standards-20261212.md) compares an original April 1962 British chart with the domestic August report, leaving local offsets unselected.

[Seven-planet Bamboo method](xingxue-bamboo-reverse-periods-20261218.md) direct folios 45a–46a and earlier pp50–55 recover seven numerical actor lengths, reverse decade anchors, forward remainder and named pauses, with competing day/night roster and Saturn reverse-step witnesses. Same term does not establish equivalence with Quanshu's unresolved Emperor reference. No selected age/calendar conversion or outcomes.

### Original direction keys, separate Zi Wei contexts and corrected Harbin evidence (2026-12-18)

- [Lilly primary-direction keys](lilly-primary-direction-keys-20261218.md) — Ptolemy, Maginus and Naibod separated; literal arithmetic, bounded table cells and printed direction-age discrepancies; no direction solver or score.
- [Quanshu Emperor antecedent context](ziwei-quanshu-emperor-context-20261218.md) — Distinct named ruler actors, functional strengths and four-stage Gold Lock coordinate; Emperor reverse numbers still unresolved.
- [Xudaozang period actor bindings](ziwei-xudaozang-period-actor-bindings-20261218.md) — Opposed conditional actors incompatible with natal quartet rotations; reverse anchors, small cry and three-day locus remain distinct unselected readings.
- [Harbin timeline](china-harbin-time-timeline-20261212.md): frame 0328 explicitly compares Harbin 11:23 to Japanese noon; using the Japanese standard gives restored +08:23 and conditional previous +09:23. Independent March 1922 print supports +08:23; two further 1922/1927 prints corroborate the 23-minute CER/SMR difference. Nondefault lookup windows, no continuous offset or individual birth-record basis selected. Later +08:26 editions remain separate.

### Expanded literal calculations and historical lunar/clock comparators (2026-12-18)

- [Lilly direction keys](lilly-primary-direction-keys-20261218.md): now 361/372 literal Maginus cells, eleven uncertain and visible nonsmooth entries; exact invented 30° arc comparison spans 26.91–33.58 nominal years across readable key extrema, not a personal forecast.
- [Lilly printed calendar](lilly-printed-calendar-revolution-20261218.md): 355/366 numeric cells read; 353 agree with common-year reconstruction, extra February 29 and +200 May 20; 191 are one below leap reconstruction. Eleven incomplete glyphs remain unknown.
- [Independent Three-Day Palace lunar comparators](xingxue-three-day-lunar-comparators-20261218.md): direct Qing Yuheng witness and Xingxue juan 6 verse/prose, inclusive ±2 lodge-index comparator matches printed Tail example, physical three-day astronomical motion and symbolic Xudaozang Body-backed locus distinct.
- [Harbin timeline](china-harbin-time-timeline-20261212.md): 1919 relative +20m; 1928–1932 JTB publications support +08:26 railway candidates and two SMR guides corroborate +26-minute difference. Publication-date windows only; still no universal offset or body of independent annual observations.

### Bounded comparison adapters and source geometry (2026-12-18)

- [Lilly six-key pilot](lilly-key-comparison-20261218.md) — same 40 modern angular arcs with six distinct keys; exact numerical baseline parity, unrankable constant exposure and separately defined raw-excess comparison; 17 invented fixture/decoy charts. This is outside the original 90-column registry and not a full-search validation.
- [Lilly position circle](lilly-position-circle-20261218.md) — 44 literal term-boundary OD coordinates, 42 within five arcminutes under an explicit assumed obliquity; no exact Argolus reconstruction.
- [Quanshu annual financial arm](ziwei-quanshu-annual-financial-candidate-20261218.md) — 12 branch rows, 23 explicit financial arms with individual principal-star same-palace encounter as named hypothesis and exact annual interval binding. Contradictory directions coexist, unsupported clauses abstain, no combined judgment or scoring.

### Crossed geometry and endpoint exposure (2026-12-18)

- [Lilly-inspired geometry by key](lilly-geometry-key-experiment-20261218.md) crosses legacy angular, strict classical angular, and eight same-roster equatorial/Regiomontanus × latitude × direction variants with six keys (60 arms); fixed denominators, exact legacy parity, source and geometry abstention. No claim of recovering the full historical procedure or calibrated inference.
- [Quanshu annual financial exposure](ziwei-quanshu-financial-exposure-20261218.md) binds separate favor/adversity to event windows and quiet duration with unknown coverage bounds and common shifts on complete support. Synthetic arithmetic and real-calendar invented fixture only; independent endpoint classification and comparable support still needed.

- [Literal direction age realization](lilly-nominal-date-realization-20261218.md): seven exact day-offset alternatives, 5,369 supported arcminute combinations and 91 unknowns, nondecreasing source sequence confirmed (strict on known rows). Calendar reconstruction not implied. No empirical scoring.

### Partial source coverage and confirmed quiet sensitivity (2026-12-18)

- [Printed age support](lilly-printed-age-support-20261218.md): seven realizations × two rounding arms; strict seven-planet angular roster, intersection of readable contact identities, fixed denominator and partial identification of unknown full-roster contribution. Analytic full-roster maximum and unquantized Ptolemy comparator separate.
- [Quiet curve exposure](lilly-curve-quiet-exposure-20261218.md): preserve the 60 geometry/key roster for equal-event activation minus duration-weighted explicitly confirmed quiet activation; additional exposure/quantile burden without unrecorded-day negatives. Invented fixture correctly abstains absent quiet confirmation.

- [Common-shift cross-family ranks](cross-family-shift-rank-20261218.md): generic comparison layer covering both registries, with source completeness, strict empirical rank and shared shifted maxima; partial and domain-specific outcomes remain distinct.


### Valens planetary time-lord family (2026-12-19)

[Seven Valens clocks](valens-chronocrator-clocks-20261219.md): distinct 10-year-9-month, rotating/reset and proportional subdivisions, two independent global daily cycles, and literal/normalized quarter-cycle variants. Historical numerical worked examples reproduced; 49 printed cells retained with discrepancies. Unscored source-defined calculation coverage; no outcome adjudication.

[Critodemus and Seuthos/Hermes IV.26–29](valens-critodemus-seuthos-20261219.md): source-ordinal lunar degree ruler, rotating 28-year natal sequence, two date-clock realizations and six new runnable curves; separate conditional annual anchor, directed monthly distance, daily residual and hourly sign coordinates. Expanded 65-candidate comparison plus 11 controls, no source-dependent outcome verdict.

[Valens IV.17–18 ordered luminary outcomes](valens-luminary-transmission-outcomes-20261219.md): 14 ordered pairs, 70 selected nonmedical local clauses (28 conditional), 16 named external predicates preserving ambiguous source binding and opposing directions. No score or complete historical adjudication.

[Valens IV.20–24 ordered planetary outcomes](valens-planetary-transmission-outcomes-20261219.md): adds 35 source-located pairs to cover all 49 ordered classical-planet pairs, 229 selected local clauses total, 84 conditional and 39 external predicates. Ascendant/Lots and chart judgment remain separate gaps.

[Valens IV.19 and IV.25 Ascendant and Lots](valens-ascendant-lot-transmissions-20261219.md): 14 directed ASC rows, four role-specific Lot query families, 47 selected clauses and explicit condition logic. No invented ASC/Lot time-lord lengths.

[Seuthos IV.27–29 and IV.30 annual distribution](valens-seuthos-annual-grid-20261219.md): explicit chart geometry sensitivity, 318 sampled sign paths plus two lunar phase markers, 956 signals in separate executable rank runner; distinct IV.30 exact annual schedule, 18 curves tested. Unknown calendar/phase/hour/term conventions remain visible.

[Valens III.2 operative degree geometry and IV transmission context](valens-chart-context-20261219.md): two source sector readings, whole-sign testimony sensitivity, named pair/layer scopes; partial local context only.

[Persian Firdaria competing clocks](persian-firdaria-20261219.md): al-Biruni §§395,438–439 plus authorized handbook; node placement and numerical extraction uncertainty, 84 executable diagnostic curves. Legacy Firdaria untouched; full natal outcome rules and original Bonatti/Schoener text not yet recovered.

[Al-Biruni §522 revolution clocks](albiruni-revolution-clocks-20261219.md): independent sphere-year planet and annual sign, nested thirteen-part cycles, week/day counters, 42 daily sampled signals with exact return roots. Babylonian hour seed remains externally supplied and unscored; compound judgments unresolved.

[Al-Biruni birth-hour and actual solar returns](albiruni-hour-and-return-20261219.md): §§390–391 and 522, unequal day/night hours, explicit horizon choices and distinct whole-day comparator, twelve actual monthly roots, 36 sampled signals.

[Vedic period family comparison](vedic-period-common-shift-20261219.md): 316 existing source-based diagnostic curves bound to daily samples, explicit complete support and context gates. No new source doctrine or empirical public case output.

- [Zi Wei common-shift binding](ziwei-cycle-common-shift-20261219.md): 336 annual/minor/decade geometry arms; outcome-specific judgments remain separate.

- [HD overlay and Gene Keys Pulse binding](hd-gene-keys-transit-common-shift-20261219.md): 49 exploratory timing arms; exact life-cycle return chart method open.

- [BaZi Da Yun, Xiao Yun and Tai Sui](bazi-fortune-cycles-20261220.md) covers four opening clocks and two annual sequences.

- [Human Design life cycles](hd-life-cycles-20261220.md) covers two annual onsets, return overlays and exact Saturn, Uranus and Chiron passages.

- [Maya day-sign recurrences and modern numerology](calendar-cycles-20261220.md) covers 20 calendar signals and 51 personal cycle signals.

- [Al-Biruni civil-day exposure](albiruni-civil-exposure-20261220.md) integrates the 42 original noon coordinates over civil days.

- [Conditional dasha comparison](conditional-periods-20261220.md) binds seven sequences to nine separate eligibility tests and resolves the Dwisaptati time balance.

- [Kaala and Chakra birth phases from measured solar horizons](bphs-birth-phases-20261220.md)

- [Lunar mansion shares, time boundaries and Hora](bphs-mansion-balances-20261220.md)

- [Ptolemy IV.10 annual, monthly and daily rulers and ingresses](ptolemy-partial-clocks-20261220.md)

- [Travelling Horse, lunar gates and solar sphere exposure](short-transits-20261220.md)

- [Fixed-clock control across all four-sign sets](sign-specificity-20261220.md)

- [Chance comparisons for short reports and historical event windows](chronology-controls-20261220.md)

- [Valens V.7 daily count and the limits of topic predictions](valens-operative-day-20261220.md)

- [Valens V.7–8 lunar inclinations and daily sign comparisons](valens-lunar-inclination-20261220.md)
