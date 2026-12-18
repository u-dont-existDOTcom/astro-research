# Quanshu annual financial exposure and quiet-window pilot

**Synthetic-only functionality.** This adapter connects the bounded
[Quanshu annual financial candidate](ziwei-quanshu-annual-financial-candidate-20261218.md)
to the established fractional-day/common-shift method in
`kalachakra_event_scoring.py`. It does not add another source witness,
resolve the full historical judgment, establish empirical validity,
or make a forecast.

## Frozen endpoint and support definitions

- The only admitted event endpoints are `financial_favor` and
  `financial_adversity`, and they are scored independently. A supplied
  `out_of_domain` event is counted as excluded; the caller cannot substitute
  an unrelated event for a financial event. No outcome labels are inferred
  by the program. Real event assignment requires separately frozen,
  operationally specified endpoint definitions and independently coded
  evidence; this pilot does not supply those definitions.
- Input is one exact, contiguous evaluated partition with a named
  calendar/source arm, a positive integer number of elapsed UTC days,
  and observation bins relative to the precise partition origin.
  The fractional-day integration does not move a year boundary to noon,
  treat the endpoints as inclusive, or conflate a time-zone day with
  an elapsed UTC day. Calendar arms must be evaluated separately.
- Event windows are triples (direction, integer starting bin, positive
  integer bin length). Whole-day bins retain fractional exposure,
  and distinct events are weighted equally. The supplied events are
  treated as distinct; overlapping event windows do not become
  independent statistical observations.
- A supplied financial quiet window is a half-open pair of fractional
  day coordinates. Quiet windows must be sorted, disjoint and
  nonoverlapping with supplied event windows. Quiet intervals refer
  to explicitly established quiet, not the complement of recorded
  turning points or the rest of the horizon.

## Unknown source/placement coverage is not absence

The adapter preserves three states from each directional historical
candidate: True (bounded exposure), False (no exposure in the admitted
subset), and None (unknown). It integrates separate unions of True
and None spans over each day. Values are proportions of elapsed time.

For an event, the lower bound is the fraction known exposed, the upper
bound adds the unknown fraction, and coverage is one minus the unknown
fraction. These are bounds on **the particular bounded directional
condition**, not the complete source, the probability of an event or
the financial effect. Excluded textual tokens and the other scope
limits remain excluded even when the coverage is 100%.

Circular shifts apply jointly to that direction's event windows.
A shifted arrangement is retained only if **every** matching event
window is fully known; any bin with nonzero unknown duration disqualifies
that arrangement. Shift zero is the observed alignment and is included
when eligible, consistent with the existing fractional-day scorer.
If observed support is partial, or fewer than two supported shifts
exist, the direction abstains from rank. A missing endpoint yields
no score. A constant supported score remains unrankable with no z
or exceedance. For complete support, the diagnostic matches the
existing common-shift engine; when support varies it reports the
number of qualifying shifts, mean, excess and standardized diagnostic
only on the complete-support subset. This conditioning may change the
eligible shift set between directions, charts, and source arms:
those numbers are not interchangeable across different supports.

Quiet-window output reports known-active duration/fraction, unknown
duration, a possible-active upper fraction, and the observed count
and annualised rate of known-active clipped episodes. This is burden
conditioned on the supplied quiet intervals only, not lifetime false
positive rate. No combined polarity score, candidate selection, or
calibrated p-value is calculated. Even a completely supported diagnostic
remains a descriptive comparison of timing/exposure; circular shifts
do not establish exchangeability.

## Runnable synthetic checks

`test_ziwei_quanshu_financial_exposure.py` constructs an invented
six-day compressed sequence of six consecutive annual source branch
states, preserving their literal financial encounter outcomes, with
a fractional transition. The compressed branch chronology is strictly
an arithmetic test fixture, not an admissible historical calendar.

With invented favorable event in bin 0, adverse event in bin 5, and
confirmed synthetic quiet interval [1,3), the favorable candidate has
four complete-support shifts out of six; its observed exposure is 1,
mean 0.75 and excess 0.25. In the quiet interval, one of two days is
known exposed and one unknown: lower 0.5, upper 1.0. The adverse
candidate has six supported shifts, observed exposure 1 and mean 1/3,
and no known-active quiet days. Both directions remain independent.
Moving the favorable event to partially unknown bin 1 produces
coverage 0.5, lower bound 0.5, upper bound 1, **no standardized
score**. Two jointly shifted favorable events in bins 0 and 3 have
two supported shifts with identical exposure, so no rank is emitted.

An additional test invokes the existing exact calendar partitioner
with an invented chart for a four-day window across the 2020 Lunar
New Year. Under the specified Beijing calendar arm, at the relevant
boundary UTC 16:00, an invented favorable event-day contains 20/24
exposed hours; the entire window contains 68/96 exposed hours.
The test verifies the fractional result without claiming the invented
event ever occurred.

Public code and eight tests are entirely synthetic. A meaningful
private experiment would still require a preregistered financial
endpoint taxonomy, independently coded adequate outcome and quiet
windows, fixed clock/calendar/source alternatives, comparable support,
whole-search correction, and independent validation. No private
records were opened.
