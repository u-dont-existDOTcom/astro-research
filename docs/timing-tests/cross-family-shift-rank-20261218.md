# Common-shift empirical rank across method families (18 December 2026)

An event-window activation mean on an arbitrary curve scale is not directly
comparable with an activation mean from another tradition. This diagnostic
uses the same set of date shifts and an empirical strict lower-tail rank
within each chart and curve, not raw magnitude or a Gaussian z score.

For each curve form its equal-event-window activation means at the observed
alignment and 1,024 shared distinct nonzero circular shifts. For every member
of this joint set, compute the fraction of all members strictly lower than it
(at floating-point tolerance). The observed rank and all shifted ranks are
computed symmetrically. Constant/flat alignments are zero, not high ranks;
missing source support is unavailable, not zero. Positive affine rescaling
preserves rank apart from numerical precision. Near-constant signals may
be treated conservatively as ties.

Within a declared group, use only arms source-complete across the reference
and all decoys for a common search maximum. Each decoy gets its own maximum
over the same retained arms; each shifted alignment of the reference chart
gets the maximum over its own jointly shifted ranks. Report the realized
exceedance fractions and conditional single-arm counts. This does not assume
the source shifts or decoy births are exchangeable with the observed data;
it is not a calibrated p-value. Ranks discard magnitude and can saturate
when many candidates are searched. Correlated or duplicated arms (including
the legacy direction controls) do not represent independent evidence. See
[selection adjustment and shift-null validity](selection-adjustment-and-shift-null-validity-20261209.md).

The runner joins all 90 legacy columns and 60 newer direction-geometry/key
arms: 79 legacy astrological columns, three birth-date controls, and eight
sky/calendar controls. Both control groups are kept separate from the
139-arm combined astrological maximum.
Partial printed-age intervals and source-specific Zi Wei domain endpoint
rules are not promoted to scalar generic timing curves. This is still not an
exhaustive method registry. Use the separate confirmed-quiet exposure
diagnostic for whether alert timing discriminates event and quiet periods.

```bash
ASTRO_EPHE=/path/to/ephe OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
python -m tools.timing_tests.run_cross_family_shift_rank --smoke \
  --output /tmp/invented-cross-family-rank.json
```

Authorized inputs require --person and an external nonexisting output path.
The full protocol fixes 300 alternative birth moments and the same seeds as
the previous geometry/key discovery; smoke uses only two invented alternatives.
No personal data or realized private score belongs in this public repository.

Invented smoke: three chart rows, 150 arms each, 386 ranked and 64 constant
curves; all 150 source-complete. Legacy angular Ptolemy and Naibod ranks
match their duplicate crossed reference curves in this fixture.
