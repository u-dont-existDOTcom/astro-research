# Public astrology research checkpoint

## Goal

Maintain a broad, source-qualified, reproducible library of astrology and Human Design methods. Preserve materially different historical readings; implement only explicit rules; use synthetic tests for public code; and distinguish discovery, selection adjustment and independent validation.

## Canonical repository

- Active public repository: `u-dont-existDOTcom/astro-research`.
- The former `humandesign` repository is archived.
- Personal birth records, private interviews, event histories, response codings, individual rankings and private forecast outputs remain outside public Git.

## Current status

- The public main branch contains generic timing controls, source/method documentation and synthetic tests.
- PR #52 is a draft containing a chart-blind interview instrument and person-specific model-selection protocol. It contains blank instruments only, not completed participant answers or private evidence.
- PR #54 is the active draft for expanded timing-method source coverage. Its detailed source-collation work remains on that branch until reviewed and merged.
- No private event scoring or personal lifespan calculation is part of the public main branch.

## Completed

- Interval-aware timing controls, common circular-shift nulls, chart-decoy aggregation and alert-episode definitions were merged in PR #53.
- Public AstroHD source and method documentation is separated from participant-derived behavioral results.
- Mastro public-source method notes distinguish published descriptions from private software demonstrations and person-specific results.
- Public completion-scope checks distinguish finite source calculations from complete historical algorithms and independent human validation.

## Remaining

- Continue the source-defined timing-method coverage in PR #54.
- Resolve remaining source and translation variants before implementing disputed rules.
- Keep the full candidate universe and selection process explicit when comparing many methods.
- Validate any selected rule on independent people or unused outcomes in the private research environment, without publishing the underlying personal records.

## Blockers / uncertainty

- A source transcription or finite astronomical scan is not a complete historical algorithm.
- Synthetic tests do not establish that an astrological method predicts human outcomes.
- No independent blinded human predictive validation is certified by this public repository checkpoint.

## Evidence / artifacts

- [Timing controls](../docs/timing-tests/range-controls.md)
- [Timing-method overview](../docs/timing-tests/README.md)
- [AstroHD source research](../docs/astrohd/README.md)
- [Mastro public-source methods](../docs/mastro/README.md)
- [Completion-claim audit](COMPLETION-CLAIM-AUDIT-20261122.md)

## Next safe action

Continue public source collation and synthetic implementation tests. Keep private person-level evidence outside this repository and do not score private event histories during source review.
