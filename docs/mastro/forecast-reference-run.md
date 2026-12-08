# Mastro forecast reference run and pilot

This protocol checks whether a timestamped series represents the same calculation as Mastro's Forecast Curves before using it with human outcomes. See the [forecast-curve source review](forecast-curves.md) for published settings and unresolved differences.

## Reproduce one curve set

1. Use a synthetic chart or an authorized reference chart. In Mastro, choose **Tools → Forecast curves → Create curves**. Select the chart, transit location and date range or step count. Record the step length, start and end conventions, chart and transit timezones, both locations, exact build, keyword language, and enabled factors. Record the actual aspect and midpoint orb settings. The published working settings are 1.32° and 0.35°.
2. Open that set via **View Curves or their Maximums**. Save the run properties and the native **Maximums** rows for one or two keywords, with date, time, score and rank. Keep ungrouped columns for the rank comparison. The **Grouped** control summarizes the first three rank columns. The date-highlighting control is a viewing aid. (See the [Mastro v7.8 user guide](https://mastroapp.com/files/documentation_en.pdf), pp. 43–57.)
3. Obtain every sample for the same chosen keywords through an authorized numerical export or the corresponding transit calculation workbook. Record the acquisition steps and preserve the companion files needed to reproduce the run. Prefer a complete short series to a few isolated rows. If only the native table is available, it can support a ranked-point pilot with a documented capture process. A full-series comparison needs all samples.
4. Align series by exact sample instant and keyword identity. Verify row counts, endpoints, missing samples, displayed timezone, scores at their declared precision, and reconstruction of the native ranked rows. Record how adjacent samples, ties and plateaus are handled. If two engines give different results, keep their outputs labeled by engine and resolve the discrepancy before treating one as a substitute for the other.

### Reference files

| Table | Minimum fields |
|---|---|
| Run metadata | Run ID, chart and location inputs, date range, step, timezone and boundary rule, build and tool settings, keyword vocabulary, score precision |
| Sample series | Run ID, timestamp with offset or UT, keyword ID or exact label, numeric score, explicit missing status |
| Native ranked rows | Run ID, keyword ID or exact label, original rank, displayed date/time and timezone, score |

Store authorized case inputs, event records, and individual curve and Maximums outputs privately. Use synthetic fixtures for public examples and code tests.

## Freeze the pilot before scoring outcomes

- Choose the usable interval and sampling grid before selecting cases. Record whether the rank limit applies to ranked samples or distinct peaks and how the annual boundary is handled. If evaluating multiple rank limits or deduplication rules, declare them as separate variants.
- Define both ends of the event window, including the clock or calendar convention and timezone. The published wording of four days before through three days after covers seven elapsed days between endpoints or eight date labels if both date endpoints are counted. Agree on the intended convention using a worked example.
- Select several independent subjects with a few well-documented and meaningful events each. Record birth-time source and precision and keep the selected recorded times fixed. Freeze the event dates or ranges, theme mapping, and missing-data policy without looking at the forecasts. Preserve source notes privately.
- Calculate chance coverage from the union of predicted windows for each theme and interval. Account for overlaps, clipping and the sampling grid. Use [interval-aware controls](../timing-tests/range-controls.md) for uncertain dates and time-shift controls. If trying configurations on these cases, carry the full search into the retrospective null and test the chosen settings on independent data.
- Record misses, ties, unavailable themes and denominators. A reference-run match verifies calculation and transport. The independent event test measures predictive performance.
