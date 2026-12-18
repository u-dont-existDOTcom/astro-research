# Sudarshana topical exposure: explicit experimental comparison

The source bridge in [Sudarshana entry astronomy](bphs-sudarshana-entry-bridge-20261209.md) combines BPHS 11.2–13 house subjects with the competing placement readings of 74.24–25. These are thematic predicates, not forecasts of particular events. See [Chapter 11](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-11/) and [Chapter 74](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-74/).

The generic [vectorized adapter](../../tools/timing_tests/bphs_sudarshana_topic_scoring.py) evaluates three separate Boolean masks per entry, active sign and predeclared neutral topic:

- **Occupancy:** at least one of the nine supplied planets/nodes in a topic house. A permissive comparison diagnostic, not an additional source prediction.
- **Unsigned flag:** the union of explicit positive and adverse placement flags from the selected Chapter 74 reading.
- **Directional flag:** positive or adverse flag, according to a separately declared event-type polarity. This is a modeling convention, not the source asserting an exact event or a person's subjective experience.

No majority threshold, mixed net score, strength, lordship, aspects, varga override or individual risk estimate is added by this adapter. The full doctrine and short-period interpretation remain open. Contradictory flags may coexist. A caller must report unsupported event types, fixed denominators and the exact topical mapping separately from the astrological source.

There are three experimental ring aggregations: Lagna-only, any admitted ring, and all admitted rings. The source's Lagna-only applicability gate is preserved. A single event topic must satisfy its predicate in the relevant ring(s); different subjects are not pooled into a fabricated joint match. These aggregation variants are not represented as settled classical instructions.

The annual/monthly active-sign arrays reproduce the period calculator, including the parent-sign, natal-ring and natal-lord placement origins for monthly periods; annual start policies are arithmetically equivalent. The projection clock remains external to this array calculation. Tests compare every active sign, both source readings, both nature policies, both Mercury policies, and all ring modes against the scalar adapter and period engine. See [tests](../../tests/test_bphs_sudarshana_topic_scoring.py).

Retrospective scoring uses the existing common circular-shift and fractional-day overlap framework. Report absolute overlap, excess over background and standardized score separately. Quiet-period union exposure and candidate-grid comparability must remain visible. No chart or person-level data or results belong in this public repository.
