# Forecast curves: published method and source gaps

Vincent Godbout, a former teacher of mathematics and statistics in Quebec, built the expert system inside the astrology program Mastro (written by François Rouleau, begun in 2009). This note collects what he has published about how it works, in our own words, and records how we put its forecasting side to a test. Material from private conversations is not here.

The [operating guide](operating-guide.md) covers the natal settings and keyword exports used for the 141-person reanalysis. This document covers the other half of the program, the forecast curves, which that work left untested.

## 1. How the expert system reads a chart

- **Sources.** Interpretations of 5,148 combined factors (planets in signs and planets in aspect), condensed from 25 modern authors, plus Ebertin's 858 midpoint pictures turned into keywords. Descriptors are nouns, for consistency.
- **Keywords and signatures.** Every keyword carries a "signature": the list of chart factors whose interpretations contain it. A chart's keyword list comes from crossing the meanings of each planet in its sign with each planet in aspect.
- **Scoring by rarity.** A keyword is scored by how improbable it is that so many of its factors turn up in one chart, corrected for how common the keyword is in the whole corpus. He reports that simply counting repetitions does not work. All factors weigh the same and an orb is either inside or outside; there are no hand-set weights.
- **What is left out.** Houses and rulers are not used, because the authors agree too little about them. The Ascendant and Midheaven count only when the birth time is known.
- **Orbs.** For the natal portrait he recommends generous orbs (conjunction and opposition 10°, trine and square 8°, sextile 6°, half-squares 3°; midpoints 1.5° to 2°).

## 2. Tests of the natal portrait that he has published

- **Automated matching with biographies.** Keyword lists from the charts of celebrities are compared with keyword lists drawn from their portraits in a Le Monde directory, by a "semantic proximity" score; every chart is compared with every biography. A first version in 2017 used 42 people. The 2022 version used 73 of the 100 portraits: the right biography came first for 6 people where chance gives 1, and within the first eight for 21 where chance gives 8. The same procedure with the sidereal zodiac gave nothing.
- **Other samples** reported in interviews and news pieces: profiles from Le Senne's characterology, and Gaston Berger's questionnaire on 85 people.
- **Southern hemisphere (2025, with Hubert Brun).** For 68 notable people born in the south and 73 born in the north, the keyword portrait was computed with the usual zodiac and with the zodiac turned by 180°. The turned zodiac matched the published descriptions better for 48 of the 68 southerners and 26 of the 73 northerners.

Points to keep in mind when reading these. The matching studies use a binomial calculation in which every person has the same chance of ranking first; a control that shuffles the charts among the people would show whether long or generic biographies attract matches. The 73 were chosen from 100, and the way the trait lists were drawn from the biographies matters. None of this has been replicated independently yet, which he says himself.

## 3. Forecast curves

The public method is described in the 2018–19 NCGR Research Journal paper
(pp. 88–90) and the official Mastro user manual, version 7.8 (July 2026,
pp. 43, 53 and 55). Neither source is a complete executable specification.

- **What a curve is.** The program calculates a transit chart at regular
  intervals. Each point summarizes the full transit-chart analysis for one
  theme expressed by a keyword. The 2018–19 paper describes about 60 keywords
  and themes.
- **Orbs.** The paper reports searching every orb from 0° to 2° in increments
  of 0.001°, selecting the values that produced the most successes. It reports
  1.32° for aspects and 0.35° for midpoints. These are outcome-optimized
  parameters, not independent validation; they must be frozen and tested on
  genuinely unused outcomes. The v7.8 manual lists the same defaults but does
  not independently document the optimization search.
- **Peak window.** The paper and manual describe an event window from four
  days before a peak (application) through three days after it (separation).
  Treat this as a seven-day inclusive rule only after specifying the exact
  timestamp convention and how windows crossing a year boundary are handled.
- **Peak rank.** Both sources say to consider the five highest peaks in a
  calendar year. Their chance arithmetic differs: the 2018–19 paper uses
  5 × 7 = 35 days, roughly 10%; the v7.8 manual says 4 × 7 = 28 days,
  roughly 8%, despite retaining the top-five rule. Preserve this as a
  published source discrepancy. Neither percentage is a universal chance
  rate: calculate the actual union of the frozen event windows for each
  theme/year, accounting for overlap and the sampling grid.
- **Ranked rows versus distinct peaks.** The v7.8 manual's Maximums table
  presents maxima by rank and describes a grouping control for the first
  three columns. It does not specify whether the top-five rule means five
  ranked rows or five distinct local peaks after adjacent samples are merged.
  Keep both as separate operational variants until the author or a technical
  specification resolves the rule.
