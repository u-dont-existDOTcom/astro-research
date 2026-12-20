# Seven conditional dasha sequences

The [original source map](bphs-ch46-dasha-source-map-20261207.md)
and [sequence selector](../../tools/timing_tests/bphs_nakshatra_dasha.py)
supply the starting lords, inclusive counts and nominal period lengths.
This [new adapter](../../tools/timing_tests/conditional_periods.py)
checks each birth condition before mapping a single rotated cycle to
the daily comparison. It keeps inapplicable variants unavailable.

## Dwisaptati balance

Read the Sanskrit text and its English gloss together.
[46.37](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-37/)
starts the count from Mula.
[46.38](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-38/)
gives nine years per ruler and distinguishes the ascendant lord in
the seventh from the seventh lord in the ascendant.
[46.39](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-39/)
directs the reader to the Vimshottari treatment of elapsed and
remaining periods. [46.16](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-16/)
gives the proportion. The [parallel English text](https://divyachadhava.com/en/sanatan-sahitya/bphs-chapter-46-dashas-of-grahas)
explains elapsed time in the lunar mansion at verse 16 but changes
the eligibility condition in its 37–39 paragraph. Keep both tests.

Using the computed entry and exit times of the sidereal Moon in its
birth mansion, the remaining first period is nine times the duration
from birth to exit divided by the full duration from entry to exit.
For a quarter of the time elapsed the balance is 6.75 years. The
angular fraction is a separate sensitivity. No unadjusted first
period is offered for this system. The nominal years and modern
astronomical time scale remain separate issues.

## Birth divisions and scope

Use the inherited Lahiri sidereal convention and classical domicile
lords. [6.5](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-6/verse-5/)
gives the odd/even reversal for Hora. Start odd signs with the Sun,
even signs with the Moon and change at 15 degrees.
[6.12](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-6/verse-12/)
starts the nine equal divisions from the sign itself, its ninth or
its fifth by modality. [6.15](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-6/verse-15/)
starts the twelve divisions from the sign itself. Exact new and full
Moon boundaries have no assigned fortnight here.

* Shodashottari uses [46.24](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-24/).
  Dwadashottari uses [46.27](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-27/).
* Panchottari retains [46.29](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-29/)
  and the separate English rendering. Shatabdika uses identical rising
  signs in the natal chart and the ninth division.
* Chaturashiti-sama follows the tenth-lord condition of
  [46.35](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-35/).
  Shattrimshat-sama follows the existing ascendant-Hora reading of
  [46.43](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-43/).
  The English gloss there could suggest a planetary hour. That
  alternative has not been equated with a half-sign.

These six systems have seven eligibility variants. Their first-period
balances remain less explicit. Compare elapsed mansion time, angular
progress and a full initial period as research conventions. Together
with two Dwisaptati readings and two balances this gives 25 combinations.
Two year scales (360 and 365.25 days) and two class comparisons
(Mars/Saturn, Venus/Jupiter) give 100 signals. No inferred repeating
cycle, subperiod or topic judgment. A true gate can still have no
score when the calendar outlasts the first rotation.

## Checking coverage

Run `python3 -m unittest discover -s tests -p test_conditional_periods.py -v`
for [five focused tests](../../tests/test_conditional_periods.py) and
`python3 -m tools.timing_tests.run_cycle_shift_rank --family conditional --smoke --output /tmp/new-conditional-smoke.json`
for an unused external file. Among three invented charts the eligible
clause counts are 2, 2 and 1. The corresponding scores exist for 12,
24 and 12 signals. No candidate covers all three. All eleven controls
remain complete. Compare an eligible reference only with alternatives
that meet that same condition and support the same tested signals.
Never give the others losing scores or include a partial result in the
existing all-chart maximum.
