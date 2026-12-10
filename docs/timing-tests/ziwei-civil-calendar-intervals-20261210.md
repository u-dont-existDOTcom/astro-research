# Zi Wei: dual-witness civil birth conversion and exact period intervals

Task: astro-research-timing-method-coverage-20261206. Continues the [Four Transformations and mobile-star implementation](ziwei-transformations-transits-20261210.md). This is generic source/calculation work. No personal birth inputs, event narratives, individual scores or predictive validation are included.

## Source witnesses and boundaries

- Calendar engines: [sxtwl C++/Python project](https://github.com/yuangu/sxtwl_cpp), pinned at 2.0.7, and [lunar-python](https://github.com/6tail/lunar-python), pinned at 1.4.8. Their date and pillar outputs remain separate witnesses. They are different software implementations, not necessarily independent astronomical theories.
- The [Hong Kong Observatory's Chinese calendar](https://www.hko.gov.hk/en/gts/astron2018/files/2018cal02.pdf) gives the civil Lunar New Year date, while the [HKO solar-term explanation](https://www.hko.gov.hk/en/gts/astronomy/Solar_Term.htm) gives the UTC+8 reference. Lunar New Year and Li Chun are distinct candidate year boundaries; Li Chun is compared as an exact instant, not as midnight on its civil date.
- The [Chinese Zodiac calendar data/method notes](https://chinesezodiac.com/) describe a 1901–2100 calendar checked against HKO-issued dates and explain the historical Beijing meridian: UTC+8 in 1901–1913, local mean time UTC+7:45:40 in 1914–1928, and UTC+8 from 1929. It also warns that future new-moon forecasts near midnight can change a calendar date. The fixed UTC+8 reference in the two pinned software libraries does not yet implement that 1914–1928 historical meridian as a separate calendar-conversion arm.
- Modern late-Zi references explicitly preserve both same-day and next-day conventions: [AskStar methodology](https://askstar.ai/en/methodology) uses same day; [CC Zi Wei's two-school comparison](https://ccziwei.com/ziwei-doushu/articles/ziwei-doushu-zao-wan-zi-shi-ding-pan) describes the 23:00–23:59 day-change and no-change schools. These are modern implementation witnesses, not proof of one uniquely classical rule.
- The [iztro placement manual, §§45–49](https://docs.iztro.com/zh_TW/learn/setup) specifies Dou Jun, month/day/hour palace progression, Flow Chang/Qu and moving stars. Its [Four Transformations guide](https://docs.iztro.com/en_US/learn/mutagen) includes natal, decade, annual, monthly, daily and hourly cycles. This is a modern source witness; other schools and source tables remain separate.

## Civil birth conversion

New module: tools/timing_tests/ziwei_civil_calendar.py.

Input is an offset-aware absolute instant. The converter makes an explicit wall-clock choice before passing date/time fields to either calendar library:

1. beijing_reference: fixed UTC+08:00 reference clock.
2. birthplace_wall: IANA timezone, with historical offset and DST from zoneinfo.

These are alternative clock conventions. The birthplace-wall arm is a civil wall-date calculation, not an independent local astronomical lunar calendar. No longitude/equation-of-time or true-solar-time correction is applied.

Two late-Zi arms are retained:

- same_day: 23:00–23:59 remains on the current chart date and uses that date's day stem for the Zi-hour pillar.
- next_day: the full chart date advances to the next civil date, including lunar month/year if a boundary is crossed; the hour branch remains Zi.

A separate display-only convention that prints the original date while calculating a next-day chart is not represented as a third chart calculation: it has the same underlying placements as the next-day arm. Same-day late Zi intentionally differs from lunar-python's default next-day time-pillar method; sxtwl's explicit early/late-Zi flag supports both. The same-day hour pillar is calculated from the selected same-day chart-day stem rather than falsely treating the default library output as corroboration.

Year selection is independent of clock selection: Lunar New Year or exact Li Chun. Boundary data are independently selectable from sxtwl or lunar-python. The date-conversion provider is also independently selectable from those two libraries. Thus the default Cartesian experiment contains 2 clocks × 2 late-Zi rules × 2 year boundaries × 3 leap-month rules × 2 date providers × 2 boundary providers = 96 chart candidates. Each candidate records its provenance, its cross-provider date-agreement result, and whether the selected year label equals the lunar year. A Li Chun/lunar-year difference is an expected sensitivity, not an input error.

Leap-month treatment remains three separate arms: same, next, and split15. The actual signed leap month/day from the selected calendar witness is preserved before the placement policy is applied. The full 60-year Na Yin bureau table, palace stem, principal stars and four natal transformation targets are calculated in ziwei_natal_core.py.

## A consequential 2057 calendar disagreement

The full 1901–2100 daily audit found 30 consecutive lunar-date disagreements, all from 2057-09-28 through 2057-10-27:

- On 2057-09-28, sxtwl 2.0.7 says lunar month 9, day 1.
- On that same civil date, lunar-python 1.4.8 says lunar month 8, day 30.
- The numbering remains one day apart until both align again on 2057-10-28.

This is a near-midnight new-moon forecast, not 30 independent discrepancies. The candidate new moon is predicted extremely close to midnight in Beijing (UTC+8):

- The Chinese Zodiac calendar's forecast gives 15:59:57 UTC (23:59:57 Beijing).
- [AstroPixels' 2057 phase table](https://www.astropixels.com/almanac/almanac41/almanac2057gmt.html) gives 16:00 UTC to the nearest minute.
- The pinned Swiss Ephemeris Moshier diagnostic in tools/timing_tests/ziwei_newmoon_diagnostic.py gives 16:00:35 UTC; [Twelvera's DE442s calculation](https://twelvera.com/en/tools/lunar-calendar/2057) gives 16:00:44 UTC.

The first forecast falls 3 seconds before Beijing midnight; the Moshier and DE442s calculations fall 38 and 47 seconds after it. AstroPixels is minute-resolution corroboration only. This 38–47 second model spread changes the lunar civil date. These are future astronomical calculations, not an issued historical observation or a final 2057 official calendar. The result is therefore not resolved. Both calendar-library variants are preserved, and no event interval crossing this month may be assigned one lunar date without carrying this uncertainty.

The earlier 10 December 200-year boundary sweep checked Lunar New Year dates and Li Chun instants; it did not compare every day's lunar month/day. The new daily audit makes that distinction explicit.

## Exact event-interval binding

New module: tools/timing_tests/ziwei_period_intervals.py.

- Event windows are half-open UTC intervals [start, end), never collapsed to a midpoint or start date.
- The segmenter splits at local wall-clock hour/day boundaries, late-Zi date changes, Lunar New Year, exact Li Chun, and IANA timezone offset transitions. A segment is accepted only when its start and end-minus-one-microsecond have identical period coordinates; otherwise the runner fails rather than silently missing a transition.
- Date-only inclusive ranges become all valid half-open UTC intervals. Ambiguous local midnights preserve multiple possible intervals; nonexistent midnights fail explicitly. DST days can therefore be 23 or 25 elapsed hours.
- Each segment carries annual Gan-Zhi, virtual age (when the natal year label is supplied), decade, lunar month/day, Dou Jun, month/day/hour Life palaces, and day/hour Gan-Zhi. Leap-month split-at-15 changes at the actual day boundary.
- The adapter can return exact seconds of exposure at decade, annual, monthly, daily and hourly resolution. Run each date, clock, boundary and leap policy separately; no variant is averaged or selected by event fit.

period_overlays_for_state binds source-separated Four Transformations at annual, decade, month, day and hour scopes. Monthly stem alternatives remain separate: Five Tigers from the annual stem and lunar month, or the natal palace stem at the moving monthly Life palace. Daily/hourly transformations use the selected day/hour Gan-Zhi stems. Full mobile-star families are applied to annual and decade layers; Flow Chang is retained for month/day, and Flow Qu is included only under the explicit Zhongzhou selection. No general daily/hourly mobile-star table is invented.

## Reproducible verification

- 11 focused civil-calendar tests, 12 interval tests, 12 transit-star tests and one independent new-moon diagnostic test; all existing Zi Wei tests retained.
- Default birth conversion yields 96 explicitly labeled candidate charts.
- The 1901–2100 audit covers 73,057 dates (four-day padding at both ends): zero day-pillar disagreements, 30 lunar-date disagreements in the one 2057 month, zero hour-bin disagreements, 240 direct second-witness hour-formula checks, 2,448 solar-term boundaries, zero year/month pillar disagreements and no year/month pillar disagreements across the 2,448 compared solar-term boundaries.
- The exact 2057 mismatch dates are asserted in tests/test_ziwei_civil_calendar.py; tools/timing_tests/ziwei_calendar_audit.py reproduces the full audit and prints every mismatching date. tools/timing_tests/ziwei_newmoon_diagnostic.py reproduces the separate Moshier new-moon estimate.
- Interval tests cover the late-Zi/Lunar New Year boundary, exact Li Chun, leap-month day 16, spring DST transition, 23/25-hour date-only windows, exact exposure conservation and a major-decade transition.
- These tests establish implementation behavior and identify unresolved calendar alternatives. They do not establish that a calendar school predicts life events.

## Remaining work

1. Add the 1914–1928 Beijing local-mean-time calendar arm and verify historical lunar dates against issued calendars, rather than treating fixed UTC+08 software output as universal.
2. Audit the 2057 new-moon forecast with any later official calendar publication; keep the two current provider variants until then.
3. Add true-solar-time/longitude as a separate clock arm only with a source-backed convention and exact birthplace coordinates; do not silently substitute it for local civil time.
4. Continue source-specific event-domain outcome mapping for the annual/month/day/hour layers, then bind them to the frozen private evaluation protocol. Personal evidence and individual scores remain outside this public repository.
