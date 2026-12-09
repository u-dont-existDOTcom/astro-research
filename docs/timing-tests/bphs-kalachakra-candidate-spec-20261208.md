# BPHS Kalachakra Dasha — candidate specification and scoring boundary

**Date:** 8 December 2026

**Status:** source rules and source variants are frozen; the Moira 7.0.0 ayanamsa grid is frozen at 17 named options; remaining astronomical parameters still require declaration. This is not predictive validation.

## What is being tested

Kalachakra Dasha is admitted as a source-defined timing candidate, not as a proven predictor. The calculation and outcome layers are distinct:

1. BPHS Chapter 46 defines the 16 sequence rows, Nakshatra/pada eligibility, sign-year weights, Deha/Jeeva, Gati and birth-balance calculations.
2. Chapter 64 gives Antardasha outcome clauses. The 54 numbered outcome verses yield 58 individual clauses.
3. Goud Subhakrishna Volume II Chapter 65 gives 108 Rasi-Dasha-in-Amsa outcomes.
4. VedicPupil Chapter 65 is headed Kalachakra Navamsha Dasha and gives 32 verses / 108 sign-specific outcome clauses. Its twelve Amsa groups are sequence-aligned with Goud Chapter 65’s twelve nine-sign sequences. It supplies a distinct outcome-witness layer, not a separately specified period engine: the mapped timing windows are the same Rasi-Dasha sign occurrences, while its Rasi/Navamsha outcome wording and clause boundaries remain separate.

These three outcome layers are not merged into one dictionary. The two Chapter 65 witnesses are separate outcome-interpretation arms over sequence-aligned Rasi-Dasha intervals, not independent period engines.

## Frozen calculation rules

- Derive the Moon's Nakshatra and pada from a declared astronomical input arm.
- Use the source-defined 16-row Savya/Apsavya sequence registry and the twelve Chapter 64 Amsa tables mapped to eight Savya templates.
- Preserve Deha and Jeeva signs and the named Gati transitions.
- For each parent Dasha, construct Antardasha durations proportionally to the sign-year weights over the unchanged nine-sign Amsa-row total. Repeated sign occurrences remain separate.
- Construct the full parent-Dasha Antardasha axis from its actual start and clip at birth; never restart the first Antardasha at birth.
- Keep the three birth-balance formulas as separate candidate arms:
  - fixed 15-ghatika divisor (46.90–91);
  - actual Nakshatra-quarter duration (46.92);
  - Moon-longitude fraction within the quarter (46.93).
- Keep the 46.87–89 Navamsa-based Purna Ayu output separate from the nine-sign Dasha-row total.

## Source variants frozen, not selected

- Chapter 64 v.6: Sun clause carried forward to Taurus for table alignment versus Gemini in VedicPupil/ELS translation; Venus is explicitly Gemini.
- Chapter 64 v.25: bandhu (kin/relative) versus budha (Mercury).
- Chapter 64 v.38: literal Venus/Moon reading versus the Mercury-containing induja reading.
- Chapter 64 vv.41 and 44: separate Saturn outcome clauses; both Capricorn and Aquarius AD occurrences remain candidate assignments.
- Capricorn-Amsa Sun: no Sun outcome is stated in vv.41–44; do not invent one to fill the table.
- Goud and VedicPupil Chapter 65: retain all 26 clause-level wording differences, including cases where the outcome meaning differs materially.
- VedicPupil Chapter 65 labels its material Kalachakra Navamsha Dasha; its 108 clauses align to the same twelve nine-sign Amsa sequences as Goud Chapter 65. Treat it as a separate outcome-witness/interpretation layer, not a second independent period engine. Preserve all 26 wording differences.
- Three birth-balance formulae remain separate; no default is selected.
- Ayanamsa, ephemeris, time scale and calendar conversion are external parameters, not silently implied by the Sanskrit source.

## Apsavya interpretation

Chapter 46 supplies the Apsavya sequence orientation. Chapter 64 vv.56–58 (Pramana vv.65.56–65.58) supply the outcome interpretation:

