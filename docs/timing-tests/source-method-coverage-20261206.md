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
| BPHS Ch.46/64 Kalachakra Dasha | 16 source rows, three birth-balance rules, Deha/Jeeva, Gati, proportional Antardashas and outcome testimony mapped across separate Chapter 64 witnesses; Volume II translator provenance corrected | Exact-ratio source calculator and synthetic tests; no personal scoring | Complete 12-Amsa/16-row crosswalk and establish GK-V2 table / GS-V2 outcome recension concordance; finish all 54 outcome-to-AD-occurrence mappings; keep three birth-balance arms separate |
| BPHS Ch.66 BAV construction | Parashara 337 and Varahamihira 337 tables separately transcribed from BPHS Ch.66 and Bṛhat Jātaka IX.1–8; Santhanam English Jupiter omission is only a 54-point diagnostic | Three explicit BAV tables with vector/total tests | Audit all remaining Parashara contributor rows against Sanskrit witnesses and verify edition/transcription differences |
| BPHS Ch.67–68 Shodhana | Parashara Ch.67/68 and Varahamihira Bṛhat Jātaka IX reduction rules are distinct, especially the two-zero Trikona and empty/empty Ekadhipatya cases | Synthetic Parashara, Varahamihira and software-comparator variants with edge-case tests | Verify remaining lineages and occupancy conventions (nodes/other points) |
| BPHS Ch.69 Pinda | Yoga Pinda and multiplier alternatives mapped | Synthetic Pinda functions | Freeze remaining source-specific multipliers and inputs |
| BPHS Ch.70 transit/results | Sanskrit and Santhanam arms separated for verses 5–44, including 27/12 remainders, trines, positive transit rules, Dasha gates and age-year rules | Source-bounded registry and synthetic tests; source planet, transit trigger and BAV input layers are explicit | Resolve guru-sthana; Mercury and Venus inherited arithmetic; BAV/sign-count semantics for 70.37–42 |
| BPHS Ch.71 lifespan | Seven-graha default; Lagna inclusion is a separate sensitivity; raw/reduced input remains open | Synthetic age-level estimator | Resolve raw versus reduced input and translation-specific day tables |
| BPHS Ch.61 Ayurdaya (separate chapter-numbering witness) | Seven families totaling 32: Pinda 12, Dhruva 4, Rashmi 4, Amsa 4, Ashtakavarga 4, Vishaya 2, Nakshatramsaka 2; v.15's 30 is local to Ashtakavarga Daya | Source taxonomy registry/tests; Ashtakavarga procedure/output modes, Karana mark and Iyer Gunakara tables separately registered; no lifespan calculation | Verify 30-output decomposition, v.12 half/double mapping, Pinda schools, Rashmi variant, Prakriyamala and Karana reduction order |
| BPHS Ch.61 broader Ayurdaya taxonomy | Verses 1–3 classify 32 lifespan types across Pinda, Dhruva/Rashmi, Amsa, Ashtakavarga, Vishaya, Nakshatra and Amsaka families | Partial taxonomy recorded; only fourfold Ashtakavarga branch currently has a registry | Complete passage-level enumeration of all 32 variants; do not infer missing categories from the stated total |
| Varahamihira Bṛhat Jātaka IX | Independent Sun/Moon remainder transits, Mars/Mercury zero-Rekha Saturn triggers, Venus maximum-Rekha transit, Saturn/Mars age-year sums and SAV rules; its notes transmit one of four Parashara-attributed Ashtakavargayurdaya variants | Source-bounded registry plus synthetic raw-BAV weighted-year and Saturn-quotient arithmetic; no ephemerides or personal scoring | Resolve age-year endpoint inclusivity, planetary reductions, smaller-unit conversion, final aggregation and Sanskrit witness |
| BPHS Ch.74 Sudarshana | Annual/monthly/2.5-day lower-period wording identified | No period-index module | Collate Sanskrit grammar and implement only after start/order rules are frozen |
| Jaimini | 1.1.28 exclusive/inclusive duration readings; 1.1.34 proportional Antardasha; 2.3.28 sequence variants; Navamsa, Sthira and Shoola families mapped | Source map only | Complete dual-lord hierarchy, direction rules and remaining named Dasha systems |
| Zi Wei Dou Shu | Decade/minor-limit cycles; annual Tai Sui, four flying stars and current-year-stem Lu/Yang/Tuo | Synthetic cycle and annual-star module | Complete remaining annual-star families and civil-date-to-virtual-age year boundary |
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
- Resolve Ch.74 Sudarshana lower-period arithmetic.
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


## 7 December 2026 — Kalachakra source admission

- Added BPHS Chapter 46/64 Kalachakra as a source-defined candidate, separate from the already implemented Ashtottari/other conditional Dasha families.
- Encoded 16 group/pada rows, 27 Nakshatra memberships, sign-year weights, longitude balance, fixed-15 and actual-quarter balance formulae, Deha/Jeeva, nine-MD occurrence identity and proportional Antardasha partitions.
- Verified the published Krittika-3 34°50′ example (90 kalas into the pada; 83-year row; 37.35 years elapsed; Capricorn balance 3.65 years) and Chapter 64 Aries/Taurus Amsa Antardasha arithmetic with synthetic tests.
- Corrected the Volume II translator attribution: the inspected scan labelled “Santhanam Vol. 2” identifies Gouri Shankar Kapoor as Volume II translator; a separate scan identifies Goud Subhakrishna. Do not attribute either to Santhanam without checking the exact source file's preface.
- Chapter 64's Sanskrit/translation outcome testimony is kept separate from its period arithmetic. Fear of parental death (v.7) is not coded as actual parental death; the two Capricorn/Saturn verses (41 and 44) remain distinct; friendship/enmity (v.58) is not collapsed into the Apsavya reversal rule (v.56).
- The full 12 Amsa-table to 16 row crosswalk and complete outcome-to-AD-occurrence mapping remain open. No participant data or event scores were added.
