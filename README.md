# astro-research


## Active public home for all astrology and Human Design research

**Canonical repository: `u-dont-existDOTcom/astro-research`.** The older private
`humandesign` repository has been superseded and must not receive new work.
The generic, source-safe AstroHD comparison methods, audit code, tests and
migration inventory are now under [AstroHD research recovery](docs/astrohd/README.md).
Its separate [Gemini onboarding](docs/astrohd/GEMINI_ONBOARDING.md) tells
connected assistants to read this repository, not stale private branches.

Before committing any AstroHD work, run
`python3 scripts/verify_active_astrology_repository.py --root .`. This rejects
the old repository as an active destination, even if a historical handoff
still points to it. Original personal source records are **not public**.


The public side of an astrology research project: calculation code, method notes and source audits that contain no personal data.

## Current scope

The public repository contains source-audited astrology methods, generic calculation code, synthetic tests and analyses reproducible from public sources. Person-specific chart records, interviews, event histories, private Mastro cohort analyses, individual rankings and forecast outputs are kept in the private research repository and are not reproduced here.

The active timing-method work is source collation and implementation, not scoring private event histories. See [the timing-method coverage report](docs/timing-tests/source-method-coverage-20261206.md) and [the current research checkpoint](state/CURRENT-STATE.md).

## What belongs here

- Calculation engines and their tests, built on the Swiss Ephemeris: Western, Hellenistic, Jyotish, Human Design, BaZi, numerology and the Maya day-count.
- Method documents: how a reading is built, how agreement between systems is counted, how predictions are sealed and scored.
- Audits of public-domain sources.
- Test designs and results that identify nobody.

## What does not

- Anyone's birth details, interview answers, readings or correspondence.
- Extracts from books that are still in copyright.
- Keyword databases or other licensed content of commercial programs.

## Rules

- No personal data, ever. Test fixtures use public figures whose birth data is published, or invented data.
- Results are reported as they came out, including the ones at chance.
