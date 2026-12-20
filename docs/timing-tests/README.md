# Timing tests: source-defined methods and validation controls

This folder contains a registry of ninety timing columns: 82 chart-dependent
methods plus eight sky-only or calendar controls. The legacy benchmark uses
exact-day event indexes; the range-aware controls preserve uncertain date
intervals. The public repository contains generic method definitions, source
notes, synthetic fixtures and invented-data tests only.

Personal birth records, event dates/ranges, narratives, event-theme mappings,
per-person scores and private forecast outputs remain in the private
`astro-private` repository. They are not stored in this repository, its
fixtures or its CI artifacts. **Coverage clarification (9 December):** the ninety columns are the original executable benchmark, not an exhaustive library of historical methods. Later source-defined calculations, topic mappings, and transit conditions are tracked in the [source-method coverage matrix](source-method-coverage-20261206.md). Calculator correctness, source-rule coverage, runnable event binding and independent predictive validation are separate milestones. Not every newly added module is wired into the original benchmark.

The code is in [`tools/timing_tests`](../../tools/timing_tests);
`example_person.json` is an invented person with made-up dates for testing.
The calculation engine is in [`engine`](../../engine).

## How to run

```
pip install pyswisseph numpy tzdata
cd tools/timing_tests
export ASTRO_EPHE=/path/to/ephe          # folder with sepl_18.se1 and semo_18.se1 from the Swiss Ephemeris
export ASTRO_PERSON=example_person.json  # invented fixture only
python run_all.py results.json           # every technique, the family-wise check, fit-then-test
python decoys.py 300 decoys.json         # the person's chart against 300 other charts
python kinds.py kinds.json               # does a technique point to the kind of event?
python range_decoys.py --decoys 300 --output decoys-ranges.json
python range_alerts.py --output alert-burden.json
```

The legacy run_all.py, decoys.py and kinds.py use exact-day event indexes. Do not pass interval-coded events to those legacy scripts by converting a range to its start date. The range-aware scripts accept inclusive start/end windows in a ranges array (a one-day event has identical start and end dates). The invented example_person.json remains suitable for smoke-testing the legacy exact-day path. Personal scoring runs belong in the private workspace, not public CI.

## The four original controls

1. **Shifted dates.** For each technique, a daily "activation" is computed for about fifteen years. Its mean on the person's dates is compared with its mean on the same set of dates moved together through the table, 4,000 times. Moving the dates together keeps their clustering (three events in one month stay three events in one month). Independent random dates do not, and make ordinary results look significant.
2. **The best of many.** With ninety techniques, a few will look good by luck. For every shifted set of dates the best technique is found, and the person's best technique is compared with those.
3. **Other people's charts.** The chart-based techniques are computed for 300 other birth moments (same place, born within two years of the person) and scored against the person's real dates. A technique that reads this chart should do better with this chart.
4. **Fit, then test.** The techniques are weighted by how well they matched the earlier half of the dates, and the weighted system is scored on the later half; then the other way round. This is the direct test of the idea that a system fitted to someone's past will find the rest of their life.

The interval-aware additions are documented separately in [Range-aware controls](range-controls.md) and the [6 December coverage audit](coverage-audit-20261206.md). They add two safeguards to the generic evaluation design:

5. **Chart-specificity with date ranges.** range_decoys.py compares the reference chart against 300 decoy charts using the same inclusive event windows and the same shared circular shifts. It compares the reference chart's best-of-82 result with each decoy's own best-of-82 result. The eight sky-only columns are excluded because they do not vary with birth chart.
6. **Alert burden and confirmed quiet periods.** range_alerts.py measures how often each of the 90 columns would raise an alert. Unmatched alerts are not called false alarms. A false-alert measure is produced only for intervals explicitly confirmed by the owner as quiet; unreported dates are never treated as quiet.

`kinds.py` asks a different question: with the dates fixed, does a technique name the right area of life (love, work, home, body and so on)? Its null shuffles the areas among the dates.

## The techniques

The table records the current candidate definitions and declared parameters.
Source-driven additions must be versioned and frozen before any private
outcome scoring. Orbs are given as the width of a bell curve.

