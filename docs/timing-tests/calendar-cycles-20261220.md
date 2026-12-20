# Maya calendar recurrences and modern numerology

These are two independent source traditions. The comparison uses the
same [runner](../../tools/timing_tests/run_cycle_shift_rank.py) and
[calendar code](../../tools/timing_tests/calendar_cycles.py) for both.
A teaching about an interval does not, by itself, imply that a life
event should land in that interval. All event scores are hypotheses.

## Maya sources and conversions

The Smithsonian National Museum of the American Indian describes the
[calendar system](https://maya.nmai.si.edu/calendar/calendar-system) and
[2012 correlation](https://maya.nmai.si.edu/2012-resetting-count/meaning-of-2012).
Use 21 December 2012 as 4 Ajaw, 3 Kankin. The 13 and 20 cycles yield
260 days. The Haab counts 365 days. A complete Calendar Round spans
18,980 days. The runner checks the sign and number on every sample
against the existing engine. This is a civil-date convention. There is
no adjustment for a local ritual day boundary. Relative returns cancel
out an additive change to the anchor if applied equally at both ends.

[Kenneth Johnson's primer](https://www.mayanmajix.com/wp/a-primer-of-mayan-astrology/),
especially the 13 Kawoq example and the lessons on rows and the
Calendar Round, reports modern K’iche’ practice and changes over time.
It is one witness. The two axial counts include the birth day. They
give elapsed offsets of eight and six, as confirmed by the worked
glyphs. Combining the axes yields three rows.

| Row | Offsets in elapsed days | Age scheme A | Age scheme B |
| --- | --- | --- | --- |
| 1 | −14, −8, −2 | 0–12 | 0–25 |
| 2 | −6, 0, 6 | 13–34 | 26–51 |
| 3 | 2, 8, 14 | 35–51 | 52–77 |

The 20 signals cover each of nine returns, each row, the five-sign
cross, all nine, the enclosing 29-day span, both age-gated row
schemes, Haab, Calendar Round and a progressed layer. The latter adds
13 days to the nine positions once 52 Haab have elapsed. This clock
and its cut at the second Round are research choices. Keep the original
positions available. The teaching discusses meditation on the signs.
It does not establish which recurrences ought to mark life events.

## Modern numerology sources and choices

Hans Decoz describes [short cycles](https://www.worldnumerology.com/do-your-own-reading/),
[annual timing](https://www.worldnumerology.com/personal-numerology-forecast/)
and [Pinnacles](https://www.worldnumerology.com/numerology-pinnacles/).
The Personal Year adds birth month and day to the calendar year. Add
the current month for Personal Month, then the current day for Personal
Day, reducing each sum to 1 through 9. Use the January calendar reset.
The first 27 binary signals retain each digit separately at each scale.
Within any one scale, changing a birth date merely permutes all nine
columns. A maximum across those columns cannot identify a birth date.

For the Pinnacles, reduce birth month, day and year separately, retaining
11, 22 and 33. Form the month plus day, day plus year, first plus
second Pinnacle, and month plus year. Reduce each the same way.
Subtract the single-digit Life Path from 36 for the first transition
age and add nine years twice for the next two. The primary clock
switches on reaching that age. A second clock includes that age in
the outgoing period as a boundary sensitivity. Each has 12 signals.

* The birthday year of the first transition and of any transition.
* The second, third and fourth periods individually.
* Equality of the single-digit active Pinnacle with each short cycle.
* For the first transition and for all transitions, the two years
  before the switch and the final year before it. These operationalize
  the source's approximate preparation period and emphasis on its latter
  part. End each lead interval at the switch, excluding the switch day.

The 51 numerology signals include exploratory digit matches and annual
age intervals. A yearly indicator cannot locate a particular day.
Both families use completed Gregorian ages, with March 1 for a leap
birthday in common years. Unsupported post-row horizons are unavailable.
Unreached Round and progression dates are unavailable. Other constant
curves remain visible and receive zero strict rank.

## Checks

Run the [five focused tests](../../tests/test_calendar_cycles.py) with
`python3 -m unittest discover -s tests -p test_calendar_cycles.py -v`.
The earlier anchor check removes complete Rounds before converting to a
Python date. The tests also cover inclusive offsets, both progressions
in the source examples, the published Pinnacles and transition edges.
Running `python3 -m tools.timing_tests.run_cycle_shift_rank --family calendar --smoke --output /tmp/new-calendar-smoke.json`
with a fresh external destination evaluates three invented charts and
82 columns including 11 controls. Two Round-related columns lack support
on that short fixture.
