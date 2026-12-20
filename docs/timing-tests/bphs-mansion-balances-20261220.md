# Timing by lunar mansion and the two readings of Hora

The [earlier source map](bphs-ch46-dasha-source-map-20261207.md)
records unresolved starting balances and two star lists. A worked
commentary now supplies arithmetic that the short verses do not state.
The [adapter](../../tools/timing_tests/mansion.py) keeps the earlier
candidate matrices intact.

## Where to check the calculations

* [Padma Nabha Sharma, Hindi commentary and Sanskrit text](https://archive.org/stream/brihatparasharhorashastrampadmanabhasharma/Brihat%20Parashar%20Hora%20Shastram%20-%20Padma%20Nabha%20Sharma_djvu.txt),
  chapter 46, printed pp. 250–259. Search the OCR near lines
  15459–15498, 15874–15909 and 15927–15955. OCR sometimes swaps
  digits and misnumbers verses. Check operations independently.
* [English edition labelled R. Santhanam](https://archive.org/stream/brihatparasarahorashastrabyr.santhanam/Brihat%20Par%C4%81%C5%9Bara%20Hor%C4%81%20%C5%9Ah%C4%81stra%20By%20R.%20Santhanam_djvu.txt),
  chapter 46, lines 32872–32906, 33780–33793 and 33971–33976.
  Compare the prose treatment of Mrigashira with the table layout.
* The Sanskrit and modern glosses of [46.40](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-40/),
  [46.41](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-41/),
  [46.42](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-42/)
  and [46.43](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-43/)
  give starting counts, eligibility and years. The [parallel English list](https://divyachadhava.com/en/sanatan-sahitya/bphs-chapter-46-dashas-of-grahas)
  makes a separate test possible.

## Sixty years and 28 mansions

Require the Sun in the rising sign, using the same Lahiri sidereal
frame as the earlier comparisons. Sharma explicitly alternates groups
of three and four four times from Ashwini. Include Abhijit. The first
three rulers receive ten years each and the other five receive six each.
Within each group allocate equal shares to its mansions. If the lord
has Y years and n mansions, i full mansions precede the birth mansion
in that group and fraction f of that mansion has elapsed, the remaining
period is Y × (1 − (i + f) / n).

For Sharma's Shatabhisha example, the birth mansion comes first in
Rahu's four. Each mansion gets 18 months. With 1,155 of 3,992 units
elapsed, 18 × 1,155 / 3,992 months have elapsed. Three additional
whole shares remain after the current one. The English Mrigashira
example instead consumes one whole share under the Sun before the
partial share. The worked examples support the group calculation.

The alternate English list includes Abhijit but omits Chitra. Its 27
assigned names do not form a regular 27-mansion zodiac. It reallocates
Punarvasu, Uttara Ashadha and Revati. Keep its written order within
each group as a transcription sensitivity and abstain for Chitra.
A layout error could explain the differences. The original source of
the discrepancy remains open.

## How long is a mansion?

For the 60- and 108-year methods Sharma counts the last quarter of
Uttara Ashadha and the first fifteenth of Shravana as Abhijit. The
worked example treats the quarter as time. Of 3,616 elapsed-time
units for a complete Uttara Ashadha, 2,712 remain in its shortened
definition. A birth 1,208 units after entry has used 1,208 / 2,712
of that share. Three ways to reproduce or contrast this reading follow.

1. Solve adjacent lunar crossings and partition the two actual transit
   durations. Use elapsed time inside the resulting interval.
2. Split at fixed longitudes 276°40′ and 280°53′20″. Solve crossings
   of those points, then use the elapsed time inside the interval.
3. Use the same fixed longitudes but measure angular progress directly.

All three are tested for the 60-year system. The third already exists
for Ashtottari so only the first two are new there. Preserve the
ungated Ashtottari diagnostic, the Rahu clause and the day/fortnight
clause separately. Use the existing 360 and 365.2425 day scales for
compatibility with that comparison. The other two sequences use 360
and 365.25 days. No automatic second rotation.

## Thirty-six years

The lagna wording and Sharma's example favor the rising half-sign
reading of Hora. [Class notes, PDF p. 64](https://www.vedicastrologer.org/classes/book1-for-CD.pdf)
spell out the odd/even reversal. Compare the half-sign with the
Sun in daylight or Moon at night. Test a separate unequal temporal
hour from the weekday of the preceding local sunrise as a sensitivity
to the online gloss. This imports a different hour algorithm. Treat it
as an experimental comparison only. Both use three solar horizon
conventions. Preserve day and night from the actual corresponding
sunrise and sunset. The balance uses actual mansion time, as in
the Jupiter examples. The 1,155 × 3 product supports three years
despite a conflicting digit in the Hindi OCR.

The same commentary gives worked balances for the prior conditional
systems, including Shodashottari and Chaturashiti-sama. It raises
support for the already recorded actual-time versions. It does not
justify changing their earlier scores or dropping competing clocks.

## Checks and limits

Six [tests](../../tests/test_mansion.py) check the two tables, worked
shares, uneven lunar speed, sign wrap, day/hour disagreement and
missing horizons. Run `python3 -m tools.timing_tests.run_cycle_shift_rank --family mansion --smoke --output /tmp/fresh-mansion.json`
with an unused destination. The three invented charts support 16, 24
and 8 of 72 signals respectively. Eight are common across them, plus
eleven controls. Each family contributes 24 signals. Ineligible or
short timelines stay unavailable. Mars/Saturn and Venus/Jupiter are
the common exploratory classifiers. Neither event topics nor the
direction of an event can be inferred from them alone.
