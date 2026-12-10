# Zi Wei: annual star families and civil-date/virtual-age bridge

Task: astro-research-timing-method-coverage-20261206; continuation of [additional Jaimini periods](jaimini-additional-periods-20261210.md) and [Zi Wei source map](ziwei-source-map-20261207.md). Generic calculations only; no personal records or event labels, no predictive validation.

## Source and rule boundaries

- Modern placement witnesses: [iztro placement manual, sections 43–45](https://docs.iztro.com/zh_TW/learn/setup) and [NCC placement manual, annual stars](https://www.ncc.com.tw/fate/paleo/gv/gv_15.htm). Both specify twelve Year-front and twelve General-front placements. They are parallel modern witnesses, not independent ancient critical editions.
- [iztro configuration](https://docs.iztro.com/en_US/posts/config-n-plugin) and [horoscope-period documentation](https://docs.iztro.com/en_US/posts/horoscope) distinguish natal stem/branch year, horoscope stem/branch year and virtual age. The standard nominal age uses lunar-year difference plus one; its lunar-birthday comparator is a separate algorithm, not implemented here.
- [Hong Kong Observatory year-boundary explanation](https://www.weather.gov.hk/en/education/astronomy-and-time/time-service/00506-what-year-is-it-today.html) distinguishes official Lunar New Year from the Li Chun convention used in astrology. [HKO February 2018 calendar](https://www.hko.gov.hk/en/gts/astron2018/files/2018cal02.pdf), page 1, was visually inspected: Lunar New Year February 16; Li Chun February 4 05:28 Hong Kong time (minute resolution). [HKO time convention](https://www.hko.gov.hk/en/gts/astronomy/Solar_Term.htm) is UTC+8. No claim that either software is exact astronomical truth.
- [Classical Zi Wei text with parallel commentary, lines 96–102](https://ziwei.ist/en/learn/classics/anshen-ming-li) identifies Parents/Siblings starts, minor-limit branch direction and childhood assignments. [Modern palace direction explanation](https://zhizhou.app/zh-tw/method/ziwei-daxian) explicitly identifies forward as increasing branch and the named palace order as reverse branch order. [Alternative modern teaching](https://shindan-note.com/ziwei/learn/decades-years/) gives the same direction. These distinguish start-palace variants from progression direction.
- [Taiwan Zi Wei association childhood teaching](https://qqqtseng.pixnet.net/blog/posts/9442758356) defines the bounded pre-major childhood limit, ending *before* bureau age. [Classical parallel commentary lines 101–102](https://ziwei.ist/en/learn/classics/anshen-ming-li) also preserves the extended age-15 mnemonic; its intermediate ages remain unresolved. A similar [Qizheng childhood verse in Xingxue Dacheng VII](https://zh.wikisource.org/zh/星學大成_(四庫全書本)/卷07) belongs to a different tradition and is not automatically imported.

## Placement families

The annual Year-front sequence starts with 歲建 at the current year branch. General-front starts at Horse for Tiger/Horse/Dog; Rat for Monkey/Rat/Dragon; Rooster for Snake/Rooster/Ox; Rabbit for Pig/Rabbit/Goat. In both cases advance one branch per named star. Rat=0. The two twelve-star sequences are separate outputs, mapped to natal palaces via the explicit inverse permutation.

Year-front overlaps the older four-flying-star witness at several positions. Preserve names and source scope: 官符 is not silently identified with the classical transcription's 官府 merely because the branch coincides. No pooling, no automatic equal weighting, no event interpretation. The older annual auxiliary stars remain available separately. The natal Doctor/Longsheng cycles are not annual families.

The bounded childhood arm returns Life, Wealth, Health, Spouse, Fortune as applicable at ages 1 through bureau-minus-one; it never extrapolates the classical age-15 mnemonic. Career (age six in the mnemonic) is outside this modern pre-major range for all five bureaus.

## Corrected decade progression

The previous engine selected the right first palace for each direction but incremented the **palace index**, not the **Earthly Branch**. Conventional palace index order Life, Siblings, ... Parents runs opposite the branch sequence. For a Yang male and a conventional reversed mapping, the literal adjacent-palace variant now starts Parents and advances to Fortune, rather than returning to Life. The modern Life-start comparator advances Life to Parents. Reverse cases mirror these. This is a coordinate bug correction, not a new school or fit-based choice.

Default `branch_order` walks branches from the selected starting palace and maps back to palace indexes. `legacy_palace_index` reproduces earlier arithmetic solely for audit/reproduction. The output records progression identity. Existing synthetic identity-map tests alone could not reveal the bug. All 12 Life branch rotations × four sex/polarity combinations × two starting variants × 12 decades (1,152 positions) are exercised with a conventional reversed mapping.

## Civil-date bridge

`ziwei_calendar.py` takes explicit offset-aware instants and one labeled year-boundary witness. Supply three independent modes: age year, natal Gan-Zhi year, annual Gan-Zhi year. Each has Lunar New Year or exact Li Chun. Lunar New Year is the documented normal age convention; Li Chun age is a declared experimental boundary sensitivity, not claimed standard Zi Wei. Nominal age = target age-year label minus birth age-year label plus one. Stem/branch indices derive independently from the 1984 Jia-Zi anchor.

Lunar New Year uses the supplied civil-zone midnight on the UTC+8 reference lunar date; choosing a non-UTC+8 zone is an explicit convention sensitivity, **not** a recomputation of lunar months from local astronomy. Li Chun is the absolute UTC-equivalent instant. Date-only inputs can return both possible labels when a solar term splits the declared civil day. Invalid/ambiguous midnight and missing year records fail explicitly. A date-only label set is not a full event interval-scoring adapter.

The pinned boundary provider uses sxtwl==2.0.7 and lunar-python==1.4.8 separately for 1901–2100. These are two software implementations, not necessarily statistically independent astronomical methods. Do not average their term instants. The snapshot binds calendar coordinates into the prior major/minor/Tai Sui and annual-star calculators; upstream lunar month, hour, bureau and palace permutation remain supplied chart facts, and must be rebuilt coherently if the natal convention changes.

## Verification

- 32 focused Zi Wei tests passed, including 13 additions for the two annual families, bounded childhood, exact calendar crossings, all eight independent mode combinations, date-only ambiguity, two pinned witnesses and corrected decade branch progression.
- All 562 repository unit tests passed in an isolated Python 3.12 environment with the pinned calendar witnesses, numpy, scipy, pyswisseph and openpyxl installed. No private inputs. Repository audit: 0 errors, 4 existing warnings (three hosted controls unverified and missing declared license). No merge or release.
- Generic 1901–2100 sweep: 200 years, no Lunar New Year date disagreement; all 200 Li Chun instants differ, maximum absolute difference 53.991302 seconds (2050), none above 60 seconds. 1,600 assertions at each witness's exact boundary and immediately before it passed (two modes, two witnesses, 200 years). The 2018 minute reference agrees within 60 seconds with both software witnesses. The sweep verifies consistency and sensitivity, not historical ephemeris accuracy or predictive power. It tested Lunar New Year dates and Li Chun instants, not every daily lunar month/day; the later full daily audit records a 30-day near-midnight disagreement in 2057 (see [civil calendar and interval checkpoint](ziwei-civil-calendar-intervals-20261210.md)).

## Next

Complete year-stem-dependent annual transformations and mobile stars with source-separated tables and natal star-to-palace binding; compare classical and modern readings, including the provisional annual Lu/Yang/Tuo stem rule. Extend coherent lunar-date/hour and leap-month policies upstream, then exact annual/monthly boundaries into generic interval scoring. The lunar-birthday age comparator and extended childhood sequence remain open. Private inputs and event scoring stay outside this public branch; earlier private-operation blockers unchanged.
