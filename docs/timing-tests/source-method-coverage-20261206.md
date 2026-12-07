# Timing-method source coverage — 6–7 December 2026

**Status:** INCOMPLETE  
**Working branch:** `research/timing-method-coverage-20261206`  
**Draft PR:** [#54 — Source-audit timing methods and correct BPHS eligibility rules](https://github.com/u-dont-existDOTcom/astro-research/pull/54)  
**Validation:** [Workflow run 47733562579](https://github.com/u-dont-existDOTcom/astro-research/actions/runs/47733562579) passed all jobs on the preceding code-bearing head. Subsequent commits added this human-readable report and sexagenary stem/branch input validation; a fresh CI result for the latest head has not yet been verified.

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
| BPHS Ch.66 BAV construction | Contributor tables, 337-point and Santhanam variants; Moon BAV contributor list corrected against Ch.66 vv.46–48 | Synthetic BAV builder and table tests | Complete Jupiter 54/56 reconciliation and audit contributor identities across all rows |
| BPHS Ch.67–68 Shodhana | Trikona and Ekadhipatya rules; unequal both-empty case is explicitly unresolved in the source | Synthetic reductions with separate source/software variants | Finish edge-case collation and verify all lineages |
| BPHS Ch.69 Pinda | Yoga Pinda and multiplier alternatives mapped | Synthetic Pinda functions | Freeze remaining source-specific multipliers and inputs |
| BPHS Ch.70 transit/results | Planet-specific target houses, electional filters and age-year verses 37–40 mapped | Partial target derivation | Freeze domain-specific BAV inputs and Dasha-arishta gates |
| BPHS Ch.71 lifespan | Seven-graha default; Lagna inclusion is a separate sensitivity; raw/reduced input remains open | Synthetic age-level estimator | Resolve raw versus reduced input and translation-specific day tables |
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
5. **BPHS Moon BAV:** corrected the contributor identities for the 2nd, 9th and 12th houses against Santhanam Ch.66 vv.46–48; added an exact-set regression test.
6. **Jaimini:** recorded the commentator's preferred exclusive count and the preserved inclusive alternative, plus the 1949 translation's proportional Antardasha rule.
7. **Zi Wei:** added source-attested annual flying-star and annual Lu/Yang/Tuo placements; the age-one virtual-age rule is primary, with zero-index retained only as a diagnostic.
8. **Mastro:** recorded the published 5×7≈10% versus 4×7≈8% arithmetic discrepancy while preserving the common top-five rule. Ranked rows versus distinct peaks remain separate operational variants.
9. **Public/private boundary:** removed per-person event scores, a private theme hash and private forecast outputs from the current public timing documents. Existing Git history was not rewritten.

## Next steps

- Complete BPHS BAV/Jupiter source collation and Ch.70 domain/Dasha gates.
- Freeze BPHS alternative-Dasha sequences and Ch.47 Drekkana rules.
- Resolve Ch.74 Sudarshana lower-period arithmetic.
- Complete Jaimini dual-lord, direction and other sign-Dasha variants.
- Finish Zi Wei's remaining annual families and the civil-date-to-virtual-age year boundary.
- Obtain authorized Abu Ma'shar PN4 text.
- Freeze the candidate library, then create a separate private validation task. No personal event scoring belongs in this source-review task.
