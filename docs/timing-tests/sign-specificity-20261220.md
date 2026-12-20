# Does a sign clock distinguish the chosen rulers?

Hold a previously selected daily sign series and event windows fixed. Classical domiciles give four signs for Mars and Saturn together (Aries, Scorpio, Capricorn and Aquarius). Rotate this set by each of the other 11 offsets to preserve its internal spacing. As a second comparison, examine the other 494 ways to flag four out of twelve signs. These two sets of controls overlap.

For every candidate, weight each event window equally, using mean activity within each window. Shift the entire chronology by each circular offset, keeping all lengths and gaps unchanged. Divide the number of strictly lower alignments by the calendar length, including alignment zero in the denominator. Apply the same numerical tolerance as the common runner. Save flagged days, event exposure and tied shifts. The same four-sign set can also be compared across records by its lower rank across them.

The public implementation is [sign_specificity.py](../../tools/timing_tests/sign_specificity.py). The [tests](../../tests/test_sign_specificity.py) include all 495 direct replays against a calendar with unequal windows. An alternative number of active days is possible even when the number of selected signs is fixed. The exhaustive shift rank calibrates each set on its own calendar.

This is a specificity check conditional on an already selected clock. The subsets are highly dependent, cannot supply a probability of the theory being correct and do not correct for choosing the clock. No substitute is promoted or added to the roster. Use new, independently supplied observations for confirmation.

## When two clocks flag the same number of dates

The paired coverage check divides each day into neither, first only, second only or both. It reports the same partition for the event windows. A long window contributes the fraction of its days in each cell and has the same weight as a one-day window. Compare agreement and union with their own calendar fractions. The ratio is undefined for a cell absent throughout the calendar. Assess each summary against whole-calendar shifts and comparison charts with the original two rules fixed. Agreement and union are exploratory summaries of the selected clocks. Treating them as additional candidate methods would require rerunning the full selection comparison.

## Separating agreement from the two individual hit rates

If each clock already flags three quarters of the event dates, even independent flags would agree on nine sixteenths. To test for additional overlap, measure the fraction flagged by both minus the product of the individual fractions. Subtract the same difference on the complete calendar to account for association already present between the clocks. This descriptive difference of covariances depends on the marginal rates. It does not estimate independent predictive value.

Use identical circular offsets for both clocks and recompute the two individual rates and overlap at every offset. Repeat for each of 495 common four-sign sets. Report the fixed-set ranks and how often the best intersection after a fresh choice of signs on a shifted calendar meets the original threshold. This last check covers only the sign search with the two clocks held fixed. Earlier choices of clocks and observables remain exploratory.
