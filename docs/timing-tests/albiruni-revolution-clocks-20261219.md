# Al-Biruni §522: annual sphere lords and nested sign clocks

Source: Al-Biruni, *Book of Instruction*, Wright translation (1934),
[§522, printed pp119–120](https://www.skyscript.co.uk/pdf/pubs/texts/albiruni/docs/albiruni.pdf).
Source-defined timing coordinates, not an outcome model or evidence of
astrological validity. Do not conflate planetary sphere lords and sign
domicile lords.

The text describes the tropical solar anniversary, yearly sphere-order
rulers starting from the birth ascendant's lord (a Babylonian alternative
uses the birth hour's lord), a separate yearly sign progression,
thirteen month-sign divisions returning to the year's sign by month 13,
a further thirteen subdivisions, and week/day sign calculations.
There are both direct and reverse daily counting readings. Wright's
footnote refers to a different Junctinus numerical schedule; it has not
been independently recovered or modeled.

[Exact implementation](../../tools/timing_tests/albiruni_revolutions.py):

- Year sphere lord is the birth ASC's domicile lord, rotating forward
  through Saturn/Jupiter/Mars/Sun/Venus/Mercury/Moon. Separately accept an
  explicitly supplied birth-hour lord for the Babylonian reading; if
  unknown that year's hour-seeded actor remains unavailable.
- Annual sign progresses one sign per completed year from the ASC sign,
  and its domicile lord need not equal the sphere lord. The first month
  begins from the annual sign; the thirteenth returns to that sign.
  The smaller period starts from the monthly sign as an explicitly
  named reconstruction of the nested instruction, not a fully
  unambiguous source prescription.
- The machine-readable text's monthly duration is 28d 1h 51m, producing
  a 365d 3m year over thirteen months. Its smaller period is 2d 3h 50m;
  thirteen produce 28d 1h 50m, one minute short of the monthly duration.
  Preserve the literal first twelve smaller periods and reconcile only
  the last by one minute, as a declared computational decision; the
  original scan has not been visually verified. Also test each
  subdivision equally with explicit 365-day, 365.25-day and actual
  geocentric tropical solar-return bounds. The source links annual
  revolution to the natal solar longitude; the exact-root realization
  uses a bounded numerical bracket. Not a recovery of an ancient
  observational minute or calendar convention.
- Divide completed elapsed days by seven; the quotient is the offset
  of the week sign from the radix ASC. The remainder is separately
  counted forward or backward from either week sign or radix sign,
  preserving the source's syntactic ambiguity. This is elapsed time
  from birth, not a civil week/day-of-week implementation.
- The annual sign and thirteen-month model overlaps previously
  implemented Lilly p716. Do not claim these are independent traditions'
  evidence. The separate sphere sequence, nested smaller cycle and
  daily/weekly calculations are additional candidates.

42 exploratory daily-sampled curves:
32 from the four named clocks crossed with annual sphere lord, year
sign lord, month sign lord and nested subperiod sign lord, then natural
benefic/malefic indicators; 2 weekly-sign indicators, 8 daily-sign
indicators (two counting origins, two directions, two natural classes).
All use the existing daily sample instants, not continuous exposure
through the civil-day bins. Exact rational coordinates are the reference;
the vector adapter uses floating day values. No chart topic, event
polarity or compound outcome judgment is alleged. Birth-hour seeded
annual lord is not scored (no validated birth-hour computation);
the distinct monthly actual solar-longitude return chart mentioned by
the source remains open, not equated to the thirteen-month sign clock.

[Tests](../../tests/test_albiruni_revolutions.py): exact residual,
distinct sphere/sign lords, nested closure with four clock modes,
week/day conventions, solar return synthetic roots, sampled parity
away from boundaries, missing support.
[Runner](../../tools/timing_tests/run_albiruni_shift_rank.py):
`python -m tools.timing_tests.run_albiruni_shift_rank --smoke --output /tmp/albiruni-new-smoke.json`.
Invented ephemeris smoke 3 charts × 53 columns = 159 ranked cells
including all 42 candidate curves and 11 established controls; all
complete, 38 distinct candidate rank vectors, eight sky/calendar controls invariant. No private outcome
results in this repository.

Next: frozen separate retrospective run with exact shared-control
verification; recover temporal planetary-hour and monthly solar return
geometry, topic-specific judgments, and the original printed table.
