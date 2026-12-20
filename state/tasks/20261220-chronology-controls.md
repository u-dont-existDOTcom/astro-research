# Chance comparisons and the importance of recorded dates

20 December 2026. This [extension of the timing research](20261220-twilight-and-mansions.md)
adds controls for interpreting existing rules. The roster remains at 2,930
configurations. No rule is added or retuned by this review.

## How to reproduce the controls

Read [the calculation notes](../../docs/timing-tests/chronology-controls-20261220.md).
The [implementation](../../tools/timing_tests/chronology_controls.py) adds conditional
counts, matched calendar groups, whole-chronology shifts, linked event weights,
deletion bounds and a separate importance comparison. The [tests](../../tests/test_chronology_controls.py)
use invented data. Run `python3 -m unittest discover -s tests -p test_chronology_controls.py -v`.

Compare one fixed rule, a search of its family, the roster available when the
rule first appeared, and later extensions separately. Rerank all candidates
on the same offsets within each comparison and count ties. A broad statement
of agreement supplies no individual dates. It cannot support a numerical
success rate. Do not multiply uncalibrated probabilities. Missing importance
ratings supply no support for deleting dates. Separate interval coverage,
single-day hits and event descriptions.

## Checkpoint

At `949071d` the nine new tests and all 1,223 repository tests passed.
The local audit reported zero errors and four inherited warnings. There is no
declared license and local checks do not verify hosted branch rules, secret
scanning or push protection. Compared with `4ac9d69`, the scope is limited
to generic methods, invented tests and documentation. Relative links, private
data, credentials and whitespace were checked. No evidence from individual
histories belongs in the public tree or CI.

[Draft PR 56](https://github.com/u-dont-existDOTcom/astro-research/pull/56)
remains a child of [draft PR 54](https://github.com/u-dont-existDOTcom/astro-research/pull/54).
Both are open. No merge was performed.

Resume here. For a newly supplied account, preserve the original wording,
which forecasts were seen before reporting, the dates explicitly identified
as ordinary, date uncertainty and any contrary observations. Score the fixed
calendar first. Use the separate importance comparison only when both levels
are identified. Preserve the initial analysis for comparison.