- **Version and theme count.** The 2018 paper describes about 60 keywords/
  themes; the v7.8 manual says about 60 primary features, which is not
  necessarily the same unit. A separate observation of the 7.8.5 interface
  showed 71 theme rows and seven rank columns. That count is a version-specific
  UI observation, not a statement in a published 7.8.5 manual. The exact
  theme labels and all curve values are proprietary/private and are not
  reproduced in this public repository.
- **Sampling resolution.** The observed 7.8.5 interface allowed two charts per
  day and capped a curve set at 640 steps; a full-year view therefore requires
  approximately 14-hour spacing. This is an observed interface constraint,
  not a documented source rule. Record the actual interval, timezone, transit
  location and calculation settings for each future run.
- **Event-theme mapping.** The published sources say the user selects a
  keyword/theme, but do not provide a reproducible mapping from arbitrary
  life events to theme labels. Freeze the mapping before viewing any curve;
  do not choose or broaden a theme after inspecting peaks.
- **Published examples.** The paper and manual provide retrospective examples
  and explicitly discuss false positives. No controlled, independent
  validation of the forecast-curve method is published in those sources.

## 4. Birth times

- Large collections of birth data contain too many births on the hour and half-hour, which shows that recorded times were rounded. In research he drops rounded times.
- The natal portrait changes slowly with the birth time (ten minutes changes little); forecasting is more sensitive.
- The Mastro team wrote in 2018 that the portraits are precise enough to correct a birth time without using life events, and a technique for finding the birth hour was said to be in development in 2022. No method or test has been published.

## 5. Source gaps and admission controls

Before this method can enter a frozen candidate library, the following need
source-backed decisions: the exact 7.8.5 curve interval; timezone and transit
location behavior; the seven-rank table's tie and plateau handling; whether
the five ranks are distinct peaks; the exact annual boundary; the event-to-theme
mapping; and the treatment of missing or unavailable theme curves.

The available manual is version 7.8, while the observed software build was
7.8.5. Do not assume every setting or interface behavior transfers between
those versions. No personal event dates, event-theme mappings, per-person
scores, screenshots, curve values or forecast outputs belong in this public
document; those records remain in the private research repository.

## 6. Questions for Vincent

1. In your own tests of the curves, which settings were used (step, place, the list of themes), and does "the five highest peaks" mean five rows of the Maximums table or five separate peaks?
2. The orbs of 1.32° and 0.35° were chosen to maximise successes. Has the rule been checked on events that were not part of that search, with the theme fixed in advance?
3. Is there a way to export a curve as numbers? With the values of every step, a test needs no screenshots and can use the whole curve instead of five points.
4. For the matching studies, would you run the control in which the charts are shuffled among the people?

## Sources

- Vincent Godbout, "Using Expert Systems in Astrological Research", NCGR Research Journal, winter 2018-19, pages 86 to 92: https://ncgrastrology.org/wp-content/uploads/publications/research-journal/NCGR_Research_Journal-2018-19_Winter.pdf
- Vincent Godbout, "Comparison of Astrological Charts with Biographies using Automated Matching", NCGR Research Journal, winter 2022, pages 46 to 53: https://ncgrastrology.org/wp-content/uploads/publications/research-journal/NCGR_Research_Journal-2022-Winter.pdf
- Press release on the 2017 study: https://www.24-7pressrelease.com/press-release/442931/are-astrological-birth-charts-really-revealing
- A presentation of the Mastro expert system hosted by the Dutch society NVWOA (March 2021): https://www.nvwoa.nl/txt/20210320-Mastro.pdf
- Mastro user guide, version 7.8 (July 2026), chapters on forecast curves and on animation.
- Mastro blog, "Utiliser Mastro Expert pour la rectification" (2018): https://mastroapp.com/fr/blog/utiliser-mastro-expert-pour-la-rectification
- Vincent Godbout and Hubert Brun, "Faut-il inverser le zodiaque tropical dans l'hémisphère Sud ?", L'Écho d'Hermès, autumn 2025, pages 24 to 32.
- Interview by Jean-François Gérault (2021): http://jeanfrancoisgerault.blogspot.com/2021/02/interview-du-quebecois-vincent-godbout.html
- List of his articles in Correlation: https://correlationjournal.com/tag/vincent-godbout/
- "Initiation à l'astrologie", a series of fifteen broadcasts (2022) in which he presents the program.
