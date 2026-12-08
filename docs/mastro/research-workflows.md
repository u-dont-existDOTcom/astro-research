# Mastro research workflows

The [Mastro v7.8 user guide](https://mastroapp.com/files/documentation_en.pdf) documents the application controls below. Confirm the options and results in the installed build and record its exact version. The spreadsheet and study sections give reusable research procedures. For the theoretical background, see [the forecast-curve source review](forecast-curves.md) and [inversion-testing methodology](inversion-testing-methodology.md).

## Natal keywords and portraits

1. In the **Inner** panel, use **New Chart** or open an existing chart. Verify the calendar date, local time or UT mode, selected place, and effective coordinates. Retain the original time source and offset separately for research. A correct calculation at the entered UT confirms the chart calculation. The underlying birth time needs its own evidence. (Manual pp. 9–16, 31–32.)
2. In **Interpretations, Analysis and Synthesis**, clear any previous interpretation. Use the aspect-menu option for **all aspects of the inner chart (natal)**, or activate the Inner wheel alone before showing all aspects. With a second wheel active, the default can add cross-chart aspects. Set **Show natal midpoint interpretation** in the panel options when the method calls for it. Check the aspect families, orbs, included points, language, and filters before generating the list. After changing the active chart or settings, rebuild the interpretation and synthesis. (Manual pp. 30, 58–62.)
3. Use **Quick Analysis** for the flat list of scored primary keywords. Use **Analysis** for the nested list with related secondary words. Enable scores when capturing data. Expand a primary word to see secondary words, and select a word to inspect its signature, the factors that contributed to it. Keep labels, scores and signatures in separate fields. The manual describes saving the tree through its context menu as text or CSV, optionally with signatures. Confirm the available format and its precision on the actual build. (Manual pp. 60–63.)
4. For a narrative portrait, open the chatbot keyword dialog. Select the **Natal** context, a template and the desired keyword rows. Choose the chatbot, open it and paste the generated prompt. The output can be pasted back into Mastro for a report. Record the prompt, source language, output language and model in a reproducibility run. Keep the scored list for comparisons, and use the prose for reviewing the resulting interpretation. The manual documents an anonymous-report option. Use chart data approved for the chosen provider. (Manual pp. 65–67.)

### Adjusted Planetary Dominance

Open **Tables → Adjusted Planetary Dominance** for the Godbout–Coron method. The table lists the rules met by each planet, the resulting totals, and their shares of the total. The documented calculation uses modern rulers and Placidus houses. Record those settings along with the house system used for the main chart.

The manual describes adding two copies of the top three planets' interpretation text when showing the aspects. Record the actual number selected if your build exposes a choice. That changes the input to Quick Analysis and Analysis, so define weighting before comparing scores. For an unweighted run, clear the old analysis and rebuild without adding those texts. Use the same chart and filters for a paired sensitivity run with weighting. (Manual p. 68.)

## Spreadsheet inputs and batch outputs

A small authorized sample can exercise the conversion before any cohort work. Astrodienst provides [sample exports and format notes](https://www.astro.com/adbexport/) and a [description of the XML fields and rating categories](https://www.astro.com/astro-databank/Help:XML_export_format).

| Field | Handling |
|---|---|
| Stable record identifier | Keep a unique identifier and source reference through conversion and analysis. Join category matches by identifier where available. |
| Original birth data | Retain the source calendar date, clock time, place, timezone or historical offset, recorded precision, source notes, and Rodden rating where supplied. Preserve alternatives and mark uncertainty. |
| Calculation date and time | Derive the UT date and clock time together, rolling the date if the offset crosses midnight. Keep offsets out of the numeric time value and use labels for display. Preserve older dates as explicit year–month–day text if the workbook cannot represent them as native dates. |
| Coordinates | Provide separate signed decimal latitude and longitude, with the documented sign convention and source. Preserve the original coordinates and precision. |
| Event and category fields | Retain source category identifiers and links. Store dated events separately with precision, provenance and the chosen date's meaning. A category result identifies candidates. The event record supplies the evidence for the date. |

A batch workflow can feed a calculation workbook from a table of source rows and write one result row per input to a companion workbook. Keep the sheet structure and dependencies together. Confirm the starting source and destination rows and check the stop condition, especially if a blank source row can end the run. If an interactive preview is stale after a macro has run, inspect Excel's calculation mode, recalculate, and compare a known row before continuing. Record build, settings and expansion of ambiguous rows with the output.

- **Factors.** Store presence and absence of chart features explicitly. Use a distinct value for unavailable inputs or calculations. A batch row should resolve to the exact source row.
- **Words.** Store the scored terms and exact labels from a versioned vocabulary. Use a fixed language or a versioned mapping. Pin vocabulary coverage, rare-term eligibility, factor-to-term assignments and reference orbs. In an engine comparison, report terms unique to either side separately from score differences on shared terms.
- **Natal and transit calculations.** Identify each run's mode and parameters. Check sample outputs against the same reference build before using a workbook as a substitute for application results. Keep a known-input reference and compare its results before measuring performance improvements.

## Rectification and outcome selection

For a time-search pilot, fix the date, location, candidate interval and spacing in advance. Compute one chart for each candidate instant. In trait-based work, derive the comparison words from an independent biography or interview before looking at any candidate chart. Record prior chart knowledge and use raters who are unaware of candidate times when practical. In event-based work, fix the events, date uncertainty and event-to-theme mapping before inspecting transit outputs. Treat these as two separate tests with different comparison evidence.

Use well-documented cases whose recorded time precision matches the question. Withhold the reference time from scoring and use it when evaluating the ranks. Preserve ties and abstentions. Document discovery examples, then freeze the rules for an independent set of people. For a cohort-level claim, test across people and include appropriate decoy or shuffled inputs. For an individual-recovery claim, measure the actual rank and time error.

Date the experience the hypothesis concerns. A ceremony, announcement, and the day a person learned the news can be different observations. Record which date and why before looking at a curve. Start with a few clearly defined events per case, keep known birth times fixed in a forecast test, and document less precise events as date ranges. For forecasting, follow the [reference-run and pilot protocol](forecast-reference-run.md).
