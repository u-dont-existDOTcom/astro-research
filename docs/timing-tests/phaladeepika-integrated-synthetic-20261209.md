# Bounded integrated Phaladeepika synthetic regression

## Scope and frozen design

The research goal remains OPEN: determine which source-defined timing methods fit actual documented life events and generalize to genuinely unused evidence. This experiment is an engineering regression, not that evidence.

The [specification](../../tools/timing_tests/phaladeepika_integrated_pilot_spec.json) was frozen and pushed at `1fb439de3c181e4341b374aa33bc41b0a4904bb8` before astronomical generation or scoring. Implementation `d0cf3d95238da40feec3db7ff1feb18e9fddc959` was pushed before execution. It uses the source rules already collated in the [outcome](phaladeepika-outcomes-and-placement-20261209.md), [house-lord](phaladeepika-house-lords-transits-20261209.md), [Gochara](phaladeepika-yoga-gochara-20261209.md) and [Ashtakavarga](phaladeepika-star-grids-ashtakavarga-20261209.md) notes. No new historical claim is implied by combining rules: this is an explicit experimental composition.

Only invented coordinates: J2000 UTC, zero latitude/longitude and four origin offsets 0/17/61/113 days, Lahiri and Raman sidereal frames, mean nodes, 1,461 days per origin. No real person or event record was supplied. Reuse Moira 7.0.0 release and verify source frame and exact requested sample instant. There were 1,574 distinct transit epochs per frame (3,148 total), plus natal snapshots. Periods use exact rational age boundaries with 360/365.25 fixed clocks; transits are daily left-held cells. Do not round the period boundary to the day or claim exact astronomical ingress times.

| Layer | Named arms per chart/frame |
|---|---:|
| Chapter 19 major outcomes | 64 |
| Chapter 21 ordered pair outcomes | 64 |
| Chapter 20 house-lord outcomes | 64 |
| Chapter 26 transit rows | 6 |
| Ordered pair intersected with active AD lord transit | 384 |
| Total | 582 |

Four seeds, two opening balances, two clocks, both major lists and both relevant witness choices; irrelevant Rahu choice aliases retained for the major list, not duplicated for other families. The six transit modes keep raw topic rows, phase/Vedha gates, and four separate raw point-table conjunctions. Additional positive gates apply only to already favourable tags, never manufacture adverse tags. Pair/transit intersection requires the same domain and direction and the actual active subperiod lord. For a node period, classical-only transit coverage is absent; structural uncovered duration is reported. Unknown conditions have definite and definite-plus-unresolved exposure bounds. Astronomical Shadbala remains unverified and strength is not invented. Additional historical arms, strength, exact crossings and other source families remain open, not rejected.

## Scoring and regression checks

[Runner](../../tools/timing_tests/phaladeepika_integrated_pilot.py) uses only its versioned invented fixture. The daily overlap calculation is parity-tested against the existing common-shift exposure engine. Each artificial label has equal weight. Retain all 9 topic slots; no date is fabricated for an uncovered planted topic. Compute all 1,461 common integer shifts; constant scores are unrankable for z. Use exact fractional overlap of disjoint period slices with the sampled transit cells. Quiet burden is a genuine union of the nine topic predicates within the two fixed artificial quiet windows, not a sum or max of daily per-topic fractions. Compute the maximum standardized score over the full declared grid (including all chart/frame alternatives) for every shift; these exceedance fractions are diagnostic, not calibrated p-values.

Negative control: nine RNG-generated disjoint windows independent of chart scoring. Positive control: plant windows in the predeclared Janma/angular/360/first-adverse/Kapoor/raw-topic reference arm. Only three of nine topic slots had a fully active window under the frozen search rule. All three had overlap 1.0; six absent slots remain structural zero in every shift. This is deliberately circular construction for testing the integration, not independent evidence.

## Executed results

