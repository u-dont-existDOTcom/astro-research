# Ptolemy's annual, monthly and daily rulers

## What the text gives

[Ptolemy, Tetrabiblos IV.10, Robbins translation, pp. 449–455](https://penelope.uchicago.edu/Thayer/e/roman/texts/ptolemy/tetrabiblos/4c%2A.html)
distinguishes five starting places. The Ascendant concerns the body
and journeys, Fortune concerns property, the Moon feelings and
marriage, the Sun reputation and honors, and the Midheaven other
actions and relationships. Retain separate coordinates. The current
generic event score does not use private topic labels and cannot test
those particular associations.

For [Fortune, IV.2](https://penelope.uchicago.edu/Thayer/e/roman/texts/ptolemy/tetrabiblos/4a%2A.html)
add the arc from Sun to Moon to the Ascendant by both day and night.
This matters whenever a separate engine changes its formula at sunset.
Use tropical signs and classical domicile lords.

Robbins takes one sign per year from each starting place, followed by
shorter counts from the active annual and monthly places. His notes
81–83 on this page distinguish the following numerical readings.

| Days per monthly sign | Days per daily sign | Basis |
| ---: | ---: | --- |
| 28 | 7/3 | Reading preferred by the editor |
| 28 | 5/2 | Keep the edited month and vary the day length attested in two manuscripts |
| 30 | 5/2 | Later proposal in note 82. The editor reports no manuscript support for 30 |

The middle pairing isolates a single factor. The evidence for 5/2
does not establish the 30-day month. We keep one year per sign.
The degree-based alternative mentioned in note 81 is outside this test.

## Explicit implementation choices

The [implementation](../../tools/timing_tests/ptolemy_clocks.py) samples
local noon. Whole elapsed years advance the starting sign. Compare
365 days, 365.25 days and successive actual solar returns. Two
interpretations of the shorter origins remain visible.

* In the nested calculation, count whole months since the current
  anniversary and whole daily periods since the start of that month.
  Retain residual days through the anniversary. For example, under a
  365.25-day year, a fourteenth monthly sign starts at day 364 under
  the 28-day reading and persists for 1.25 days. No equalizing stretch
  is applied.
* In the continuous calculation, both shorter counts use all the days
  since birth. Add the month count to the annual sign and the daily
  count to that monthly sign. This tests a possible reading of the
  birth references. The text does not settle all reset conventions.

Count occupancy of the active signs, consistent with the explanation
of ingress in note 83. Use Jupiter at the annual level, the number
of Sun, Mars, Venus and Mercury present at the monthly level, and the
Moon at the daily level. The unrestricted primary directions and
their Saturn transits are outside this partial implementation.

Each of five starts and three year clocks has one annual indicator,
four monthly occupancy counts, and six daily schedules each scored
four ways. The daily sign's ruler can be Mars/Saturn or Venus/Jupiter.
The other two scores test the Moon's presence and occupancy of at
least two different levels. Four planets in the monthly sign count
as only one level for this last test. These are research choices,
including the two-level threshold. They give 435 variants, many
strongly related. They cannot predict topic, severity or polarity
from a bare hit.

Run the [five tests](../../tests/test_ptolemy_clocks.py) with
`python3 -m unittest discover -s tests -p test_ptolemy_clocks.py -v`.
Run the [runner](../../tools/timing_tests/run_cycle_shift_rank.py)
with `python3 -m tools.timing_tests.run_cycle_shift_rank --family ptolemy --smoke --output /tmp/fresh-ptolemy.json`.
All 435 variants and eleven controls cover all three invented charts.
Charts whose calendar reaches before birth remain unavailable, as
does the return clock without its solar roots.
