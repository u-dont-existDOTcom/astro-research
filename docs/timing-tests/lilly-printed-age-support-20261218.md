# Printed-age support and partial-identification experiment

This is a numerical discovery extension, not a reconstruction of Lilly's
full historical procedure or independent validation. On the independently
named strict classical angular 28-contact roster from the
[geometry × key experiment](lilly-geometry-key-experiment-20261218.md),
cross the [seven explicit age realizations](lilly-nominal-date-realization-20261218.md)
with two minute quantizations: floor, and nearest half-up. The decimal
rendering of the computed degree arc is converted to a rational first.
An arc near 360° that rounds to 21600′ stays an elapsed angle of 360°,
not an age-zero conjunction. The selection of this particular geometry
was made after discovery; this is not a fresh confirmatory experiment.

## Two different support questions

For each chart, retain the identity of every original contact. The
literal table is unavailable beyond 90°59′ and where normalized minute
39′ is required. For example, 90°59′30″ is known when floored but
outside the table rounded half-up; 0°38′30″ can meet the unresolved row.
No source interpolation, continuous-rate substitution, horizon-based
eligibility or score-based exclusion. If strict geometry is unavailable,
the chart abstains; missing geometry is not an unavailable age.

1. The **matched** panel compares all 14 realizations on the same
   intersection of contacts readable under both quantization rules within
   each chart. All sums are divided by the original 28 contact slots,
   not the surviving subset. Zero common contacts abstain. Different charts
   generally have different identities and counts of common contacts, so
   the known-only maximum is a descriptive partial contribution, not
   a fair full-chart score or a separate confirmatory test.
2. The **full-roster** panel computes exact contributions for all eight
   analytic arms (Ptolemy three clocks plus constant Naibod × two
   quantizations). For each printed arm, include its own readable slots,
   even if some fail the other rounding arm, and retain a conservative
   interval for its full-roster contrast. Known dates outside the fixed
   Gaussian evaluation horizon are genuinely zero activation, whereas an
   unknown date is not zero. Prior unquantized Ptolemy is an external
   exact comparator, not selected among the new arms.

Use the same Gaussian width 45 days, margin 200 days, event-window
weights and deterministic shifts as the earlier experiment. For each
daily bin let w be the average equal-event-window weight and v the
average of w over the shared circular shifts. For a per-contact
activation curve g in [0,1], its raw excess is the dot product of
g with w-v; this equals observed minus average shifted exposure. For
unknown contacts that excess lies within ±TV, where TV is the sum of
the positive parts of w-v (half the L1 distance between the two
probability weight vectors). With K known among N=28 and known excess
already divided by N, the full-roster bound is known excess ±
(N−K)/N × TV, clipped to [−TV,+TV]. This uses only elementary
bounded-weight arithmetic, no assumptions about missing direction dates.
It can be much wider than feasible Gaussian outcomes; it is deliberately
conservative, not a confidence interval.

For the full 14-arm search, use the max of individual lower bounds and
max of upper bounds. A decoy is definitely at least the reference only
if its lower bound is at least the reference upper bound; it is possibly
at least the reference if its upper bound is at least the reference
lower bound (numerical tie tolerance 1e-12). Geometry-abstaining charts
are counted but cannot enter these comparisons. The 8 complete
analytic arms get their own exact full-roster maximum and the prior
exact control is reported separately. No invented unknown score, p-value,
or full-chart inference from the matched partial panel.

## Invented smoke

With the previously used invented example file and 16 generated decoys,
the exact unquantized control matched the previous score to
2.14e-16 maximum absolute difference. Common readable reference contacts:
8/28; decoy counts ranged 4–8. The 14-arm full-roster maximum for the
reference was bounded approximately by −6.77e-9 and 0.71174. Zero of 16
decoys definitely matched/exceeded it, all 16 possibly did. The analytic
8-arm rectangle had 14/16 decoy maxima at least as high, as did the
unquantized control and the matched known-only panel. These are synthetic
checks, not real fit evidence.

```sh
ASTRO_EPHE=/path/to/ephe python -m tools.timing_tests.run_lilly_printed_age_support \
  --smoke --output /tmp/printed-age-smoke.json
```

The alternative authorized external input mode fixes 300 decoys and the
same prior shift seeds and event window selection, requiring a new
output outside the public repository. The full output preserves support
status, minutes, masks, per-arm bounds and reference/decoy comparisons.
Private outcomes and records must not be published here.

Code: [matched support](../../tools/timing_tests/lilly_printed_age_support.py),
[runner](../../tools/timing_tests/run_lilly_printed_age_support.py),
[six synthetic tests](../../tests/test_lilly_printed_age_support.py).