All 8 chart/frame combinations completed, 4,656 candidate arms and 18,624 score rows (2 label sets × 2 condition endpoints). Runtime 58.20 s for successful invocation. NumPy 2.3.5 from the compatible existing research environment was appended to the pinned Moira Python 3.12 release environment; the initial missing-NumPy attempt failed before scoring. Moira's package location and version were checked. Ten new regression tests passed; entire suite 515 passed.

Definite-only endpoints (z-selected winner in each family, overlap and mean background on the fixed nine-topic denominator):

| Family | Negative z | Negative overlap | Positive z | Positive overlap |
|---|---:|---:|---:|---:|
| Major | 1.9437 | 22.22% | 0.4528 | 22.22% |
| Pair | 1.5232 | 44.44% | 2.4668 | 33.33% |
| House | 1.9788 | 22.22% | 0.3345 | 22.22% |
| Transit | 1.4948 | 44.44% | 2.3473 | 33.33% |
| Pair/transit | 2.8228 | 11.11% | 4.5132 | 11.11% |

Planted arm: 33.33% fixed-denominator overlap (100% of three admitted labels), background 6.6271%, excess 26.7062 percentage points, z 2.4903434183, single-arm shift exceedance 4.9281%, quiet-union exposure 50%. All nine fixed denominator slots retained. The best z in the planted-label search instead matches only one of three admitted windows (11.11% of all slots), background 0.53%, z 4.5132, artificial origin +113 days. This is a specific failure of treating z alone as a recovery criterion, not a falsification of the source method. The planted arm was tied at the highest raw overlap (125 arms); by z it had 152 above and four tied including itself among 2,732 rankable arms; by excess it had eight above and four tied among all 4,656. Raw overlap and excess descriptive ranks were computed after the frozen run and do not change the primary z selection.

| Label set / endpoint | Observed grid maximum z | Common-shift full-grid fraction at or above it |
|---|---:|---:|
| Independent synthetic / definite | 2.822823 | 91.7864% |
| Independent synthetic / possible | 2.822823 | 92.8131% |
| Planted synthetic / definite | 4.513154 | 38.1930% |
| Planted synthetic / possible | 4.513154 | 38.1930% |

The chart-level best-z reference under the planted control is 2.6002, behind three other frame/origin combinations (Lahiri +113, Raman +61 and Raman +113). This does not establish chart-specific recovery. A high single-arm standardized score is insufficient to distinguish selection from signal, even in this deliberately planted fixture. The full-search fractions are not empirical false-positive rates, and one independent random draw is not a calibration experiment.

## Artifacts and reproducibility

[Versioned summary](results/phala-integrated-synthetic-20261209-v1/summary.json) includes every arm identity, all chart/frame and family maxima, and the full-shift maximum arrays. [Synthetic labels](results/phala-integrated-synthetic-20261209-v1/labels.json) list the artificial windows. [Compressed arm ledger](results/phala-integrated-synthetic-20261209-v1/arms.csv.gz) retains all 18,624 rows, gzip mtime zero; decompress to arms.csv (SHA-256 `a8f687f7db1ab20671d8912d5a2064a89627b19c2965e87c4ac37f0956bcf5c6`). Verified every row identity is unique, ledger/spec/label digests match, recomputed all definite family winners from ledger, and independently recomputed shift fractions from the saved max arrays. This is numerical readback, not independent model evaluation.

Run with Moira 7.0.0 and NumPy 2.3.5 in a compatible Python 3.12 environment:

```sh
python tools/timing_tests/phaladeepika_integrated_pilot.py --output-dir /tmp/new-synthetic-run
python -m unittest discover -s tests -p test_phaladeepika_integrated_pilot.py -v
```

No personal data or scores included; prior blocked personal scoring/transfer operations remain unexecuted and were not retried. Keep this bounded pilot distinct from the original 90-column benchmark. Next: address the independent-validation gap by preserving multiple scoring metrics and comparing exact period variants on genuinely unused authorized data; source expansion should proceed independently into Jaimini and Zi Wei rather than endlessly extend this synthetic fixture. Live strength backend and exact transit timing remain open.
