# Interval-aware chart-specificity and alert controls

The original timing benchmark uses exact-day event indexes. That is suitable for a date remembered to the day, but it discards information when an event is known only to have unfolded over a range. These controls accept inclusive start/end windows and preserve that uncertainty.

## Shared interval scoring

tools/timing_tests/intervals.py provides the common scoring rules.

1. Each event is represented by an inclusive start and end date. A one-day event is simply a range whose start and end are the same.
2. The daily activation is averaged within each event window.
3. Event-window means are averaged with equal weight per event. A long process does not automatically count more than a short event merely because its date range is wider.
4. The null moves every event window by the same circular offset. This preserves each window's width and the relative spacing/clustering among events.
5. The standardized score and raw shifted-window p-value are computed from that common null distribution.

A range must fall wholly inside the daily table. Reversed or out-of-table ranges fail closed.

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

Comparing the best-of-82 statistic with each decoy's best-of-82 statistic accounts for the advantage gained by searching many methods. A reference chart that does not beat the decoys has no demonstrated chart-specific advantage in this test. Even a result that beats the decoys remains retrospective and requires independent validation.

The script writes only to the output path supplied by the caller. Private person files and per-person output must remain in private storage; do not add them to this repository, its fixtures or CI artifacts.

## Alert burden and quiet-period false alarms: range_alerts.py

A method can appear to match known events while flagging a large fraction of ordinary life. range_alerts.py therefore computes alert episodes for all 90 columns, including the eight sky-only/calendar controls.

Two thresholds are fixed in the code before looking at any person's event outcomes: the 95th and 99th percentiles of each method's own daily activation curve. Days tied at the threshold remain flagged, and the realized fraction of alert days is reported. A constant activation curve produces no alerts. Consecutive flagged days form one episode.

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
