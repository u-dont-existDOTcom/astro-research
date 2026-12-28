# Jung marriage-aspect replication: results (2026-12-28)

## Finding

One of four frozen primary endpoints was positive after Holm adjustment: woman's Moon conjunct man's Ascendant (486 observed against 438.65 expected, 4.80% versus 4.33%, ratio 1.108, one-sided p=0.0042, Holm p=0.0168). The Sun–Moon and Moon–Moon conjunctions and the summed score did not pass the frozen threshold. The Moon–Ascendant result is sensitive to matching/cohort choices and does not establish an astrological causal effect. A post-freeze historical direction correction below shows that Jung's third batch actually peaked in the opposite direction and that the corresponding combined score was null. This is a retrospective analysis of existing data, not external preregistration or prospective validation.

## Provenance and denominators

[Frozen protocol](jung-marriage-replication-protocol-v1.md) and code were publicly pushed at commit f55d3c2f7813437908bd397b300b0a2020e30a5f before any observed chart-aspect outcomes were computed. The original protocol and code remain unchanged. The pinned source archive and SHA256, ephemeris, exclusion rules, aspect definitions, matching and null are in that protocol and in the [aggregate output](jung-marriage-replication-aggregate-v1.json). Swiss Ephemeris 2.10.03 and NumPy 2.3.5 were used. The 20,916 source trios yield 20,575 unique recorded mother–father profiles after removing 341 exact duplicate profiles, then 20,306 pairs with two zero zone fields. Exact year and 2° birth-location cells for both parents within collection blocks left 10,128 pairs in 2,359 exchangeable strata; 10,178 singleton pairs did not enter the primary comparison. The source measures recorded co-parenting, not a verified marriage certificate or relationship quality. See the [data source](https://github.com/tig12/g5-other/tree/b207d1db8f64dafce9b89fadafd6b8c35aca6e3b/gauquelin/heredity-newalch-20916).

## Frozen primary

9,999 uniformly randomized within-stratum bijections; exact expectation averaged across eligible father slots, including the actual match. The inclusive ±8° orb is fixed. The combined endpoint counts aspects per 100 pairs, not the percentage of couples with any aspect. Holm adjusts four one-sided tests.

| Conjunction | Observed count | Exact null expectation | Observed per 100 | Expected per 100 | Difference per 100 | Ratio | One-sided p | Holm p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Woman's Moon – man's Sun | 439 | 446.93 | 4.335 | 4.413 | -0.078 | 0.9823 | 0.6773 | 0.6773 |
| Moon – Moon | 455 | 446.18 | 4.492 | 4.405 | +0.087 | 1.0198 | 0.3231 | 0.6462 |
| Woman's Moon – man's Ascendant | 486 | 438.65 | 4.799 | 4.331 | +0.467 | 1.1079 | 0.0042 | 0.0168 |
| Sum of the three | 1380 | 1331.76 | 13.626 | 13.149 | +0.476 | 1.0362 | 0.0648 | 0.1944 |

The absolute Moon–Ascendant excess is 0.467 percentage points, or about 47 more hits than the conditional null expectation per 10,128 pairs. The central 95% permutation range for its count is 404–475; it is a null reference range, not an effect confidence interval.

## All 50 aspect cells

Three of 50 secondary endpoints had two-sided raw p below 0.05; none survived Holm across 50. The strongest three are listed here; the full 50 are in the aggregate output. They include the already-tested Moon–Ascendant primary and do not represent independent validation.

| Aspect | Observed | Expected | Two-sided p | Holm p |
|---|---:|---:|---:|---:|
| female_Sun_opp_male_Venus | 510 | 460.11 | 0.0052 | 0.2600 |
| female_Moon_conj_male_Ascendant | 486 | 438.65 | 0.0078 | 0.3822 |
| female_Mars_conj_male_Ascendant | 506 | 465.66 | 0.0254 | 1.0000 |

## Prespecified robustness checks

All seven are reported. Sensitivities use 1,999 permutations, and the last two columns adjust four endpoints within each run. They are overlapping, correlated alternative designs, not seven independent replications.

| Matching / cohort | N | Observed per 100 | Expected per 100 | Difference per 100 | Ratio | One-sided p | Holm p | Combined Holm p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Primary: 2° cells, exact years | 10128 | 4.799 | 4.331 | +0.467 | 1.1079 | 0.0042 | 0.0168 | 0.1944 |
| 1° cells, exact years | 9135 | 4.871 | 4.394 | +0.477 | 1.1086 | 0.0085 | 0.0340 | 0.1485 |
| 5° cells, exact years | 14221 | 4.606 | 4.292 | +0.314 | 1.0732 | 0.0250 | 0.1000 | 0.2595 |
| 2° cells, five-year cohorts | 16067 | 4.656 | 4.486 | +0.169 | 1.0377 | 0.1355 | 0.5420 | 0.7950 |
| Unrestricted shuffle | 20306 | 4.491 | 4.455 | +0.037 | 1.0082 | 0.4310 | 1.0000 | 1.0000 |
| All zones, clock + offset | 10142 | 4.792 | 4.325 | +0.467 | 1.1079 | 0.0065 | 0.0260 | 0.1875 |
| All zones, clock − offset | 10142 | 4.792 | 4.330 | +0.462 | 1.1067 | 0.0060 | 0.0240 | 0.2010 |
| Exclude either minute = 00 | 8651 | 4.866 | 4.358 | +0.509 | 1.1167 | 0.0045 | 0.0180 | 0.1230 |

The excess stays positive across designs but becomes small and non-significant with five-year cohorts and unrestricted shuffling. The 1° matched and non-round-hour sensitivity preserve a similar excess; the 5° matched result is smaller and fails correction. Including the nonzero-zone records under either offset convention changes little because very few become exchangeable. These results leave unresolved whether the signal is a genuine within-stratum association, residual demographic/record-collection structure, selective eligibility or chance. Exact year matching does not preserve age in days, and birth location does not measure where partners met. Additional tests should freeze a new independent cohort and evaluate both directional hypotheses, source strata and eligibility, and real birth-time precision.

## Historical-source clarification (post-freeze)

A reread of [Jung's original article, Table I and paragraph 895](https://www.rhesusnegative.net/staynegative/wp-content/uploads/2022/05/synchronicity_an_acausal_connecting_principlp-CG_Jung.pdf) shows Table I is headed female then male: the first 180 couples contained female Moon–male Sun (18, 10%), female Moon–male Ascendant (14, 7.7%), and Moon–Moon (13, 7.2%). Paragraph 895 lists Ascendant–Moon, rather than Moon–Ascendant in that order, for the 9.6% maximum in the last 83 couples; the frozen protocol's attribution of the last maximum to female Moon–male Ascendant was incorrect. We conservatively preserve the frozen targets and analyze the historical direction as a separate post-freeze clarification, not a replacement confirmatory test.

The [post-freeze script](../tools/astrohd/jung_marriage_historical_direction.py) reran the same 50-aspect permutations from the same archive and reproduced the frozen primary and secondary result dictionaries exactly before recombining the third term. See [aggregate output](jung-marriage-historical-direction-aggregate.json).

| Conjunction | Observed count | Exact null expectation | Observed per 100 | Expected per 100 | Difference per 100 | Ratio | One-sided p | Holm p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Woman's Moon – man's Sun | 439 | 446.93 | 4.335 | 4.413 | -0.078 | 0.9823 | 0.6773 | 0.9860 |
| Moon – Moon | 455 | 446.18 | 4.492 | 4.405 | +0.087 | 1.0198 | 0.3231 | 0.9860 |
| Woman's Ascendant – man's Moon | 451 | 437.69 | 4.453 | 4.322 | +0.131 | 1.0304 | 0.2465 | 0.9860 |
| Sum of the three | 1345 | 1330.80 | 13.280 | 13.140 | +0.140 | 1.0107 | 0.3363 | 0.9860 |

The reverse direction was already tested in the frozen secondary family (two-sided p=0.4711, Holm p=1). The corrected historical-direction composite is null (one-sided p=0.3363, ratio 1.011). All four exploratory Holm p values are 0.986. This is not support for replicating Jung's three batch maxima as a set. His maxima were originally exploratory and he acknowledged their statistical limitations.

## Researcher expectation boundary

Jung's discussion (paragraph 905) raises the possible relation of psychological interest to chance events. This run audits outcome disclosure and fixed analysis choices, not whether beliefs or desires influence otherwise physically independent random processes. That would require a separate design measuring expectations before outcomes, multiple independent investigators and central blinded randomization/analysis. No effect of researcher beliefs can be inferred from these results.

Only aggregate summaries and reproducible code are committed: no birth rows, individual charts, identifiers, candidate pairings or small-stratum summaries.