| Family | Techniques |
|---|---|
| Transits | Slow planets to all natal points, hard and soft aspects (1°); Saturn to Pluto to the personal points; each slow planet, the Node and Chiron on their own; slow planets to the angles; Mars; the fast planets; Jupiter and Venus "easy" days; Uranus |
| Cycles | Returns and quarter-returns of Jupiter, Saturn, the Node, Mars and Venus (2°) |
| Curves in the manner of Godbout | Counts of transit aspects within 1.32° and of transit contacts to natal midpoints within 0.35°, six variants; also his rule of the year's five highest peaks (`peak_rule` in `base.py`). Geometry only: the keyword side of Mastro is not reproduced here |
| Stations, eclipses, lunations | Stations within 1.5° of a natal point; eclipses within 3°; New and Full Moons on natal points |
| The Moon | Lunar return; the Moon on the Sun, Moon or angles; return of the birth Sun-Moon phase |
| Solar arcs | All directed points to all natal points (0.15°); with half-squares (Ebertin); to natal midpoints; the angles only |
| Secondary progressions | Progressed Moon aspects, sign changes and phase; progressed inner planets; progressed angles |
| Tertiary and minor progressions | Inner planets and Moon to natal points |
| Primary directions | Planets to the four angles by Naibod's and Ptolemy's keys; with zodiacal aspects; direct and converse |
| Profections | Transits of and to the lord of the year; the profected Ascendant and Midheaven at 30° a year |
| Zodiacal releasing | Changes of level-2 and level-3 periods from Spirit and Fortune; "peak" days |
| Firdaria | Changes of sub-period |
| Vimshottari dasha | Changes of second- and third-level periods, with 365.25-day and 360-day years |
| Human Design | Open channels completed by the day's transits; the Sun or Earth in a natal gate |
| BaZi | Officer-star days; days, months and years that clash or combine with the spouse palace; clash days; changes of luck pillar |
| Numerology | Personal day, month and year 1, 5 or 9 |
| Maya day-count | Birth day-sign, birth number, return of the birth day |
| Sky only | Any New or Full Moon; any eclipse; any station; Mercury, Venus and Mars retrograde; waxing Moon |
| Controls | Biorhythm critical days and emotional extremes; the week of the birthday; weekends |

## Validation status and privacy boundary

This public repository contains no personal chronology, birth record,
interview, event-theme mapping, per-person score or private forecast output.
The 90-method registry and its control design are research infrastructure, not
a claim that the methods have been validated. No personal scoring is part of
the active source-review task.

The controls address retrospective search and model-selection effects. They do
not replace independent validation: any candidate discovered on one person's
record must be frozen unchanged and tested on independent people or genuinely
unused outcomes. A selection-adjusted result quantifies the full search null;
it does not by itself establish that a candidate is false or true.

The proprietary Mastro forecast-curve method and its public source gaps are
documented separately in [Forecast curves](../mastro/forecast-curves.md).
Personal curves, theme mappings and evaluation results remain private.

## Interval-aware controls

See [range-controls.md](range-controls.md) for the input format, equal-event weighting, shared circular-shift null, decoy-chart statistics, alert thresholds, and the strict requirement for owner-confirmed quiet intervals. See [coverage-audit-20261206.md](coverage-audit-20261206.md) for the executable method-family inventory and gaps not yet tested.


## BPHS Kalachakra source maps

- [Chapter 46/64 calculation and source map](bphs-kalachakra-source-map-20261207.md)
- [Chapter 64 Antardasha outcome map](bphs-ch64-antardasha-outcome-map-20261208.md)
- [Goud Chapter 65 Rasi-Dasha outcomes in Amsa](bphs-ch65-rasi-dasha-outcomes-source-map-20261208.md)
- [Machine-readable Kalachakra outcome registry](../../tools/timing_tests/bphs_kalachakra_outcomes.json)

## Adding a technique

Write a function that takes a chart (the dictionary built by `chart_of` in `techniques.py`) and returns one number for each day of the table, higher when the technique says the day matters more. Add it to `TECHS` with a name, a family and a flag for birth-time sensitivity. Fix its parameters before running it on anyone's dates.

- [BPHS Kalachakra candidate specification and scoring boundary](bphs-kalachakra-candidate-spec-20261208.md)
- [Moira 7.0.0 Kalachakra ayanamsa compatibility](moira-7.0.0-kalachakra-ayanamsa-compatibility-20261208.md)

## 2026-12-12–13 additions

- [China historical birthplace civil-time standards](china-historical-civil-time-standards-20261212.md): evidence-indexed regional civil-clock rules. The query helper returns all candidates and never selects one offset automatically.
- [Harbin / Chinese Eastern Railway historical clock timeline](china-harbin-time-timeline-20261212.md): primary-source relative changes, 1918 and March 1922 derived +08:23, distinct edition-bound +08:26 (1924/25 and 1928–1932), relative 1919 and 1927 witnesses and separate 1932 transitions.
- [Zi Wei classical event-outcome rules and timing variants](ziwei-classical-outcome-rules-20261212.md): source-backed outcome clauses and separate timing-coordinate variants; no new candidate has been scored.
- [Quanshu Vol. III natal-star binding and Miao-status comparison](ziwei-quanshu-miao-and-group-binding-20261212.md): natal-star layer and group-specific birth-year filters, with unresolved dignity-heading application kept diagnostic-only.
- [Jielan/Jingxiang Ji annual rules and competing method](ziwei-jielan-competing-method-20261212.md): editorial provenance, competing annual trigger arms and brightness/outcome variants.
- [1607 Xudaozang 18-Flying-Stars Zi Wei method](ziwei-xudaozang-18-flying-stars-20261212.md): a separate historical system with its own placement and timing rules; 36 birth-hour slots have 37 transcribed occurrences due to a duplicated 亥 upper entry, located on NLC Volume I pages 11–24.

