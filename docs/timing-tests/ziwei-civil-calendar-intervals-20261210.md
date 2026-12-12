# Zi Wei: historical calendar meridians, clock bases and time scales

Task: astro-research-timing-method-coverage-20261206. Continues the [dual-witness civil conversion and exact period intervals](ziwei-civil-calendar-intervals-20261210.md). This checkpoint corrects the historical time-scale boundary and adds independently selectable clock bases. It contains only public methods, generic fixtures and synthetic tests; no personal birth records, event narratives or scores.

## Source audit: calendar meridian is not the birth clock

The strongest historical account is Yuk Tung Liu's [Computation of the Chinese Calendar](https://ytliu0.github.io/ChineseCalendar/computation.html), read alongside the [Hong Kong Observatory's historical conversion tables](https://www.hko.gov.hk/en/gts/time/conversion.htm) and the [National Time Service Center's history of Beijing Time](https://english.ntsc.cas.cn/newsroom/sr/202108/t20210811_277972.html).

- **1901–1913 issued date labels:** UTC+8 reproduces the published calendar dates, apart from three source-attested solar-term date corrections. This does not mean the underlying Qing computation used a UTC+8 astronomical clock: before 1912 the Shixian calendar used an 18th-century calculation method and Beijing apparent solar time. The apparent-solar method is not reproduced by a modern equation-of-time approximation.
- **1914–1928 official almanac:** Beijing local mean solar time at 116°25′E, i.e. UT1+7:45:40. The offset is exactly 7h45m40s, not the rounded +7:46 sometimes used in prose.
- **1929–1971:** the 120°E reference is UT1+8.
- **1972 onward:** the civil reference is UTC+8.
- **1912/1913/1979 solar-term exceptions:** Minor Snow 1912 (computed Nov 22, issued Nov 23 at 00:39), Autumn Equinox 1913 (computed Sep 23, issued Sep 24 at 00:48), and Major Cold 1979 (computed Jan 20, issued Jan 21 at 00:00). The issued date is a separate date-only witness; the astronomical instant is not overwritten.
- The [ChineseZodiac open calendar dataset v1.0.0](https://chinesezodiac.com/data/chinese-calendar) records the issued-calendar meridian rule and the three exceptions, is CC BY 4.0, and states that its 73,049 daily rows match the HKO 1901–2100 conversion tables. Its manifest independently specifies UTC+8 except 1914–1928 at Beijing LMT. The National Time Service Center separately records the 1902 adoption of East China Sea coast time at 120°E and the 1939 five-zone decision. The almanac **calendar meridian** must not be treated as a universal civil-time zone for every Chinese birth.

The HKO tables provide independent date checks. The near-midnight new-moon dates include 1914-11-17 (10th lunar month day 1), 1916-02-03 (1st lunar month day 1) and 1920-11-10 (10th lunar month day 1). Near-midnight solar-term examples include 1917-12-07, 1927-09-08 and 1928-06-21. The new tests reproduce the Beijing-LMT date labels and show that both pinned date engines, sxtwl 2.0.7 and lunar-python 1.4.8, return those historical lunar dates when supplied the published Gregorian date. A separate pre-1914 test demonstrates that the issued-date UTC+8 arm and a modern Beijing apparent-solar reconstruction can differ by a day near midnight.

**No double shift:** the two calendar libraries already carry historical date tables. The new meridian module assigns a Gregorian date to an absolute UT1/UTC instant; it does not then apply another 14m20s correction inside the library. The historical calendar meridian is not automatically the time recorded on a birth certificate.

## Explicit astronomical time scales

Swiss Ephemeris distinguishes TT, UT1 and UTC. Before 1972, UTC did not exist as the modern uniform civil scale; the historical astronomical tables are UT1-based. Its [programming documentation](https://www.astro.com/swisseph/swephprg.htm) defines UT1/TT conversion and the equation of time as LAT−LMT. The code now records this explicitly:

- `YearBoundary.time_scale` is UT1 before 1972 and UTC from 1972.
- Exact Li Chun comparisons reject a UTC input against a UT1 boundary, or vice versa. The caller must convert first.
- `calendar_date_assignments` requires UT1 for pre-1972 almanac instants and UTC from 1972; it refuses to treat IANA's modern zone history as a historical Chinese birth clock.
- `issued_historical` uses UTC+8 to reproduce pre-1914 printed date labels, Beijing LMT in 1914–1928, and 120°E thereafter. The separate `beijing_apparent_solar_1901_1913` arm is explicitly a modern reconstruction, not the Qing 1742 algorithm.
- The 1914 and 1929 meridian-transition windows retain both possible date assignments rather than selecting one silently. The 1971/1972 UT1-to-UTC crossover also fails closed pending explicit conversion.

## Third calendar witness and issued-term boundary scope

The [ChineseZodiac Open Chinese Calendar Data, 1901–2100](https://chinesezodiac.com/data/chinese-calendar) v1.0.0 is a third, separately maintained calendar witness under CC BY 4.0. Its 21 decade CSVs plus lunar-month, new-year and solar-term summaries were downloaded outside the repository and all 24 consumed files were verified against the published manifest (SHA-256 of `index.json`: `b37c8c1555058b143ffddb4b97669ae72e48acb5cd7136a5b319a30c5c96002a`). The data files themselves are not copied into this repository.

Full comparison across all 73,049 daily rows:

| Comparison with the third witness | Result |
|---|---:|
| sxtwl 2.0.7: lunar year, signed month, lunar day, lunar-year Ganzhi, Li Chun-year Ganzhi and day Ganzhi | 0 disagreements |
| lunar-python 1.4.8: same fields | 30 lunar-day disagreements and 1 signed-month disagreement |
| Solar-term date/name labels | 4,800 / 4,800 matched |

The lunar-python disagreements are all one event: the 2057-09-28 new moon and the following lunar month. On September 28 it assigns lunar 8/30 where the third witness and sxtwl assign 9/1; the day field remains one day behind through the rest of that 30-day month. This is not 30 independent failures. The 200 Li Chun calendar dates were also checked; both providers' Li Chun-year labels match the third witness on those dates.

The three issued solar-term date exceptions are **all Zhongqi**, not Jie: Minor Snow 1912 (index 21), Autumn Equinox 1913 (index 17), and Major Cold 1979 (index 1). The dataset's rule says solar-month Ganzhi changes on Jie; leap-month assignment uses the first month without a Zhongqi. In all three exceptions, the computed and issued dates fall in the same lunar month, with unchanged lunar-year label, Li Chun-year label, solar-month pillar and Chinese-New-Year flag:

| Term | Computed date | Issued date | Lunar month on both dates |
|---|---|---|---|
| Minor Snow 1912 | Nov 22 | Nov 23 | 1912 month 10 |
| Autumn Equinox 1913 | Sep 23 | Sep 24 | 1913 month 8 |
| Major Cold 1979 | Jan 20 | Jan 21 | 1978 month 12 |

Therefore these three corrections change the printed solar-term date label, but **do not change a Zi Wei lunar-month or year boundary**, and do not open a BaZi solar month. They remain explicit source-date alternatives; the astronomical instant is never rewritten. The implementation classifies Jie/Zhongqi from the published 24-term index and tests that these exceptions are not incorrectly injected into Zi Wei boundary rules.

The audit is reproducible with `tools/timing_tests/ziwei_third_calendar_witness_audit.py --data-dir PATH_TO_DOWNLOADED_DATASET`. It checks the manifest hashes before reading the dataset. The compact result is saved at [ziwei_third_calendar_witness_audit_20261212.json](../../tools/timing_tests/ziwei_third_calendar_witness_audit_20261212.json). The solar-year pillar comparison includes all 200 Li Chun dates. Attribution: Chinese calendar data by chinesezodiac.com, CC BY 4.0, https://chinesezodiac.com/data/chinese-calendar.

The chart generator now has independent `clock_bases` and `calendar_meridians` axes. Its default remains 96 candidates for compatibility; adding date-meridian arms expands the product without changing the hour clock. The new `ziwei_period_axes.py` adapter applies the same independent axes to point-in-time period states and half-open event intervals. It detects state changes on a configurable grid (15 minutes by default), bisects detected boundaries to microsecond resolution, and verifies duration conservation. It fails closed when a sample falls in a historical multi-date transition window. The 15-minute grid is a detection strategy, not a proof that arbitrary unmodelled discontinuities cannot occur; reduce it for especially dense boundary regions or add source-specific boundaries.

## Birth-clock alternatives

New module: `tools/timing_tests/ziwei_clock_bases.py`.

| Clock basis | Calculation | Interpretation |
|---|---|---|
| `birthplace_civil` | IANA wall time, including DST | Recorded civil clock |
| `birthplace_standard` | IANA wall time with DST removed | Standard-time sensitivity |
| `local_mean_solar` | UT1 + longitude × 4 minutes | Local mean solar time |
| `local_apparent_solar` | Local mean solar time + equation of time | True/apparent solar-time sensitivity |
| `beijing_utc8` | Fixed UTC/UT1 +8 reference | Reference-clock comparison |
| `explicit_fixed_offset` | Caller-supplied offset | Historical/source-specific clock |

Local apparent solar time uses Swiss Ephemeris `time_equ` with the pinned pyswisseph 2.10.3.2. The function returns LAT−LMT. The code accepts either UTC (converted through Swiss Ephemeris to UT1) or an explicitly labelled UT1 input. IANA civil/standard modes require UTC; they are not substitutes for historical Beijing LMT. Beijing's 116°25′E mean-solar clock is exactly +7:45:40 relative to UT1.

The NOAA fractional-year equation-of-time approximation used by a reviewed modern Zi Wei implementation was compared with Swiss Ephemeris at 2,400 designed noon samples (12 dates per year, 1901–2100): maximum absolute difference 52.13 seconds, mean absolute difference 18.86 seconds. This is a bounded algorithm comparison, not a guarantee at every time of day.

## Existing Zi Wei implementation scan and source interpretation

The [Truhkc open-source engine](https://github.com/Truhkc/ziwei-doushu_Boi-toan/tree/908f6db6) (MIT code licence) documents true-solar-time handling. Inspecting the actual code path narrows that claim:

- `lib/ziwei/share.ts` `formToBirthInfo` (lines 40–59) computes the chart time using longitude correction relative to the standard meridian. It does not call the equation-of-time helper.
- `lib/ziwei/true-solar-time.ts` (lines 77–129) separately implements a NOAA-style equation-of-time helper.
- `lib/ziwei/clock-adjust.ts` asks the user to apply historical/DST correction manually; `dst-cn.ts` contains a fixed China DST table.

Therefore the chart form's operative correction is local **mean** solar time, while a separate helper computes apparent solar time. The README's broad “true solar time” label should not be treated as proof that its chart-generation path adds the equation of time. This scan is a comparator, not an adopted authority or copied implementation.

The public-domain [紫微斗數全書, Volume III](https://zh.wikisource.org/wiki/紫微斗數全書/卷三) distinguishes the two halves of Zi hour: the earlier half belongs to the previous-night Hai, the later half to the current-day Zi, and mentions using a 羅經 when weather prevents a clear observation. This supports a split-Zi timing issue, but does **not** explicitly prescribe longitude correction, the equation of time, or a universal true-solar-time rule. Same-day/next-day late-Zi conventions and civil/mean/apparent clock bases therefore remain separate research arms.

## 2057 new moon: issued date and ephemeris forecast remain split

The 1901–2100 daily audit still finds 30 consecutive provider disagreements, all from 2057-09-28 through 2057-10-27. This is one near-midnight new moon, not 30 independent errors.

- The HKO's currently published [2057 conversion table](https://www.hko.gov.hk/en/gts/time/conversion.htm) puts the ninth lunar month's first day on **September 28**. The [ChineseZodiac dataset v1.0.0](https://chinesezodiac.com/data/chinese-calendar) also gives September 28 and says its daily rows agree with HKO.
- On September 28, sxtwl 2.0.7 says lunar 9/1; lunar-python 1.4.8 says 8/30. On September 29, sxtwl says 9/2; lunar-python says 9/1. Thus sxtwl agrees with the current HKO/issued-date witness; lunar-python is one day later.
- The ChineseZodiac dataset's Meeus estimate is 15:59:57 UTC (three seconds before Beijing midnight), giving September 28. Its independent DE440 recalculation would put the new moon on the next day. Our Swiss Ephemeris Moshier calculation is 16:00:35 UTC; Twelvera's DE442 result is 16:00:44 UTC, both after Beijing midnight and favouring September 29.
- HKO explicitly warns that future moon/solar-term calculations can be uncertain by a few minutes and that a one-day date difference can result. The published 2057 table is a forecast, not a final issued almanac.

**Disposition:** Keep two separate claims: the currently published issued-calendar date is September 28; the later modern ephemeris calculations favour September 29. Do not let either claim overwrite the other. Recheck the HKO table when the 2057 official almanac is issued. The [Moshier diagnostic](../../tools/timing_tests/ziwei_newmoon_diagnostic.py) and the two-provider fixtures make this discrepancy reproducible.

## Verification

- Historical meridian tests cover the 1901–1913 issued-date UTC+8 rule versus apparent-solar reconstruction, the 1912/1913/1979 issued Zhongqi date labels and their unchanged Zi Wei boundaries, the 1914, 1916 and 1920 near-midnight lunar-month starts, 1917/1927/1928 solar-term dates, the 1914/1929 transition windows, and explicit UT1/UTC rejection.
- Clock tests cover civil versus standard time during DST, longitude-only mean solar time, equation-of-time apparent solar time, late-Zi day rollover, Beijing LMT and UT1/UTC conversion.
- The 1901–2100 daily audit remains: 73,057 dates, zero day-pillar disagreements, 30 lunar-date disagreements in the single 2057 event, zero hour-bin disagreements, 240 direct second-witness hour-formula checks and 2,448 solar-term boundaries.
- The NOAA/Swiss EOT comparison is reproducible with `tools/timing_tests/ziwei_equation_of_time_comparison.py`: 2,400 samples, 52.13 s maximum and 18.86 s mean absolute difference.
- The complete repository suite passed: **636 tests** under the Python 3.12.3 project virtual environment. Repository audit: **0 errors, 4 existing warnings** (three hosted GitHub controls unverified and missing repository licence); active-repository preflight, Python compilation, changed-document relative links and `git diff --check` passed.
- The new axis interval adapter tests separate local-mean late-Zi and calendar midnight, DST transitions, Li Chun boundaries, historical transition ambiguity and duration conservation. Its 15-minute grid is only a detection grid; detected transitions are bisected to microsecond resolution.
- All source and clock variants are kept separate; no personal chart, event scoring or predictive claim is included.

## Prior-work scan and reuse decisions

| Existing public capability | What it already supplies | Decision |
|---|---|---|
| sxtwl==2.0.7 | Chinese lunar date, Ganzhi, solar terms and hour pillars | Keep as one pinned witness; do not reimplement the calendar tables |
| lunar-python==1.4.8 | Independent lunar date, solar-term and hour-pillar calculations | Keep as a second witness; retain its 2057 disagreement |
| Swiss Ephemeris / pyswisseph==2.10.3.2 | UTC→UT1 conversion, equation of time and apparent solar time | Reuse its time_equ; do not write a new ephemeris |
| IANA zoneinfo | Modern birthplace civil time and DST | Use only where historical zone data is meaningful; do not infer pre-1972 Chinese local clocks from it |
| ChineseZodiac open calendar v1.0.0 | 1901–2100 daily issued-date data, lunar-month/new-moon and solar-term files; CC BY 4.0 | Full 73,049-day audit: matches sxtwl on all compared fields, including solar-year pillars; lunar-python differs only in the 2057 new-moon month; do not copy the dataset |
| HKO conversion tables | Independent 1901–2100 Gregorian/lunar date table | Retain as external test evidence; do not redistribute its table |
| Truhkc Zi Wei engine | Longitude-only mean-solar chart path, plus a separate EOT helper | Use as an implementation comparator, not a source authority |

The novel work here is the composition layer: keeping the birth hour clock independent from the lunar-calendar date meridian, preserving source-issued date labels separately from astronomical instants, and carrying the clock/date axes into interval states without double-applying offsets.

## Remaining work

1. Recover source-backed historical birthplace civil-time standards by region. Beijing almanac LMT is not a universal historical China time zone; IANA Asia/Shanghai does not substitute for the 1914–1928 calendar meridian.
2. Extend the third-witness audit to the remaining source-defined calendar systems and preserve differences between issued calendar dates, astronomical instants and modern time-zone histories.
3. Continue source-specific annual/month/day/hour outcome clauses, then bind them to the frozen private evaluation protocol. Personal evidence and individual scores remain outside this public repository.
4. Recheck the 2057 calendar after HKO publishes the final year-specific almanac.

## Historical birthplace civil-time standards

Birthplace civil-time recovery is now tracked separately from calendar-meridian and solar-correction variants. See [China historical birthplace civil-time standards](china-historical-civil-time-standards-20261212.md). The new registry preserves multiple jurisdiction/institution candidates and must be consulted before treating an IANA pre-1970 zone as a historical birth-clock fact.

## Quanshu ten-ke Zi-hour source alternative

The Vol. III passage “論人生時要審的確” (lines 241–245) says the Zi hour has ten ke and assigns one portion to the previous-night Hai side and the other to the current-day Zi side. This is separately registered in [the classical outcome/timing registry](ziwei-classical-outcome-rules-20261212.md). The text's ten-ke unit has not been converted to modern minutes and is not assumed equivalent to the project's same-day/next-day late-Zi software options.
