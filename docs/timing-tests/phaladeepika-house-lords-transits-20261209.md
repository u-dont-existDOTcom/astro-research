# Phaladeepika Chapter 20: house-lord topics and transit timing gates

Status: source-bounded generic implementation. No private chart, event history, individual score or prospective predictive validation.

## Sources and scope

Compared G. S. Kapoor's [Phaladeepika](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf), printed pp.182–194 (PDF indices 181–193, inspected page images), with V. Subrahmanya Sastri's [1950 Chapter 20 text and translation](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621592.html) and [Sanskrit chapter transcription](https://kundalivigyan.com/phaladeepika/20-dashapahar-phal). House topics and sign classes refer to [Chapter 1.6, 8, 10–18](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621573.html). The English witnesses differ in several local strength and placement conditions; the source register is selective, not a full independent translation or a claim of uniquely correct semantics.

## House-lord layer (20.2–20)

[Implementation](../../tools/timing_tests/phaladeepika_house_lords.py). All twelve houses have one favourable and one adverse topic row (24 rows). The adverse verses 15–20 have two house-specific positions each. Classical seven-planet sign ownership, counted from natal Lagna, is an explicit whole-sign arm. Preserve both houses owned by a planet and the conditions of each row. Do not assign Rahu/Ketu house ownership or treat their empty ownership set as a prediction.

- 20.2–13 local strength predicates retain the Sanskrit/Sastri reading and Kapoor's more explicit house-strength requirements separately. A full-strength house and a full-strength planet are not interchangeable. The weak-lord predicates in 15–20 remain local to their clauses.
- 20.14: the Sastri list is represented by disjunctive favourable placement; a stricter Kapoor-wording sensitivity requires a good house and own/exaltation/retrograde support. The latter is a conservative operational interpretation, not an asserted distinct Sanskrit reading. Adverse conditions are independent; simultaneous favourable/adverse flags remain possible. Unknown strength, placement or motion facts stay unresolved. No invented binary strength threshold.
- 20.5's broader female-association versus spouse rendering and 20.19a's elder versus sibling referent remain distinct coded witness arms. Terms relating to family, loss or ceremonies do not establish specific actual events. Selective topic tags are analytical metadata, not a comprehensive literal translation. No individual mortality or disease-risk inference.
- Bind each house-lord clause to its exact full MD occurrence and clip at birth only after calculating the complete period. 20.43–44's distinct subperiod manifestation gate is not silently substituted for that MD layer: on the categorical no-self reading, the self-subperiod is inactive, and another subperiod requires supplied relationship or similar-placement facts. The dependency on the source's relation definition (15.30) remains open.
- 20.41 functional lordship: keep the angular, trinal, 3/6/11, and specified eighth-house exception clauses independently; no precedence or net goodness. 20.42 tests the two distinct lord roles with either-qualifying-placement versus both-placements reading, treating the latter as a restrictive sensitivity. The separate 45–49 relation doctrine still needs collation.

## Source-relative and ordinal timing predicates

[Implementation](../../tools/timing_tests/phaladeepika_transit_gates.py).

| Verse | Executable scope and limits |
|---|---|
| 20.23 | AD lord of actual natal star's inclusive 3rd/5th/7th star, or natal Moon's sign/eighth-sign lord; supplied MD malefic status. Do not count from a shifted alternative seed. |
| 20.24 | Absolute first-series MD ordinal (4th Saturn, 6th Jupiter, 5th Mars/Rahu), end-of-sign condition, and 6/8/12 ownership as independent conditions. Never repeat ordinal modulo nine. Caller supplies the end-portion fact; Kapoor's final-degree reading is a possible convention, not an implicit threshold. |
| 20.25–27 | Special Mars and Venus placement predicates, general adverse placement flag. The upward-facing sign fact and malefic association remain supplied; no intensity number or priority. |
| 20.28 | Directed enmity predicates, enemy-sign occupation, and separately labeled sixth-house addition in the English rendering. |
| 20.29 | Topic and polarity from the house counted from the MD lord to the AD lord; adverse 6/8/12, other houses favourable. |
| 20.33 | Beginning/middle/end from Chapter 1.8's rising-sign class, with equal thirds as an explicit sensitivity; use full period before clipping. The separate middle-life clause has no declared age thresholds and is not operationalized. |

The Chapter 1 topic map is not the BPHS Chapter 11 map used for Sudarshana. In particular, this source places mother under 4 and father under 9, rather than automatically using 10 for father. Topics are neutral labels; no exact-event conversion from a house subject. Applying these Dasha rules to the 22.16 shifted-star engine is an explicit composition, not an asserted uniquely prescribed historical rule.

## Transit-conditioned layers

20.34 selects the house occupied in transit by a natal-strong MD lord under supportive sign dignity. 20.35 has the English natal-adversity reading and a separate weak-at-birth plus adverse-transit grammatical sensitivity; no choice by fit. 20.36 supplies a Moon predicate relative to the MD lord; natal versus transiting reference, and 5/9 versus 1/5/9 trinal scope, are explicit alternatives. 20.37 keeps adverse transit dignity/combustion and own/exaltation/retrograde flags separately even when they conflict. 20.38 uses the English witnesses' AD-lord exaltation reading for the Sun/Jupiter favourable gate and Sun alone for adverse signs; the AD's underlying polarity is a separate supplied fact. Relative sign dignity belongs to the specified period lord, not to the transiting Moon/Sun/Jupiter.

20.59–62 are attributed to Sripati. The implemented 59 house set is combined with supplied Lagna varga/benefic-contact facts; 60's favourable transit table relative to natal Moon is supplied rather than guessed. 61 shares the 36 lunar predicate, not a statistically independent confirmation. Crucially, **62 associates that predicate with the house occupied by the transiting Moon counted from natal Lagna**, so its topic coordinate is different from the house used to evaluate the lunar condition. When a chart fact is unavailable, the affected gate remains unresolved. Independent flags are not a composite score.

## Astronomy and interval bridge

[Chart bridge](../../tools/timing_tests/phaladeepika_chart_bridge.py) reuses the existing Moira-compatible sidereal snapshot and BPHS classical relation implementation; Phaladeepika 1.6 agrees with the seven-planet ownership and exaltation signs. Natural versus natal/transit compound friendship and relation direction are explicit input arms, not claims of a unique Chapter 20 reading. Node sign dignities remain unknown. Validate natal/transit provider, build, ayanamsa and node-mode identity, and use natal Lagna; never substitute the transit ascendant. Strength, retrograde and combustion facts must be supplied separately (no invented thresholds).

Interval intersection requires a common already-projected age/day axis. Gaps are marked unavailable, not negative results. The optional left-held sample builder explicitly approximates the state over a cell and verifies the sample instant. It does not claim that sampled sign boundaries, retrograde stations or combustion changes are exact crossing times. An independent exact-boundary or resolution-convergence evaluation is still required before a precise timing claim.

## Verse coverage ledger

| Chapter 20 range | Current status |
|---|---|
| 1 | Scope described; no standalone prediction. |
| 2–20 | Selective house-lord topic/gate registry; strength and other chart-fact conventions not uniquely fixed. |
| 21 | Cross-chapter interpretation dependencies (1, 2, 5, 14–18) mapped but not fully composed. |
| 22 | Earlier vargottama and competing dusthana pair flags. |
| 23–30 | Bounded gates/relative topics; source-specific strength and magnitude rules remain separate. |
| 31–32, 40, 55, 58 | Historical mortality-related clauses; not admitted to an individual risk endpoint. |
| 33–38 | Period-phase sensitivity and conditional transit rules implemented; 33 middle-life clause open; sampled astronomy only. |
| 39 | Node association and terminal phase not yet operationalized. |
| 41–44 | Independent functional flags and bounded pair/manifestation rules. |
| 45–54 | Wider relation/yoga and node interpretation, competing readings: open. |
| 56–57 | Ascending/descending dignity arcs, D9 conditions and late-half rule: open. |
| 59–62 | Bounded Sripati predicates and house-topic timing; caller facts for remaining varga/favourable transit tables. |
| 63 | Explicit cross-source/reference choices: no unified engine yet. |

This is a coverage ledger, not a claim that Chapter 20 or the tradition is complete.

## Verification

[25 new tests](../../tests/test_phaladeepika_house_transits.py) cover all ascendants and 24 rows, separate local witness conditions, full-parent clipping, every relative sign pair, natal-star offsets, absolute ordinal, sign-class phases, contradictory flags, unknown facts, correct 62 house mapping, direction and epoch of friendship, frame identity, and exact interval intersection with gaps. An invented J2000 UTC epoch/zero-coordinate Moira 7.0.0 smoke exercised Lahiri and Raman with six-hour left-held cells: eight clipped segments per frame, 16 total, 14 source flags per segment, unknown strength/motion/combustion retained. This verifies execution and sampling, not ephemeris accuracy or event fit.

Next: source-bind 15.30 relationships, 45–54 yoga/node predicates, 56–57 and Chapter 26 transit tables. Freeze a bounded integrated candidate with explicit source and input choices before any independent outcome evaluation. Do not wait for an exhaustive reading of every classical text to test an already frozen bounded candidate, or silently present a bounded test as testing all of a tradition.

Follow-up: [relationship, strength, yoga and Gochara layer](phaladeepika-yoga-gochara-20261209.md) implements 15.30, bounded 20.39/45–54/56–57 and Chapter 26 basic tables. The 26.2 base rule supplies 20.60 in an explicitly labeled cross-chapter composition; unresolved strength and crossing policies remain.