- [Quanshu individual limit and Dou Jun palace outcomes](ziwei-quanshu-specific-limit-doujun-20261218.md) — two digital witnesses, distinct month/year/decade scope, six transformation condition diagnostics and three bounded palace arms, no default or score.

- [Wang Caisan attributed continuous daily Dou Jun cursor](ziwei-wang-continuous-day-cursor-20261218.md): explicit regular lunar-month lengths, competing reset and continuous day cursor; no calendar or outcome policy selected.

- [Wang Caisan primary preview pages](ziwei-wang-primary-preview-20261218.md): natal Life/Body intercalary alternatives, direct metal-four table verification, bounded auxiliary coordinates and annual Tian Ma.
- [Quanshu decade/annual condition atoms](ziwei-quanshu-decade-atomic-conditions-20261218.md): branch-group predicates, six/seven actor lists and annual position counts, explicit scopes and unselected any/all readings.

- [Quanshu and edited Jielan recurrence comparison](ziwei-quanshu-jielan-recurrence-20261218.md) — distinct annual Yang/Tuo versus Qi Sha contact, literal Geng/Jia examples, separate editor reversal and any/all geometry sensitivities.

- [Lilly 1647 degree-retaining annual profections](lilly-profections-1647-20261218.md) — two sequential lords, exact-return and printed-scale clocks, selected direct table cells, thirteen monthly parts; no scoring.
- [Quanshu independent period adjudication and Jielan priority readings](ziwei-period-adjudication-20261218.md) — six independent judgments, exact oppositions, unresolved scope/priority and non-transitive contact geometry.

- [Lilly original printed calendar and annual revolution](lilly-printed-calendar-revolution-20261218.md) — 88/90 conversion cells and 355/366 literal calendar cells, calendar anomalies, ten contact fixtures, return interpolation/fortune and unselected condition scopes.
- [Quanshu and Jielan trajectory/half witnesses](ziwei-trajectory-half-witnesses-20261218.md) — early/later reversal conditions and abundance-based editor-added fifth-volume split.
- [Xudaozang hour-order diagrams](ziwei-xudaozang-hour-order-diagrams-20261218.md) — 24 original rows, separate rotation phases and literal mismatches.
- [Lilly directional return contacts and transits](lilly-return-transit-contacts-20261218.md) — 42 annual pairs, actor-bound p737 conditions, distinct daily rays and signed bracket candidate.
- [Quanshu/Jielan bamboo-limit rosters](ziwei-bamboo-limit-rosters-20261218.md) — two vs three named actors and structural degeneracy across 1,728 synthetic anchor pairs.
- [1607 Xudaozang three-configuration conditions](ziwei-xudaozang-three-ju-conditions-20261218.md) — direct pp12/18–24, same-actor vs independent binding and period-local exceptions.

- [Lilly direction–profection–revolution concurrence](lilly-direction-concurrence-20261218.md) — both actor bindings, disagreement and deferred-effects alternatives, same-significator duration candidate, three source date-label checks.
- [1607 Xudaozang neighboring-period clauses](ziwei-xudaozang-period-neighbors-20261218.md) — alternative relative directions; 11 distinct month labels, independent polarity relationships.

- [Seven-planet Bamboo reverse periods and Quanshu cross-reference](xingxue-bamboo-reverse-periods-20261218.md) — original Xingxue Dacheng numeric example, pauses, actor-specific steps, conflicting roster and Saturn witnesses; distinct from Zi Wei.

- [Lilly primary-direction keys](lilly-primary-direction-keys-20261218.md) — Ptolemy, Maginus and Naibod separated; literal arithmetic, 361/372 Maginus cells and printed direction-age discrepancies; no direction solver or score.
- [Quanshu Emperor antecedent context](ziwei-quanshu-emperor-context-20261218.md) — Distinct named ruler actors, functional strengths and four-stage Gold Lock coordinate; Emperor reverse numbers still unresolved.
- [Xudaozang period actor bindings](ziwei-xudaozang-period-actor-bindings-20261218.md) — Opposed conditional actors incompatible with natal quartet rotations; reverse anchors, small cry and three-day locus remain distinct unselected readings.
- [Three-Day Palace independent lunar comparators](xingxue-three-day-lunar-comparators-20261218.md) — 45 source-degree Moon region, three-day Moon verse and worked lunar lodge comparator; no automatic Xudaozang equivalence.

