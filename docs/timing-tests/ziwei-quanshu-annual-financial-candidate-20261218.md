# Quanshu annual financial-direction candidate (bounded, runnable)

**Status:** explicit interpretation suitable for later preregistration and comparison; not a frozen historical method or empirically validated prediction. No private evidence used.

## Source and scope

[Quanshu Vol. III](https://zh.wikisource.org/wiki/紫微斗數全書/卷三),
annual Tai Sui encounter lists at lines 328–458, as represented by the
`annual_tai_sui_star_list` records in
`tools/timing_tests/ziwei_classical_outcome_rules.json`. These twelve
separately headed lists are distinct from the preceding 24 combined
Tai Sui/minor-limit favorable/adverse temple-status groups. Their
own trigger is the annual branch and natal occupants of the target
palace; birth stem, minor limit and the unresolved Miao aggregation do
not appear as requirements in these separately headed lists. See the
[earlier binding audit](ziwei-quanshu-miao-and-group-binding-20261212.md).

This adapter deliberately narrows the domain to the explicitly financial
language of these source-list outcomes. The Ox favorable group speaks
of generic success, not explicitly finance, so that arm always abstains
on the financial domain, even if a listed star is encountered. The other
eleven favorable and twelve adverse lists express broad favorable or
adverse conditions for wealth. They are not a quantified gain/loss
forecast or a date-specific event claim.

The source lists contain both individually named stars and compound,
ambiguous or nonprincipal terms. Only **the fourteen explicitly named
principal-star lexemes with exact spellings** are eligible, mapped to
the names already calculated by `NatalCore`. No compound names are
expanded; ambiguous transcription such as the Rat favorable Lian Zhen-like
token is excluded rather than silently corrected. Some unadmitted
source tokens are also incompletely segmented in the existing registry;
that is another reason not to infer a whole-group negative condition
from the bounded subset.

The encounter semantics are a **named interpretation**, not a universal
source-established star-combination algorithm: one individual listed
principal star must occupy the annual Tai Sui branch, independently in
each source group. No requirement for all listed stars to occupy one
palace is invented. Nor is an individual encounter treated as proof
that the complete traditional judgment is satisfied. The wider source
discussion asks for additional configuration and limit context.

The only accepted witness is the named Wikisource Vol. III digital
transcription, not a critical edition. Nanyang/Shidian variants are
retained as metadata, not harmonized or silently substituted. The
Rabbit row even lists Tai Yin in both directions in this witness;
both exposures remain visible, without a net judgment. Source
qualifiers (including statements of reduced judgment or mitigation)
remain text metadata and never become numerical weights. No claim of
independent edition agreement is made.

## Running

`tools/timing_tests/ziwei_quanshu_annual_financial_candidate.py`:

- `evaluate_annual_financial_candidate` takes explicit witness
  `quanshu_volume_3`, hypothesis
  `individual_principal_star_same_palace_encounter`, branch 0–11
  or unknown, and supplied natal placements. An eligible arm yields
  True when a mapped source star occupies the target, None when
  unknown placements prevent the bounded comparison or finance is
  not explicit, and False only when the admitted subset has no
  known encounter and no missing placements. False is **not** source
  testimony of no financial event. Excluded tokens and source locators
  remain available per arm.
- `evaluate_partition` evaluates an existing exact, contiguous
  `PeriodSegment` partition of a complete half-open UTC window.
  Mixed clock/calendar arms, gaps, overlaps, non-determinate calendar
  status and conflicting annual/year branches fail closed. It retains
  per-segment intervals and independent durations of exposed, absent
  and unknown bounded conditions for each direction. Both directions
  can overlap; their exposures are not mutually exclusive categories.
- `evaluate_window` computes the partition through the existing
  `split_event_interval_with_axes` engine using explicitly supplied
  clock basis, calendar meridian, year/late-Zi/leap policies, calendar
  and boundary providers, instant time scale and optional coordinates
  required by the chosen clock. It does not demand birth age, sex,
  decade coordinates or a minor-limit surrogate for this rule.

Example with a synthetic chart only, from the timing-tools import path:

```python
from datetime import datetime, timezone
from ziwei_natal_core import natal_core
from ziwei_quanshu_annual_financial_candidate import evaluate_window
natal = natal_core(5, 11, 8, 17, 3, leap_policy="same")
result = evaluate_window(
    datetime(2020, 1, 24, 15, 30, tzinfo=timezone.utc),
    datetime(2020, 1, 24, 16, 30, tzinfo=timezone.utc),
    natal,
    witness="quanshu_volume_3",
    contact_hypothesis="individual_principal_star_same_palace_encounter",
    birthplace_zone="Asia/Shanghai", clock_basis="beijing_utc8",
    calendar_meridian="fixed_120e", late_zi="same_day",
    year_mode="lunar_new_year", leap_policy="same",
    calendar_provider="sxtwl", boundary_provider="sxtwl",
    instant_time_scale="UTC",
)
```

This covers annual Tai Sui at Pig then Rat across the specified
calendar boundary without reducing the event window to one date.
Its two broad directional candidate exposure durations can later be
compared against a preregistered event taxonomy and opportunity
baseline under each declared calendar/source arm. Before comparison,
freeze that taxonomy, source witness and encounter interpretation,
select the calendar arms independently of event fit, handle
simultaneous/unknown exposures explicitly, and test against controls.
No net polarity, event outcome, numerical score, dignity synthesis,
hourly forecast or deterministic personal interpretation is emitted.
The synthetic suite exercises all twelve rows, the source contradiction,
unmapped terms, missing positions and year branch, the exact boundary,
and invalid/mixed partitions.

**Limits:** this is a bounded source-derived financial-direction exposure
candidate, not the complete Zi Wei system. It does not evaluate Miao
headings, birth-stem group associations, transformation interactions,
major/minor limits, moving annual stars, trines, dignity, general chart
composition or the rest of the source's outcome domains. No inference
for other witnesses; no empirical validation. No private birth data,
events or correspondence were used.
