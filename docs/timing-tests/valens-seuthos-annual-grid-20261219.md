# Seuthos/Hermes sign-grid and Valens IV.30 annual distribution

Direct source: Riley's *Anthologies* [printed pp.91–94](https://talk.vonabisw.de/Valens/Valens2.pdf#page=91),
IV.27–30. Extends the [earlier scalar coordinates](valens-critodemus-seuthos-20261219.md).
The algorithms are explicit alternative readings/computational realizations,
not a claim to have settled the ancient calendar, and not observed outcomes.

## Seuthos IV.27–29

[Executable sampled chart curves](../../tools/timing_tests/valens_seuthos_grid.py)
bind three source anchor alternatives using one named whole-sign geometry
sensitivity: broad traditional angular houses (1/4/7/10), narrow signs
containing ASC or actual MC, and narrow with waxing requirement at night.
Exact syzygy is unresolved for strict waxing; the damaged lone-Node clause
remains separate and is not silently activated. Egyptian 365-day and
mean-Julian 365.25-day clocks determine completed years; neither is a
historical civil-calendar conversion.

The year-sign is incremented from the selected anchor. Four monthly
coordinates retain arc-vs-sign counting and both distance directions.
The daily rule retains two readings of days from the birth date
(residual since symbolic anniversary vs total elapsed days), three
intercalary choices (none, completed four-year blocks, literal quarter
per completed year), and two offset-count conventions. Both intercalary
variants are computational readings of IV.29, not exact Alexandrian leap
placement. For every annual, monthly and daily coordinate, expose sampled
sign change, natural benefic ruler and natural malefic ruler. These are
point samples (local noon in the runner); not exact interval durations
or actual event predictions. The initial sample cannot identify a prior
change, so its change indicator is zero.

No annual or monthly curve is repeated per daily setting. 318 declared
sign sequences (6 annual, 24 monthly, 288 daily) give 954 exploratory signals;
these are not independent ancient methods. An invented smooth 7,300-day
trajectory produced 403 distinct signal vectors and no constants.
Vector identity depends on chart and horizon.

The IV.28 lunar-phase timing clause is modeled separately with exact
new/full root bracketing and two natal phase displacement alternatives:
offset after each phase by the natal lag from the preceding syzygy,
or offset before each phase by the natal lead to the following syzygy.
Both apply to the combined new/full sequence; which phase is intended,
and whether the shifted phase should override the sign calculation,
remain open. The markers do not change the monthly sign curves.
No hourly factors or Dog-Star calendar are invented.

[Separate rank runner](../../tools/timing_tests/run_seuthos_shift_rank.py):
956 declared signals plus 11 existing controls, never overwrites the
65-arm Valens/Critodemus protocol. Invented ephemeris smoke (3 charts,
1,024 shifts) returned 2,901 ranked cells, all 956 candidates complete,
440 distinct candidate rank vectors. No personal data or scores in
this public run.

## IV.30 annual subdivision from year-stop ruler

[Exact annual partition and exposure bridge](../../tools/timing_tests/valens_annual_distribution.py)
separately implements the annual ruler-first sequence. This is not the
longer quarter-period sequence already recovered from IV.1–3.

- The printed year-day table equals minor-period weights multiplied by
  17/6 exactly, summing to 365.5 days. The normalized 365.25-day variant
  conserves the explicit clock, but is not literal.
- The separately printed fourfold minimum-period allocation with
  exceptional lunar 25-day and solar quarter-day values sums exactly
  to 365.25 days. Do not duplicate the normalized equivalent.
- The annual sign counts from ASC (completed years as zero-based
  offset); its traditional ruler begins the allocation. The source's
  Libra 28th ordinal year stops in Capricorn; the printed worked
  allocation starts Saturn, followed by Mercury/Venus/Jupiter/Mars/
  Moon/Sun. Natal longitude order and rotation of that printed example
  are separate order sensitivities, not universal source claims.
- Six clock/order variants yield 18 exact exposure curves (entry counts
  and natural benefic/malefic receiver fractions). The printed term-count
  example also survives as literal values, but its uncertain unit and
  corrupt figures are not admitted as a year clock.

Tests reproduce all seven annual weighted durations, all seven fourfold
example values, annual ruler, boundary behavior, normalization and
fractional exposure. Not yet part of a frozen private rank roster.

Next: compare separate Seuthos and IV.30 rosters only after freezing;
recover unresolved phase/temporal-hour/Dog-Star and IV.30 term-count
conventions; bind actual chart context for the topical clauses.

## Versioned expanded rank runner

The explicit flag `--include-iv30` adds the 18 exact annual curves to
the 956 Seuthos signals, for 974 declared exploratory candidates and
11 controls. Invented three-chart smoke: 2,955 matrix cells, all 974 arms
complete, 456 distinct candidate rank vectors; all 2,901 v1 cells
reproduced exactly, including reference shift ranks. The equivalence
count is fixture-specific, not independent method count.
