# Six frozen clocks on common direction geometry

[Original keys and source table](lilly-primary-direction-keys-20261218.md)
describe conflicting historical rules. This pilot isolates the clock from
the geometry: it holds the legacy modern 40 direct planetary angle arcs,
365.24219 elapsed days per nominal year, Gaussian width 45 days and
200-day horizon margin fixed. It is a **timing-only** experiment, not
Lilly's complete event judgment or Regiomontanus geometry.

| Candidate | Rate in degrees per nominal year |
|---|---|
| Ptolemy modern clock | 1 |
| Naibod legacy clock | 0.98564733 |
| Naibod source constant | 3548 arcseconds |
| Maginus direct RA | apparent Sun RA advance over 24 elapsed UT hours, coordinates rounded half-up to whole arcseconds |
| Maginus p711 full | literal rate at natal solar longitude, floor to full arcminutes and apply p711 >30′ rule |
| Maginus p711 truncated | same literal lookup, omit rate's seconds |

Unresolved source cells abstain. No substitution, interpolation, or historical
local-clock reconstruction is implied. The p714 printed Naibod composition
and p712 conflicting remainder arithmetic are intentionally not added to
this continuous-rate family; their scope and time units need separate arms.
The existing legacy method registry and its results remain unchanged.
The separate [position-circle geometry](lilly-position-circle-20261218.md)
is not crossed with these clocks in this experiment. Legacy clipping in
circumpolar cases is not repaired by a clock comparison.

## Reproducible synthetic smoke test

Run from repository root with a local Swiss Ephemeris installation:

```sh
ASTRO_EPHE=/path/to/ephe python -m tools.timing_tests.lilly_key_comparison_demo
```

The fixture is the repository's explicitly invented person, not observed
events. With the deterministic 16 birth decoys and 5,432 nonzero common
shifts over 5,433 daily samples, the Ptolemy and legacy Naibod activation
curves agreed exactly with their old implementations (max absolute
difference 0.0). For each of the three constant-rate clock arms, 16/17
charts had nonconstant rankable curves. Direct RA had 14/17; both printed
Maginus arms had 13/17 rankable, three constant, and one unavailable.
Therefore no arm had a standardized score for every chart. Four arms were
source-complete (both printed Maginus arms excluded only from the common
rectangle), and eight of sixteen decoy maxima met/exceeded the reference
raw-excess maximum, counting ties. The reference common-shift maximum
exceedance was 0.23509. These numbers are synthetic plumbing checks,
not evidence of astrology's accuracy.

## Scoring and freeze

Equal-weight averages over inclusive uncertain event windows, identical
nonzero circular shifts for all candidates. Center and rescale before
prefix summation; flat curves and floating-point-degenerate shift variance
are explicitly unrankable as z-scores. A constant 0.3 curve was observed
to receive an artificial finite z under the old uncentered implementation;
the new independent scorer refuses this. Legacy consumers are not silently
changed. Raw mean activation excess over common shifted exposure remains
defined at zero for flat curves. On the **same 40-arc geometry and scale**,
report the full within-family maximum excess for each chart over the
source-complete arms, the reference maximum across shared shifts, and
the corresponding threshold count for decoys. This secondary statistic
has no variance normalization and may favor variable clocks; a constant
curve does not become evidence. The standardized complete-case
diagnostic remains separately labelled and may abstain entirely.
The archive-specific table-arm pairwise counts may have different decoy
subsets; they are not interchangeable rankings. Selection over the
wider multimethod library is not performed by this family comparison.
Neither shifts nor birth decoys are justified exchangeable null samples,
so their exceedance fractions are descriptive sensitivity, not p-values.

[Generic runner](../../tools/timing_tests/run_lilly_key_comparison.py)
freezes 300 synthetic decoy chart alternatives by the existing same-observer
±730.5 day plus random local-clock-minute convention, deterministic
decoy and shift seeds, up to 1,024 distinct nonzero shifts, input ranges or
events, fixed arms, and a new output outside the public repository.
The term "decoy" denotes an alternate birth chart, not another actual
person. Using this runner on already inspected observations is discovery
only; an independent frozen outcome sample and whole-search calibration
are still needed. No private inputs, outputs or scores are included here.