- v.56: apply the same result framework to reverse-sign cases; use the Apsavya row once, without reversing it twice.
- v.57: explanatory statement about prior dharma/adharma, not a computable chart input.
- v.58: a friend's Antardasha is favourable even if naturally malefic; an enemy's is unfavourable even if naturally benefic.
- Goud's separate printed-p.834 prose note advises considering the benefic/malefic nature of Rasi lords. This is translator explanation, not a Sanskrit verse. Friendship taxonomy and natural benefic/malefic classification remain unspecified and are not computed.

## External software baseline: Moira 7.0.0

A source-level inspection of Moira moira-astro 7.0.0 establishes a bounded existing implementation, not a complete replacement for this candidate.

**The Kalachakra API admits 17 named ayanamsa values:**

**Twelve base systems:** Lahiri; Fagan-Bradley; Krishnamurti; Raman; Yukteshwar; Djwhal Khul; True Chitrapaksha; De Luce; Aldebaran (15 Tau); True Revati; True Pushya; True Mula.

**Five apparent star-anchor variants:** True Chitrapaksha (apparent); Aldebaran (15 Tau, apparent); True Revati (apparent); True Pushya (apparent); True Mula (apparent).

The Moira project overview summarizes twelve admitted ayanamsha systems; its implementation's Ayanamsa.ALL, Kalachakra catalogue, OpenAPI enum and discovery response include the five apparent variants as separate selectable names, giving seventeen options in the Kalachakra contract. All seventeen are retained as separate parameter arms; no ayanamsa is selected by event fit.

Moira's date-derived Kalachakra path fixes the computation mode to true. Its five apparent variants use apparent star positions; the corresponding base star-anchored systems use astrometric star positions. Its Kalachakra named-option validator accepts only strings in Ayanamsa.ALL; custom UserDefinedAyanamsa values and doctrinal ayanamsa objects are not admitted.

Moira exposes two executable profiles: bphs_santhanam_longitude_row_cycle_v1 and rao_2000_longitude_continuous_v1. The Santhanam/BPHS profile uses the longitude-fraction balance in BPHS 46.93. It does not expose the fixed-15-ghatika (46.90–91) or actual-quarter-duration (46.92) balance formulas as profile switches. Those remain separate arms in this research specification. The API also exposes savana_360 and julian_365.25 projection clocks, with no default; these are date-projection choices, not a claim that both are textbook calendar rules.

**Disposition:** use Moira 7.0.0 as an astronomical input provider and an external implementation comparator for the BPHS 46.93/Santhanam row-cycle arm. Do not substitute it for the wider source candidate, its three birth-balance methods, or the three separate outcome families. Its source-only and chart-derived period APIs do not establish predictive accuracy.

The exact ordered option set, software ref, profile limits, input-basis distinctions and time-scale receipt requirements are recorded in tools/timing_tests/moira_7_0_0_kalachakra_options.json and the candidate specification JSON.

## Scoring boundary

The source-prescribed temporal unit is a Dasha or Antardasha interval, not an exact day. Score the exact period window and preserve uncertain event-date ranges using the repository's interval-aware controls. Do not add tolerance after seeing events. Fear, danger, possibility and alternative outcomes must not be coded as confirmed events. A broad domain overlap is not automatically a strict event match: the clause must describe the same event kind and certainty. Fear of a parent’s death is not an actual parent death; happiness from children is not a child birth; distress to mother is not mother death; relationship happiness is not relationship onset or separation; fear from enemies is not an actual assault.

Before private scoring, declare the complete astronomical parameter grid: exact birth-time source/uncertainty, location coordinates and historical time-zone conversion, all supported ayanamsa arms, ephemeris engine/version, time scale, calendar/year-length conversion, source-witness arms, and event-domain definitions. No arm may be selected by personal event fit.

The full declared variant family must be included in any full-search selection adjustment, including correlated Chapter 65 outcome-witness arms; do not count the Goud and VedicPupil witnesses as independent timing algorithms. Independent performance on new people or genuinely unused outcomes is the decisive validation. Source transcription and synthetic tests establish neither predictive accuracy nor human generalization.

## Reusable specification

Machine-readable version: tools/timing_tests/bphs_kalachakra_candidate_spec.json

Outcome registry: tools/timing_tests/bphs_kalachakra_outcomes.json

Calculation engine: tools/timing_tests/bphs_kalachakra_source.py
