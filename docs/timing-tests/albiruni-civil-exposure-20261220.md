# Al-Biruni and the time of day

A local-noon sample assigns a whole day to one lord. That makes a strong
assumption when the event's hour is unknown. The alternative here gives
each lord its actual share of the day, allowing for several boundaries
in one day. The original noon coordinates remain available unchanged.

## Inherited rules and added assumptions

The [source notes for §522](albiruni-revolution-clocks-20261219.md)
document the four competing year clocks, nested signs, annual sphere
sequence and competing directions. This extension inherits that reading
of the Wright translation, pp. 119–120. See the
[facsimile catalogue](https://www.skyscript.co.uk/albiruni_elements.html).
The test adds a modern treatment of imprecise time and inherits the
same two natural ruler classes. The choice of classes, the presumed
association with events, and uniform weighting over elapsed time are
research hypotheses. The natural class labels imply no event outcome.

The [implementation](../../tools/timing_tests/albiruni_civil_exposure.py)
uses actual successive local midnights converted to astronomical time.
Define a function of elapsed time since birth that equals one when the
active ruler is in the specified class, zero otherwise. The difference
of its cumulative integral at two midnights divided by the elapsed day
length gives the new value. In particular, when the first Aries
subperiod ends at 365.25 divided by 169 elapsed days, starting at
midnight, Mars receives about 16.1% of day three. The noon sample gives
Mars zero. The last subdivision in the printed schedule absorbs the
one-minute residual. The solar-return version computes roots through
the final midnight.

## What is compared

Four clocks times four layers times two classes give 32 signals.
The weekly class pair and four daily counting choices times two classes
give another ten. These 42 paired alternatives add no independent
historical witnesses. Dates preceding birth are unavailable. True
event-hour weighting would require separate evidence. A shift score
remains a retrospective measure on a fixed set of date windows.

Run `python3 -m unittest discover -s tests -p test_albiruni_civil_exposure.py -v`.
The [tests](../../tests/test_albiruni_civil_exposure.py) compare boundaries
to exact fractions, check both short and long days, and verify agreement
away from changes and disagreement on a split day. For an invented
three-chart matrix, use `python3 -m tools.timing_tests.run_cycle_shift_rank --family biruni_fraction --smoke --output /tmp/new-fraction-smoke.json`
with an unused external file. All 42 signals and 11 controls are
available for all three fixture charts.
