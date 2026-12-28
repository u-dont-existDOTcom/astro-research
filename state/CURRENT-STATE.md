# Public astrology research checkpoint

## Goal

Maintain a broad, source-qualified, reproducible library of astrology and Human Design methods. Preserve materially different historical readings; implement only explicit rules; use synthetic tests for public code; and distinguish discovery, selection adjustment and independent validation.

## Authority / baseline

- Active public repository: `u-dont-existDOTcom/astro-research`.
- The former `humandesign` repository is archived and is not an active destination.
- Personal birth records, private interviews, event histories, response codings, individual rankings and private forecast outputs remain outside public Git.
- Public artifacts are limited to source-derived research, generic methods/code and synthetic tests.

## Current checkpoint

- The public main branch contains generic timing controls, source/method documentation and synthetic tests.
- PR #52 is a draft containing blank interview instruments and a person-specific model-selection protocol; it contains no participant answers.
- PR #54 is a draft for expanded timing-method source coverage; its detailed source-collation work remains on that branch until reviewed and merged.
- No personal event scoring or personal lifespan calculation is part of the public main branch.

## Completed

- Interval-aware timing controls, common circular-shift nulls, chart-decoy aggregation and alert-episode definitions were merged in PR #53.
- Public AstroHD source and method documentation is separated from participant-derived behavioral results.
- Mastro public-source method notes distinguish published descriptions from private software demonstrations and person-specific results.
- Public completion-scope checks distinguish finite source calculations from complete historical algorithms and independent human validation.

## Blockers / unresolved

- A source transcription or finite astronomical scan is not a complete historical algorithm.
- Synthetic tests do not establish that an astrological method predicts human outcomes.
- No independent blinded human predictive validation is certified by this public repository checkpoint.

## Remaining

- Review and merge the expanded timing-method source work only after the rewritten PR #54 head passes hosted checks.
- Continue the separate PR #52 interview-instrument review; do not use the draft instrument for confirmatory recruitment before independent review and cognitive pretesting.

## Evidence / artifacts

- [Timing controls](../docs/timing-tests/range-controls.md)
- [Timing-method overview](../docs/timing-tests/README.md)
- [AstroHD source research](../docs/astrohd/README.md)
- [Mastro public-source methods](../docs/mastro/README.md)
- [Completion-claim audit](COMPLETION-CLAIM-AUDIT-20261122.md)

## Parallel methodological investigation (draft)

- [Researcher expectancy and blinded outcomes](../docs/researcher-expectancy-and-blinded-outcomes-20261228.md): bounded source scan and proposed separately controlled experiment; public data sources identified; raw data reanalysis and new experiments not completed. This does not alter the existing astrology validation criteria.

## Next safe action

Continue public source collation and synthetic implementation tests on the active task branch. Keep private person-level evidence outside this repository and do not score private event histories during source review.
