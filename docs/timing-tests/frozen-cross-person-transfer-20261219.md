# Frozen-subset cross-person timing transfer

The existing [cross-family comparison](cross-family-shift-rank-20261218.md) calculates 90 legacy curves and 60 direction geometry/key curves. A selected subset discovered on one person's records can be transferred unchanged to another person's records, without rerunning or selecting all 150 methods on the target.

This is a **fixed-subset retrospective transfer**, not automatically independent validation. A target may have participated in earlier research, and prior work can influence the discovery library. Record whether its outcomes were ever used in choice of methods, thresholds, window definitions or chart assumptions. Only untouched evidence can support an independent confirmatory claim. Never use this transfer to revise the selected subset and count the resulting fit as confirmation.

The [runner](../../tools/timing_tests/run_frozen_transfer_rank.py) accepts a new external manifest containing only `selected_astrology`, a list of distinct exact prefixed candidate IDs from the existing registry. It rejects controls in the selected group, unknown labels and duplicates. All eleven earlier controls are always retained, separated into birth-date and sky/calendar groups. No numerical curve rescaling beyond the existing symmetric within-curve shift rank, no parameter adjustment, and no outcome-dependent model removal. The record retains reference and decoy ranks, statuses, original grouping and hashes for both input and manifest.

Run against an authorized external person file. Freeze both file digests, subset, input chronology, scope and interpretation *before* execution. The full run uses the same fixed 300 alternative birth moments and up to 1,024 distinct nonzero shared circular shifts as the earlier comparison (same seed, horizon-specific indices). Each event window has equal weight. Results are private, no result is written inside the public repository. The target's dates remain where they are for every alternative chart; the decoys are not people or a sample from a worldwide birth population. No replacement of unknown exposure by zero, no inference beyond the retained support.

Example for an invented smoke fixture; use an external manifest with a declared subset of generic exact IDs and a new external output path:

```bash
python -m tools.timing_tests.run_frozen_transfer_rank --smoke \
  --manifest /tmp/invented-transfer-manifest.json \
  --output /tmp/invented-transfer-output.json
```

The primary comparison is the common-source maximum across the selected subset; compare the target's maximum with alternative-chart maxima under exactly the same roster. Report per-arm counts as diagnostics, together with the two separate control groups and missing-source coverage. A rank of zero for a flat curve does not mean missing; ties are not unique winners. Neither the rank nor exceedance count is a calibrated p-value, and winning one decoy set does not demonstrate a unique birth date among all dates. With no confirmed quiet evidence, do not infer false-positive rates.

Implementation tests use invented registry IDs. Full smoke parity checks the selected columns and all controls against the unmodified 150-column runner on the same invented fixture.
