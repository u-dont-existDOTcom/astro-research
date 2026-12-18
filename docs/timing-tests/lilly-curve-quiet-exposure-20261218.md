# Normalized directional curve: event and confirmed quiet exposure

This source-neutral sensitivity helper is separate from any claim about the
historically intended interpretation or predictive validity of primary
directions. It accepts a finite daily activation curve on [0,1], as supplied
by the fixed declared-contact denominator in the
[geometry × key experiment](lilly-geometry-key-experiment-20261218.md).

## Exposure estimands

Let A(d) be activation in daily bin d. The event score preserves the
existing equal-event weighting (each event contributes the mean A over its
inclusive event window). Also report the event-union day-weighted mean,
counting each date once when distinct event windows overlap.

Confirmed quiet exposure is the sum A(d) over confirmed quiet dates, in
activation-day equivalents, divided by the total confirmed quiet duration.
This produces a proportional burden in [0,1], including quiet days of low or
zero activation. It is not a probability of an event or a false-alert rate.
The equal-quiet-window mean is a separate sensitivity, not a replacement for
the duration-weighted quiet burden. Three explicitly named contrasts keep
the estimands separate:

- equal-event-window mean minus confirmed quiet day mean;
- equal-event-window mean minus equal-quiet-window mean;
- event-union day mean minus confirmed quiet day mean.

No quiet contrast is returned without explicitly confirmed quiet ranges
(null, **not zero**). The dated-record adapter reuses the existing
`validate_quiet_windows` owner-confirmation and source-note requirements.
The lower-level coordinate API assumes that validation has already happened.
Event ranges use (start, length); quiet and explicit uncertain ranges use
inclusive (start, end). Quiet and uncertain ranges must be individually
disjoint; event/quiet/uncertain categories must be mutually disjoint. No
event absence is inferred from unreported dates. Explicit uncertain and
otherwise unrecorded dates remain separate duration and activation summaries,
never substituted into confirmed quiet.

## Fixed quantile sensitivity

Reuse `intervals.alert_episodes` and `quiet_alert_metrics` at the already
declared default 95th and 99th full-curve percentiles. Tied values at a
threshold are retained; report realized rather than nominal alert-day
fraction, episode burden, event-window hit fraction, fractional event
window occupancy, event union-day occupancy, and only confirmed quiet alert
metrics. A global episode can overlap an event and a quiet interval: the
portion in the quiet interval is still a counted quiet alert. Unknown or
unrecorded alert days are counted separately and not called false alerts.
A flat curve has zero quantile alerts, but its continuous exposure remains
its actual constant activation. Different models may tie differently at the
same quantile; this occupancy diagnostic does not equalize realized burden.
No score-based threshold tuning, significance claim, p-value, or forecast
performance inference is made.

## Synthetic check

Ten invented daily bins with curve [1,1,0,1,0,.5,.5,.5,1,0], event
windows [0,0] and [1,3], quiet windows [4,4] and [5,7], and uncertain bin
[8,8] give event equal-window exposure 5/6, event-union day mean 3/4,
confirmed quiet day mean 3/8, quiet-window mean 1/4, quiet activation-day
equivalents 1.5, explicit uncertain duration one, and unrecorded duration
one. Event-union minus quiet day mean is 3/8. No date in the unrecorded or
uncertain classes contributes to the quiet denominator.

An independent synthetic alert fixture confirms that a run spanning an
event and the following quiet interval retains its two quiet alert days;
unknown-bin alerts are recorded separately. Six tests cover both
estimands, overlap and bounds validation, confirmation rules, missing
quiet abstention, ties and constant curves. No private records or
empirical case scores were used or published in this implementation.

Code: [curve exposure and quiet burden](../../tools/timing_tests/lilly_curve_quiet_exposure.py);
[synthetic tests](../../tests/test_lilly_curve_quiet_exposure.py).

## Fixed 60-arm quiet sensitivity runner

[Runner](../../tools/timing_tests/run_lilly_curve_quiet_exposure.py)
uses the exact earlier geometry/key roster, full contact denominators,
event windows and fixed decoy seed (16 invented smoke or 300 authorized
external decoys). It requires explicitly confirmed quiet intervals in
the input. The fixed primary descriptive statistic is the equal-event-
window activation mean minus duration-weighted confirmed quiet mean.
The max over source-complete arms compares the same full search per
chart; per-arm partial coverage remains separate. Reference-only
95th/99th quantile occupancy and unknown/quiet breakdown are secondary
diagnostics; no score-based threshold selection. No temporal-shift
calibration or independent validation claimed for this contrast.

The invented smoke had no confirmed quiet windows and therefore
correctly produced zero rankable contrast arms among 60. Missing
quiet is abstention, not a zero comparator. External inputs/outputs
stay outside public Git.
