# What Valens's daily count can tell us

Valens assigns a sign to a day. A separate step is needed to predict an event. This module reproduces the count and leaves the judgment open.

## Reconstructing the example

In [Book V.7, pp. 97–98 of Riley's translation](https://talk.vonabisw.de/Valens/Valens2.pdf#page=97), Valens multiplies completed years by 5¼ and adds the days since the anniversary. He counts from the rising sign. His example uses 36 years and 243 days. In a 365-day Egyptian calendar, Mechir 13 is day 163 and Phaophi 10 is day 40. Including both endpoints gives 365 − 163 + 40 + 1 = 243. The printed total is 432. Removing 360 leaves 72, a multiple of 12. Starting with Virgo as one and ending at Leo as twelve matches the example.

The [implementation](../../tools/timing_tests/valens_operative_day.py) stores the total in quarter-days. Dropping the fraction before counting is our convention. The worked example has no fraction so it cannot decide that question. The sign index starts at zero for Aries. The place starts at one for the Ascendant, so a remainder of zero means twelve.

The civil adapter takes two Gregorian dates using an explicit choice of inclusive days or elapsed days. Dates change at midnight. The caller must choose the time zone. A leap-day birth requires a separate anniversary decision. The adapter does not reconstruct an ancient calendar. The alternative starting point after the Moon, lunar inclination, condition of the ruler, transits and yearly indications remain outside this count. No favorable or unfavorable outcome follows from the arithmetic alone.

## Testing a topic

[Book II.37K/38P, p. 50](https://talk.vonabisw.de/Valens/Valens2.pdf#page=50) associates marriage with the seventh sign and considers Venus and other factors. V.7's example connects the day's place to a topic. Using place seven alone to flag a relationship change is a new hypothesis. Extending marriage to broader romantic contact is another assumption. Neither passage establishes an event, its direction or a probability.

The place depends only on the calendar count. Changing the rising sign changes the zodiac sign reached, but leaves the dates of place seven unchanged. Between anniversaries there is one such day per twelve. Seven of twelve successive seven-day windows include one when the count runs continuously. Check actual coverage across birthdays. An event known only to the month will almost inevitably overlap a marked day. Compare the fraction of each interval marked against shifted intervals of equal width and retain every miss.

[Tests](../../tests/test_valens_operative_day.py) include the historical count, synthetic birthdays, discarded fractions, place invariance and ordinary weekly coverage.
