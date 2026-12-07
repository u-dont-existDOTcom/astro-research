# Timing tests: source-defined methods and selection controls

This directory contains a registry of ninety timing columns: 82 chart-dependent methods plus eight sky-only or calendar controls. The public code, method definitions and synthetic fixtures are research infrastructure; they are not a claim that any method has been validated on human outcomes.

`example_person.json` is an invented person with made-up dates for testing. The calculation engine is in [`tools/timing_tests`](../../tools/timing_tests). No real birth records, personal event histories, interview answers, per-person scores or private forecast outputs are included in this public branch.

## How to run

```bash
python -m pip install pyswisseph numpy tzdata
cd tools/timing_tests
export ASTRO_EPHE=/path/to/ephe
export ASTRO_PERSON=example_person.json
python run_all.py results.json
python decoys.py 300 decoys.json
python kinds.py kinds.json
```

## The four original controls

1. **Shifted dates.** Move the full event-date set together through the daily activation table. This preserves clustering among dates rather than replacing them with independent random dates.
2. **Best of many.** For each shifted set, repeat the full search across the candidate techniques and compare the observed best result with the best-of-library null distribution.
3. **Other charts.** Score the same dates against decoy birth moments under the same place and sampling constraints. This checks whether a chart-specific method performs better with its own chart than with other charts.
4. **Fit, then test.** Fit weights on one portion of the date series and score the frozen weights on the other portion, then reverse the split. This tests whether retrospective fitting generalizes to unused dates.

The `kinds.py` control asks a separate question: with dates fixed, does a technique point to the correct area of life? Its null shuffles the areas among the dates.

## Technique families

The registry includes transits, planetary cycles, forecast-curve geometry, stations, eclipses, lunations, lunar returns, solar arcs, secondary/tertiary/minor progressions, primary directions, profections, zodiacal releasing, Firdaria, Vimshottari Dasha, Human Design transit markers, BaZi, numerology, Maya day-count, sky-only controls and calendar/biorhythm controls. Exact parameters are recorded in the source code and method registry.

## Validation and privacy boundary

The candidate library and controls are a broad discovery framework. Any method selected after examining one dataset must be tested unchanged on independent people or genuinely unused outcomes. Repeat the complete method-selection process under each maximum-statistic or permutation null. A selection-adjusted result quantifies the search null; it does not by itself establish that a candidate is true or false.

Personal birth records, event dates/ranges, narratives, theme mappings, individual scores and private forecast outputs remain in the private research environment. Public tests use invented fixtures only.

## Adding a technique

Add a function that takes a chart and returns one activation value per day. Register its name, family and birth-time sensitivity in `TECHS`. Freeze its parameters and source interpretation before any separate outcome evaluation. Preserve materially different historical readings as distinct variants rather than choosing among them after seeing results.