- [Six-clock primary-direction pilot](lilly-key-comparison-20261218.md) — common modern arcs, legacy parity, missing-cell and constant-exposure handling, invented decoy run and frozen independent runner.
- [Lilly position-circle geometry](lilly-position-circle-20261218.md) — fixed signed poles and separate modern Regiomontanus-plane comparator; 44 source term-boundary checks.
- [Quanshu annual financial candidate](ziwei-quanshu-annual-financial-candidate-20261218.md) — 23 source-explicit financial arms with one-encounter hypothesis, interval bindings and abstentions; no event score.

- [Crossed direction geometry and six keys](lilly-geometry-key-experiment-20261218.md) — ten distinct geometric rosters/variants, per-declared-contact activation scale, strict abstention, streaming 60-arm comparison with invented fixture and frozen discovery runner.
- [Quanshu financial exposure](ziwei-quanshu-financial-exposure-20261218.md) — separate directional event support, fractional-day bounds and confirmed quiet-window burden with explicit conditional-shift diagnostics; synthetic only.

- [Nominal direction-age realization](lilly-nominal-date-realization-20261218.md) — seven explicit modern calendar/unit alternatives and exhaustive 5,369/5,460 literal source table cells; no private scoring.

- [Printed-age table support](lilly-printed-age-support-20261218.md) — fourteen quantized age arms, same contact mask for matched sensitivity, conservative full-roster bounds, separate exact analytic controls and external runner.
- [Direction curve quiet exposure](lilly-curve-quiet-exposure-20261218.md) — 60-arm event vs confirmed quiet comparison, fixed quantile diagnostics, uncertainty and unrecorded abstentions; external only.

- [Common-shift cross-family ranks](cross-family-shift-rank-20261218.md) — empirically ranked event-window activation across the legacy 90 columns and 60 direction variants, with common-source max, explicit ties, and separate sky/calendar controls.

- [Valens planetary period clocks](valens-chronocrator-clocks-20261219.md) — seven explicit competing calculations from Books IV, VI and the later addition X.3; source example parity and literal numerical-table residuals.

- [Critodemus and Seuthos/Hermes](valens-critodemus-seuthos-20261219.md): two 28-year clock realizations producing six additional exposure curves and separate, partly bound annual/month/day/hour coordinates.

- [Valens ordered luminary transmissions](valens-luminary-transmission-outcomes-20261219.md): 14 source-located Sun/Moon pair rows, 70 selected conditional or unqualified local clauses, no combined judgment.
- [Valens ordered planetary transmissions](valens-planetary-transmission-outcomes-20261219.md): all 49 ordered classical-planet pairs, 229 selected local clauses, 84 conditional; no chart context or combined judgment.

- [Valens Ascendant and four Lots](valens-ascendant-lot-transmissions-20261219.md): 14 directed ASC/classical-planet rows and four Lots in either role, 47 selected clauses; separate marginal-note formulae for Love and Necessity.

- [Vedic period families](vedic-period-common-shift-20261219.md): 316 diagnostic curves, four shifted seeds and their three layers, five Kalachakra balances, measured/angle Yogini, and separate Ashtottari eligibility.
- [Al-Biruni hour and actual return geometry](albiruni-hour-and-return-20261219.md): 36 diagnostic signals, separate unequal-hour and sunrise-day seeds, exact solar return longitude roots.
- [Al-Biruni §522](albiruni-revolution-clocks-20261219.md): annual sphere and sign lords, nested thirteen-part cycles, weekly/daily direction and origin alternatives, 42 sampled signals.
- [Persian Firdaria](persian-firdaria-20261219.md): two nodal placements, three explicit clock realizations, exact association periods and 84 diagnostic arms in a separate rank runner.
- [Seuthos and IV.30 annual timing grids](valens-seuthos-annual-grid-20261219.md): 956 sampled/phase candidate signals and 18 separate exact annual exposure curves; synthetic ephemeris smoke, historical calendar and outcome gates unresolved.

- [Valens chart context and period layers](valens-chart-context-20261219.md): III.2 operative degree sectors, named whole-sign contact and actor scope variants, layer-specific candidate pair mapping.

- [Zi Wei cycle-contact comparison](ziwei-cycle-common-shift-20261219.md)

- [Human Design and Gene Keys timing diagnostics](hd-gene-keys-transit-common-shift-20261219.md)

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
