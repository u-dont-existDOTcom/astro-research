# Crossed direction geometry and time-key discovery experiment

This is a frozen modern timing-only experiment. It reuses the [source-qualified
position-circle calculations](lilly-position-circle-20261218.md) and
[six-key comparison](lilly-key-comparison-20261218.md), not a reconstruction
of the complete 1647 judgement procedure or an empirically validated forecast.
Lilly's printed Sun, Moon and Fortune pole tables motivate a bounded
nonangular roster; the seven classical bodies and only their conjunctions
are selected as a declared modern comparison hypothesis. No claim that
these were the complete or exact historical contacts. The calculation
uses the engine's existing Fortune point projected on the ecliptic.

## Frozen design

Ten geometry arms crossed with the same six clocks:

| Geometry | Fixed contact count | Distinction |
|---|---:|---|
| Legacy angular ten-body direct | 40 | Old RA/OA/OD, including its explicit clipping behavior and three modern outer bodies |
| Strict classical angular direct | 28 | Seven classical bodies × four angles; refuse nonexistent/tangent horizon crossings |
| Nonangular equatorial, body, forward | 19 | RA comparison; actual body latitude |
| Nonangular equatorial, body, converse | 19 | Reverse subtraction |
| Nonangular equatorial, zero latitude, forward | 19 | Promittor projected onto ecliptic |
| Nonangular equatorial, zero latitude, converse | 19 | Reverse subtraction |
| Nonangular Regiomontanus, body, forward | 19 | Derived common significator pole |
| Nonangular Regiomontanus, body, converse | 19 | Reverse subtraction |
| Nonangular Regiomontanus, zero latitude, forward | 19 | Promittor projected onto ecliptic |
| Nonangular Regiomontanus, zero latitude, converse | 19 | Reverse subtraction |

Nonangular roster: Sun and Moon each directed to the other six classical
bodies, plus Fortune to all seven. Self bodily conjunctions excluded.
Fortune and the actual Sun/Moon significator coordinates stay fixed across
the eight nonangular arms. Equatorial means a common zero pole;
Regiomontanus uses the same derived significator pole for both actors.
The forward/converse pairs are modular complementary arcs; reversal
does not establish independent predictions. Geometry and time-key
variants overlap, so the 60 columns are neither 60 independent
statistical tests nor a complete historical atlas.

The prior key runner's 365.24219 elapsed days per nominal year, Gaussian
45-day width and 200-day horizon margin remain fixed. Legacy angular
arcs and both original clock activations are checked against the old
function, with clipping counted, not silently repaired. A strict geometry
arm with an invalid pair is identified as unavailable for that chart;
unknown historical clock cells are separate. A valid arc outside the
horizon gives no activation, not missing data. Preserve fixed denominator
19, 28 or 40 even when few contacts reach the horizon. This average per
declared contact holds maximum activation scale constant; it does not
guarantee equal variability, predictive meaning, or exposure burden.
Angular roster changes additionally change actors/contact types, so do
not attribute their differences to geometry alone. The eight nonangular
arms isolate pole, latitude and direction on exactly the same roster.

The discovery statistic is equal-weight event-window mean activation
minus mean common-shift activation in normalized contact units. The
source-complete rectangular search maximum uses every arm available
for every chart. Flat curves contribute zero raw contrast and no z.
Standardized comparison separately requires finite nondegenerate
variance for every chart. Per-arm conditional counts retain partial
printed-key and geometry arms without treating heterogeneous decoy
subsets as a common search. Save all 60 cells and per-geometry contact
counts for every chart, preserving the reference shared-shift vectors.
The unchanged source-complete geometry-specific maxima are reported
alongside the global maximum, never as independent confirmatory tests.
Neither test establishes an exchangeability-calibrated p-value. No
event-domain inference, directional outcome rules or independent transfer
test is incorporated. Separate calendar realization and other source
rosters remain research tasks.

## Reproduction

```sh
ASTRO_EPHE=/path/to/ephe python -m tools.timing_tests.run_lilly_geometry_key_experiment \
  --smoke --output /tmp/geometry-smoke.json
```

The smoke mode fixes the repository's explicitly invented example
person, 16 generated birth alternatives and 1,024 unique nonzero
common shifts (same frozen seeds as the prior clock runner), not real
outcomes. It executed 17 × 60 = 1,020 cells: all source-complete, 398
constant and no common rankable standardized arm. Both original angular
activation curves had maximum absolute difference 0.0. The raw-excess
search maximum was met/exceeded by 13 of 16 hypothetical decoys and
933/1,024 shared temporal shifts. This is a synthetic integration check.

The `--person` mode requires an authorized input and brand-new output
outside the public repository, fixes 300 birth alternatives, and uses
the same seeds/shift count and date-window rule as the prior six-key
runner. It streams chart cells instead of retaining a full time-series
matrix. The example mode cannot read an arbitrary person file. Keep all
private results external. An empirical discovery run on previously
examined events is not independent validation.

Implementation: [geometry/key experiment](../../tools/timing_tests/lilly_geometry_key_experiment.py),
[runner](../../tools/timing_tests/run_lilly_geometry_key_experiment.py),
[unit tests](../../tests/test_lilly_geometry_key_experiment.py).
