# Literal direction ages and modern date-realization alternatives

The [1647 direction key audit](lilly-primary-direction-keys-20261218.md)
preserves Ptolemy's p709 nominal years/months/days, and Naibod's p713–715
literal years/days/hours with explicit 365-day carry. It separates them from
the modern constant-key elapsed-year approach. These new arithmetic
comparators bind those nominal components to transparent modern elapsed
day scales or Gregorian UTC calendar dates; they do **not** recover the
historical civil calendar, local clock, or intended birthday arithmetic.

## Seven variants, exact integer arcminutes

| Candidate | Interpretation |
|---|---|
| Ptolemy continuous tropical | Exact arcminutes / 60 × 365.24219 elapsed days |
| Ptolemy nominal 360 | 360-day years and 30-day months, reflecting the explicit 5 arcminutes/month and 6 days/minute arithmetic only |
| Ptolemy Gregorian components | Add nominal years/months to the birth instant, then elapsed days |
| Naibod constant tropical | 3548 arcseconds per nominal year × 365.24219 elapsed days |
| Naibod printed 365 | Literal printed table years × 365 plus normalized days/hours |
| Naibod printed 365.25 | Same literal normalized age tuple, years × 365.25 |
| Naibod printed Gregorian | Literal years added as modern Gregorian anniversaries, then elapsed days/hours |

All elapsed offsets are exact rational numbers. Gregorian variants
normalize an explicitly aware instant to UTC; add the total nominal
month count to the original calendar year/month, clamp invalid day
once to the destination month end, then add elapsed days and hours.
For example, an invented 2000-02-29 plus 13 months gives March 29,
2001, not March 28 from clamping twice. No local DST or old-style year
is presumed. These are labeled comparison conventions, not source claims
that Lilly intended a 360-day lived year or a modern UTC/Gregorian
anniversary. No hidden angular quantization: the caller must supply
an integer arcminute. The computed alternatives do not substitute for
missing printed rows.

## Exhaustive literal table

The table's normalized degree-plus-minute range is 0°00′ to 90°59′
inclusive (5,460 integer arcminute combinations). The unresolved p714
39′ row affects 91 different combinations; 5,369 have literal source
support. Across 5,277 adjacent known pairs no increment is nonpositive;
even the sequence across gaps remains strictly increasing. The
irregular 8′ cell does not imply a reversal. The smallest positive
adjacent step is 1d4h (0°07′ → 0°08′); the greatest is 11d4h (0°08′ →
0°09′), repeated at other degree rows. Unknown cells remain excluded
rather than interpolated.

Compared with the exact 3548-arcsecond constant and 365.24219-day
year, the literal 365-day offsets range from a residual of about
−27.0253 days at 90°08′ to +0.01985 days at 0°40′. This is a
finite table residual, not an error relative to a known real outcome.
The spread combines the calendar-unit choice and literal table arithmetic;
do not infer twenty-seven days of astrological forecast accuracy.

For two published source example arcs, using an explicitly invented
UTC birth anchor 2000-02-29 12:00, the elapsed days compare as follows:

| Candidate | 11°55′ | 19°52′ |
|---|---:|---:|
| Ptolemy continuous tropical | 4352.4694 | 7256.1448 |
| Ptolemy nominal 360 | 4290 | 7152 |
| Ptolemy Gregorian components | 4352 | 7255 |
| Naibod constant tropical | 4416.2599 | 7362.4919 |
| Naibod printed 365 | 4413.5833 | 7357.875 |
| Naibod printed 365.25 | 4416.5833 | 7362.875 |
| Naibod printed Gregorian components | 4416.5833 | 7362.875 |

Those are synthetic arithmetic offsets; no individual birth record or
actual life event is used. The [60-arm modern comparison](lilly-geometry-key-experiment-20261218.md)
remains frozen, not retroactively revised with these new alternatives.
An eventual scoring adapter must predefine arc quantization and
common partial source support; printed ages beyond 90°59′ and the
unresolved 39′ component cannot be silently replaced with computed ages.
A full chart may contain such arcs, so the present finite-domain
comparator deliberately does not offer a rank under partial coverage.

Code: [nominal date realization](../../tools/timing_tests/lilly_nominal_date_realization.py)
and [four exhaustive/calendar tests](../../tests/test_lilly_nominal_date_realization.py).
