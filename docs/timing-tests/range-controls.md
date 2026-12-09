# Interval-aware chart-specificity and alert controls

The original timing benchmark uses exact-day event indexes. That is suitable for a date remembered to the day, but it discards information when an event is known only to have unfolded over a range. These controls accept inclusive start/end windows and preserve that uncertainty.

## Shared interval scoring

tools/timing_tests/intervals.py provides the common scoring rules.

1. Each event is represented by an inclusive start and end date. A one-day event is simply a range whose start and end are the same.
2. The daily activation is averaged within each event window.
3. Event-window means are averaged with equal weight per event. A long process does not automatically count more than a short event merely because its date range is wider.
4. The null moves every event window by the same circular offset. This preserves each window's width and the relative spacing/clustering among events.
5. The score and empirical shifted-window exceedance fraction are computed from that common sensitivity distribution.

A range must fall wholly inside the daily table. Reversed or out-of-table ranges fail closed.

### Inference limit of common circular shifts

A common circular shift is useful because it preserves the event windows' widths and relative clustering. It does **not**, by itself, establish exchangeability, stationarity, or a valid randomization test. Circular wrapping also joins the end of the observation table to its beginning, which is not a natural property of a life chronology.

Therefore the shifted-window exceedance fraction must be described as an **empirical sensitivity fraction**, not a calibrated p-value, unless the relevant shift-invariance/stationarity assumptions have been independently justified. Adjacent shifts can produce highly overlapping surrogate configurations. Do not infer validity from the number of shifts or from a stable-looking histogram.

For a search over correlated candidate variants, use the same shift for every variant within each resample and calculate the maximum statistic across the joint null row. Independent shifts per variant destroy the dependence structure needed by a joint maximum. Even with a valid joint null, a single-step maximum test addresses the complete/global no-signal null; it does not automatically give strong family-wise error control under partial alternatives.

The exact truncated time-shift test of Yuan and Shou (2024) is a different procedure from ordinary circular shifting. Its finite-sample validity requires at least one of the two time series to be strictly stationary. A life-event process or a source-defined period-activation series must not be assumed stationary without a defensible argument. See [selection adjustment and shift-null validity](selection-adjustment-and-shift-null-validity-20261209.md).

## Chart-specificity: range_decoys.py

The existing decoys.py scores exact-day indexes. range_decoys.py applies the same chart-specificity design to interval-coded events.

- It uses the same location and sex as the reference chart.
- Decoy birth moments are sampled uniformly within 730.5 days on either side of the reference birth moment, with a random local-clock minute.
- The default is 300 decoy charts and a reproducible seed.
- Each chart is scored against the same inclusive event windows and the same 4,000 common circular shifts.
- The default run reports the nine core windows. An optional supplementary run adds the input's supplementary windows as a sensitivity analysis.
- The 82 chart-dependent methods are used. The eight sky-only/calendar controls do not vary with birth chart, so they cannot answer whether one chart is more specific than another.

The output compares the reference chart with the decoy distribution for:
- mean z across all chart-dependent methods;
- the best z among all 82 methods, compared with each decoy chart's own best z;
- the count of methods above z = 1.645;
- family means and per-method ranks.

Comparing the best-of-82 statistic with each decoy's best-of-82 statistic accounts for the advantage gained by searching many methods. This is a chart-specificity comparison, not a substitute for a valid event-time null. A reference chart that does not beat the decoys has no demonstrated chart-specific advantage in this test. Even a result that beats the decoys remains retrospective and requires independent validation.

The script writes only to the output path supplied by the caller. Private person files and per-person output must remain in private storage; do not add them to this repository, its fixtures or CI artifacts.

## Alert burden and quiet-period false alarms: range_alerts.py

A method can appear to match known events while flagging a large fraction of ordinary life. range_alerts.py therefore computes alert episodes for all 90 columns, including the eight sky-only/calendar controls.

Two thresholds are fixed in the code before looking at any person's event outcomes: the 95th and 99th percentiles of each method's own daily activation curve. Days tied at the threshold remain flagged, and the realized fraction of alert days is reported. A constant activation curve produces no alerts. Consecutive flagged days form one episode.

These percentile thresholds are intended for graded daily activation curves. A source-defined Dasha clause is different: it is active over a specific period interval. For such period-based candidates, use direct interval membership and report active exposure, episode count/duration and quiet-period overlap. Do not apply a percentile threshold to a binary period indicator; ties can make the resulting alert burden meaningless.

The output separates:
- alert days and their fraction of the full period;
- the number and duration of alert episodes;
- episodes that overlap a recorded event window;
- unmatched episodes outside recorded event windows;
- alerts inside explicitly confirmed quiet intervals, if supplied.

An unmatched episode is **not** automatically a false alarm. The event list may be incomplete. The script returns NOT_TESTED_NO_OWNER_CONFIRMED_QUIET_INTERVALS when no quiet intervals are supplied.

### Quiet-interval input

A future private person file may include a quiet_intervals array. Each entry must contain:
- start and end: inclusive ISO dates;
- status: owner_confirmed_quiet;
- confirmed_by: owner;
- source: a short note that the owner explicitly recalled the interval as relatively uneventful.

Quiet intervals must be within the calculation table, must not overlap any scored event window, and must not overlap each other. Missing confirmation, inferred quiet, an unreported period, or an interval overlapping a known event is rejected.

Only then are the following calculated: fraction of confirmed quiet intervals containing any alert, fraction of confirmed quiet days flagged, and alert episodes per confirmed quiet year. Alert runs are clipped to each quiet interval before counting false-alert episodes. A single global alert run that crosses an event and a separate quiet interval still counts as an alert run inside the quiet interval; it is also identified as a global run that overlaps a scored event. This prevents a long alert run or a method that flags every day from escaping the quiet-period burden. These are false-alert measures for the explicitly confirmed quiet exposure, not an estimate of the false-positive rate over the person's entire life.

No quiet intervals have been assumed or fabricated for any participant.

## Tests

tests/test_timing_interval_controls.py uses invented dates and activation arrays to test:
- exact-day and interval normalization;
- equal weighting by event rather than by number of days;
- shared circular shifts and preservation of interval widths;
- alert episode formation and constant-curve behavior;
- explicit quiet-period confirmation and overlap rejection;
- unique episode counting across disjoint quiet intervals;
- best-of-all-methods decoy comparison.

These tests contain no personal birth data or event records.
