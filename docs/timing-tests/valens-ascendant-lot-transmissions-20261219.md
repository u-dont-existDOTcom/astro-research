# Valens IV.19 and IV.25: Ascendant and four Lots

Direct source: Riley's *Anthologies*, [printed p.86 (IV.19)](https://talk.vonabisw.de/Valens/Valens2.pdf#page=86)
and [printed pp.90–91 (IV.25 and marginal notes 17–18)](https://talk.vonabisw.de/Valens/Valens2.pdf#page=90).
The [separate executable registry](../../tools/timing_tests/valens_asc_lot_outcomes.py)
extends the source coverage, not the earlier frozen time-lord rank roster.

- IV.19 names seven ASC→planet rows and authorizes the corresponding
  planet→ASC readings, subject to the actual suitability of each planet.
  Seven sets of 23 selected local clauses can therefore be queried in
  either direction. Saturn at night and Mars by day are emphases, not
  necessary conditions for the adverse statements to apply; this distinction
  is represented separately in the result.
- IV.25 names Fortune, Daimon (Spirit), Love and Necessity as transmitters
  or receivers, without specifying a particular counterparty in the
  general clauses. The registry exposes 24 selected local clauses for
  the four named Lots, with an explicit role and unknown counterparty.
  It does not assign planetary period lengths to nonplanetary actors.
- Fortune's lower-rank and instability clauses have a disjunctive gate:
  preceding an angle OR malefic aspect. Daimon's adverse clauses have a
  conjunctive gate. Necessity's conjunction gate is not substituted with
  generic hard aspect. Context has three values; competing local clauses
  can both apply, and missing data do not count as negative evidence.
- The marginal notes give sect-reversed directed arcs between Fortune
  and Daimon, projected from ASC, in opposite directions for Love and
  Necessity. The code accepts already calculated Lot longitudes, uses
  normalized modulo arithmetic, and tests direction, sect and wrap.
  Marginal-note provenance is distinct from the main text.

The 47 selected local clauses and 13 context predicates are operational
paraphrases, not an exhaustive ancient judgment. The Love section contains
historically stigmatizing and deterministic claims about identity and
conduct; these have deliberately not been encoded as personal predictions.
Medical, death, and life-choice forecasts are also excluded. The selected
clauses retain topical meaning, not a net scalar.

Remaining: bind actual chart geometry and explicit period-layer/actor
alternatives, preserving the general IV.17 context; do not treat ASC or
Lots as if they were additional moving planets in the earlier periods.
