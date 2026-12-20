# How often does a daily rule fit by chance?

[Tools](../../tools/timing_tests/chronology_controls.py) and
[invented-data tests](../../tests/test_chronology_controls.py) for reviewing a fixed
daily calendar. Match the comparison to what is known about the events.

## A short report

For a fully classified week, let the rule mark m of n days. If k days were
eventful and those dates were equally likely to have been any k distinct dates,
the number of ways to have exactly h hits is
`choose(m,h) × choose(n−m,k−h)`. Divide the sum from h upwards by
`choose(n,k)` for the one-sided comparison. Conditional on k, the difference
in event rates between marked and other days increases with h. A statement of
general agreement supplies neither k nor h. The calculation cannot be applied
to such a statement. Unknown days are never silently scored as quiet.

## A historical chronology

1. Hold the rule and the calendar fixed. Move all dates together by each
   circular offset. This preserves relative spacing on the circle. Divide the
   number of ties or higher scores by all offsets, including zero. A small
   fraction is evidence of unusual alignment under this particular shift
   model only. The model assumes alignment is exchangeable under those
   shifts. Secular trends, weekdays and seasonal changes can violate that assumption.
2. For single dates, another comparison conditions on the number of event days
   within each calendar group, for example the Mondays in a given month and
   year. Select distinct dates within each group without replacement. Convolve
   their integer counts. This preserves calendar group counts but can break
   timing between linked events. Do not treat these two comparisons as
   independent replications.
3. To see how nearby dates affect the result, chain consecutive gaps up to a
   stated number of days and give each chain one vote. Keep those weights
   fixed under every shift. Proximity alone cannot identify a life episode.
4. Show the entire interval for uncertain dates. The original comparison uses
   the fraction of the interval marked. Partial coverage is not a known hit.
   Report exact dates separately. Missing or uncertain importance is a
   different issue from date precision. When k unspecified entries might be
   excluded, the possible retained hit count lies between max(0, h−k) and
   min(h, n−k). This bounds the result without labelling any particular date.
5. If the best rule was selected on these dates, rerun that same selection
   for each offset using the same candidate set, score ranks and tie handling.
   Keep the exact fixed-rule test and a sampled search comparison separate.
   A selection check over a later expanded roster answers a different question
   from the one over the first roster on which the rule appeared.

For linked uncertain windows, a single shift must apply to the entire group.
Where independent ratings of importance exist, retain the full chronology and
also score the separately defined subsets. Record which answers were obtained
before seeing a prediction or a match label. Never tune a rule by discarding
misses. A hit describes timing alone unless event content was also specified
and scored separately in advance.

Run `python3 -m unittest discover -s tests -p test_chronology_controls.py -v`.
The tests enumerate every seven-day subset, check the finite-population counts
in a stratified example, compare circular replay with direct rolling, and
verify deletion bounds against exhaustive enumeration.

## Testing whether the rule preferentially marks personally important events

Ask for importance independently of the marks on every date. Keep a separate
answer about how certain the date is. Apply the rule unchanged and report both
fractions, marked among the higher-impact dates and marked among the lower-impact
dates. Form their difference, then recompute it while shifting all dates together.
As another comparison, keep dates and marks fixed and shuffle importance labels
only among rated dates, preserving the number of higher-impact labels. The latter
assumes those labels are exchangeable, which may fail if importance varies by
age, topic or recall. Neither comparison changes the original chronology.
Missing responses are counted and omitted from both denominators. A single
known group gives no contrast. If respondents have seen predictions or the idea
was suggested by the original results, the comparison remains exploratory.
