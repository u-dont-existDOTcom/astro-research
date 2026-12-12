# China: historical birthplace civil-time standards

**Status:** source-backed regional evidence register; first archival expansion
**Scope:** the clock actually used for a birth-time record, not the Zi Wei calendar meridian and not a solar-time correction.

## Main conclusion

There was no single Chinese civil-time offset across all regions and periods. A birthplace/date lookup must distinguish:

1. legal or administrative civil time;
2. port, customs, telegraph and railway time;
3. observatory/time-signal time;
4. occupation or wartime-authority time;
5. provincial or local civil standards;
6. customary local time, including Xinjiang's continuing UTC+06 / Beijing UTC+08 dual-clock practice;
7. local mean/apparent solar time where no reliable civil standard is documented.

The existing birthplace_civil/IANA path must not be treated as historical truth before 1970. IANA's own asia file says much pre-1970 evidence is uncertain, and explicitly says there are no good records for Xinjiang before 1986. The project therefore records multiple candidates and does not silently choose one.

**Important separation:** the meridian used by an almanac or Zi Wei calendar is not automatically the civil clock used by a hospital, household, railway station, or birth register.

## High-level chronology

| Period / regime | Relevant clock candidates | Practical status |
|---|---|---|
| Before 1900, mainland China | Local city/institution time; local mean or apparent solar time | No single nationwide civil standard. |
| 1883 onward, Xujiahui/Shanghai observatory | 120°E time signal (+08:00) documented for the observatory; IANA separately records Shanghai LMT (+08:05:43) before 1901 | Two distinct contexts; neither proves every Shanghai birth record used the same clock. |
| From 1900, customs use | UTC+08:00 reported as the common time for Chinese Customs | A customs milestone; not identical to the 1902 wider coastal standardization. |
| 1902 onward, coastal ports and connected corridors | China Coast/Customs time at 120°E, UTC+08:00 | Regional standard, not nationwide. |
| 1918 proposal / 1919 retrospective dating | Five-zone system proposed by the Central Observatory; a 1938 Guangxi government monograph dates the establishment to 1919 | The exact proposal/effective distinction is preserved. |
| 1939–1945, government-controlled wartime territory | Temporary national Longshu standard, UTC+07:00 | Not uniform across occupied areas, concessions, liberated regions or institutions. |
| 1932–1936, Manchukuo | UTC+08:00 (120°E) | Supported by a decree/almanac-based 2018 study. |
| 1937–1945, Manchukuo | UTC+09:00 (135°E), effective 1937-01-01 | Separate 1936 regulation. |
| 1933–1942, Guangxi | Provincial standard at 110°E, UTC+07:20 | Separate from the national Longshu UTC+07:00 zone. |
| From 1942-11-01, Guangxi | 120°E, UTC+08:00 | A dated note in the scanned monograph reports this change; its insertion/edition provenance needs confirmation. |
| 1945–1949 | Five-zone framework restored; boundaries modified in 1948; some western cities retained Longshu time | Local clock use remained uneven. |
| 1949–1950 transition | “Beijing Time” first broadcast as a time label; an apparent-solar-time arm of UTC+07:56 is reported but disputed | Do not assume the first broadcast already meant a stable UTC+08 clock. |
| 1950–1953 | City-by-city convergence on 120°E time | No single national effective date is established here. |
| 1954 onward | 1954 Chinese Astronomical Almanac reportedly says all China except Xinjiang and Tibet used 120°E standard time | Stronger nationwide evidence, with regional exceptions. |
| Tibet, early PRC period | Tibetan local time UTC+06:00 until 1959 | Exact transition date within 1959 unresolved. |
| Xinjiang, 1969 onward | Province-wide Beijing Time directive from 1969-07-01; Urumqi Time instructions from 1975; province-wide Urumqi Time from 1986-02-01 | Two clock systems continued to coexist in practice and in institutional use. |
| Mainland China, 1986–1991 | Seasonal DST, normally +01:00 during published periods | Western-region work-schedule exceptions and Xinjiang dual clocks prevent a universal overlay. No mainland DST from 1992. |

## The five-zone schemes: preserve the competing witnesses

The 1918 proposal, the 1939 wartime policy, and the post-1945 restoration are not one uninterrupted, uniformly observed civil-time system.

| Zone | Meridian / offset in the common 1918 arm | Alternative in the 1938 Guangxi source | Geographic description |
|---|---:|---:|---|
| Kunlun | 82.5°E / UTC+05:30 | Same | Far-western Xinjiang/Tibet |
| Huizang (1918 name) | 90°E / UTC+06:00 | Same | Xinjiang/Tibet |
| Longshu | 105°E / UTC+07:00 | Same | Central/western interior |
| Zhongyuan | 120°E / UTC+08:00 | Same | Eastern/coastal region |
| Changbai | 127.5°E / UTC+08:30 | 125°E / UTC+08:30 printed; 125°E arithmetic gives UTC+08:20 | Northeast |

The 127.5°E / +08:30 Changbai arm is supported by the 1922 Shenbao article, later historical summaries and IANA's source notes. The 1938 official Guangxi government monograph instead prints 125°E and separately states UTC+08:30 while describing it as one of the two half-hour zones. Arithmetic from 125°E yields UTC+08:20. The registry preserves both the source-printed +08:30 and the arithmetic-derived +08:20 as separate arms rather than silently reconciling the discrepancy.

The same 1938 book says the Central Observatory established the five-zone system in Minguo 8 (1919); Xinhua and Feng Lei date the proposal to 1918. The registry therefore distinguishes the 1918 proposal from the 1919 retrospective dating.

### Phase distinctions

- **1918/1919:** five-zone national plan; practical adoption was uneven and IANA says it was mainly observed in coastal areas.
- **1939:** a temporary national Longshu (+07:00) standard was used in much government-controlled territory. Occupation authorities and local administrations produced exceptions.
- **1945:** the five-zone framework was restored after the war.
- **1948:** zone boundaries were revised. The project registry records the framework but does not yet have complete city-by-city adoption dates or geospatial polygons.

## Region-specific findings

### Mainland coast, Shanghai and railway corridors

- The 1938 Guangxi government monograph reports UTC+08:00 as the common Customs time from 1900. Feng Lei's 2025 study dates Hart's wider coastal standardization to 1902. These may represent an initial customs-use milestone and a later broader port standardization; the project keeps both.
- Shanghai's Xujiahui observatory had a 120°E time signal from 1883. That observatory fact must be kept separate from the local mean time recorded by IANA for Shanghai before 1901.
- Feng Lei's study documents railway and telegraph standardization in the 1930s. Railway timetable time is not automatically the clock used by nearby households or birth registers.
- IANA records a 1919 Shanghai/Tianjin summer-time trial and several Shanghai clock changes in 1940–1949. Shanghai is especially complicated because different authorities controlled different districts and some institutions did not shift clocks.

### Harbin and the Chinese Eastern Railway

Wu Pengyu's 2026 article identifies **Harbin Time** as a distinct Chinese Eastern Railway standard introduced after the railway opened in 1903 and rapidly abolished after Manchukuo's establishment in 1932. It documents coexistence with other standards and several time-difference adjustments, using multilingual travel guides, timetables, maps and newspapers.

The accessible abstract does not provide exact numeric offsets or transition dates. A contemporaneous April 1926 Bradshaw railway guide does give a relative comparison: Chinese Eastern Railway Time was 1 hour 23 minutes ahead of South Manchuria Railway Time. It does not provide an absolute UTC offset in that passage, and the relation must not be converted into one without another clock anchor. Older time-zone database snapshots contain an +08:30 candidate for part of 1928–1932, but current IANA notes warn that some older pre-1970 records were unreliable. The registry therefore keeps:
- a confirmed existence/period record with **no numeric offset**;
- a low-confidence +08:30 legacy-database candidate;
- the 1926 +01:23 railway-to-railway relation as a separate relative fact;
- no automatic conversion from either.

The next Harbin pass should obtain the full article and extract its primary railway timetable, station-notice and map evidence before freezing numeric offsets.

### Manchukuo and northeast China

The decree/almanac-based 2018 study supports:
- **1932-04-01 onward:** standard meridian 120°E, UTC+08:00;
- a 1936 regulation made the 135°E, UTC+09:00 standard effective **1937-01-01**.

This conflicts with simplified summaries that place +09:00 in 1932. The project follows the study's more specific decree/almanac chronology while retaining the secondary-summary discrepancy.

Do not confuse:
- the five-zone Changbai plan (+08:30 or the 1938 source's +08:20 alternative);
- Manchukuo's 1932–1936 standard (+08:00);
- Manchukuo's 1937–1945 standard (+09:00).

### Guangxi: a separate provincial clock

The official Guangxi government monograph Guangxi Standard Time documents a provincial standard at **110°E, UTC+07:20**, adopted in 1933. It describes a provincial clock/time-signal system: vehicles and vessels operating in the province were instructed to follow the standard, government offices coordinated clocks, and noon signals were used to synchronize local clocks.

This is not the national Longshu zone at 105°E / UTC+07:00. A 1938 book scan contains a prefatory note reporting that Guangxi changed to 120°E / UTC+08:00 from 1942-11-01 for wartime communications. Because the note postdates the book's 1938 title/foreword date, its insertion or later-edition provenance remains unresolved; the registry preserves it as a separate source-reported candidate pending the 1942 order.

### Yan'an / Shaan-Gan-Ning border region

A regional historical report cites a 1945-02-06 Liberation Daily notice establishing Huaxi Standard Time, described as 18 minutes behind Yan'an sundial time and equivalent to Longshu UTC+07:00. The 2026 National Time Service Center paper independently identifies a wartime Yan'an time system.

The original 1945 notice and the exact end date have not yet been retrieved. Treat UTC+07:00 as a well-supported regional candidate, not a fully closed archival record.

### Beijing Time, 1949–1954

- The first Beijing Time radio call is reported on 1949-09-28; the earliest written use found by Guo Qingsheng is reported on 1949-10-07.
- A 1949 apparent/true-solar-time implementation of approximately GMT+07:56 is reported from two sources in Guo's 2003 article, but Guo himself reportedly doubts whether it was implemented. IANA preserves the doubt.
- Xi'an is reported to have announced a change from Longshu to Beijing Time effective 1949-11-03. Chengdu issued a local time-change instruction in January 1950.
- For most other cities, convergence on 120°E time was gradual during 1950–1953.
- The 1954 Chinese Astronomical Almanac is reported to state that the whole country except Xinjiang and Tibet used the 120°E standard.

The registry therefore separates the 1949 “Beijing Time” label, the disputed +07:56 apparent-solar candidate, city-specific transition records, gradual 1950–1953 adoption, and the stronger 1954 nationwide almanac statement.

### Xinjiang and Tibet

**Xinjiang**
- A 1969-06-09 regional notice put Beijing Time into effect province-wide from 1969-07-01.
- A 1975-04-07 notice prescribed Urumqi Time for government, factory, mine, business and school work schedules from 1975-05-01, while exempting military, railway, civil aviation, postal and telecommunications services. Implementation was poor.
- A 1977-06-10 notice reiterated Urumqi Time for work and meeting schedules across the province.
- From 1986-02-01, Urumqi Time became the province-wide default; Beijing Time was to be stated explicitly when used.
- Both Beijing Time (+08:00) and Xinjiang local time (+06:00) continued to be used. During the 1986–1991 DST period, four clock bases could coexist: Beijing +08/+09 and Xinjiang +06/+07.

**Tibet**
- IANA records Tibetan local time at UTC+06:00 until 1959, then Beijing Time.
- The source is a maintainer note citing a memoir and correspondence, not a retrieved civil-time decree.
- The exact switch date within 1959 is not established.

### Hong Kong

- The Hong Kong Observatory began astronomical time service in 1883.
- Before standard time, the local-mean-time approximation at the Observatory longitude is UTC+07:36:41.7.
- Hong Kong standard time became GMT+08:00 on 1904-10-30; the time basis changed to UTC in 1972.
- The detailed wartime sequence includes a +09:00 summer interval in 1941, a +08:30 Hong Kong Winter Time interval, then Japanese/Tokyo +09:00 from 1941-12-25 through the postwar transition.
- The Observatory's official table records later summer time in 1946–1979, with 1942–1945 as year-round wartime summer time.

### Macau

The archival compilation records:
- GMT+08:00 from 1904-10-30;
- Japanese/Tokyo time +09:00 from 1941-12-22;
- +10:00 summer time in selected 1942–1943 periods;
- return to +08:00 on 1945-10-01;
- seasonal summer time in 1946–1976 and 1979, but not every year from 1946–1979.

One 1942 DST transition remains disputed: the compilation reads the original decree as 17 October, while IANA's data uses 17 November. The registry leaves this unresolved pending a fresh inspection of the original gazette image.

### Taiwan

Taiwan had its own colonial and postwar time history:
- UTC+08:00 from 1896;
- UTC+09:00 from 1937-10-01;
- back to UTC+08:00 from 1945-09-21;
- separate DST periods in 1946–1961, 1974–1975 and 1979.

Do not apply mainland PRC DST rules to Taiwan.

## Daylight-saving overlays

The mainland PRC used DST in 1986–1991. The registry stores the dates separately from the base UTC+08:00 standard:

| Year | Start | End |
|---:|---|---|
| 1986 | 4 May | 14 September |
| 1987 | 12 April | 13 September |
| 1988 | 17 April | 11 September |
| 1989 | 16 April | 10 September |
| 1990 | 15 April | 16 September |
| 1991 | 14 April | 15 September |

The 1987 State Council General Office notice says southwest and northwest regions should preserve their time system and adjust work schedules instead. Xinjiang's local/Beijing dual-clock practice further prevents a universal +01:00 assumption. Mainland DST was suspended from 1992.

Hong Kong, Macau and Taiwan have independent DST histories; they are separate overlays in the data registry.

## Birth-time conversion policy

1. Identify the actual jurisdiction and locality, not just “China.”
2. Identify the clock context if possible: civil/government, port/customs, railway, observatory, occupation, provincial, local/customary, or traditional solar/shichen.
3. Query broad candidates with rules_for_region(region, year), exact documented base-clock boundaries with rules_for_date(region, date), and possible DST overlays with dst_overlays_for_date(region, date) in tools/timing_tests/china_historical_civil_time.py. DST transition dates are marked as requiring time-of-day evidence; no offset is applied automatically.
4. Preserve every applicable candidate. Do not choose one merely because it matches a chart or event.
5. Apply a DST overlay only when the actual clock used by the record is known to have observed it.
6. Only after identifying the recorded clock standard should the calculation compare local mean solar time, apparent solar time and the project's calendar-meridian variants.
7. For pre-1970 births, do not treat a modern IANA zone as a definitive historical civil-time source.

The helper returns all candidate records; it intentionally has no “resolve one offset” function. Date-level filtering still does not resolve time-of-day transitions or prove which institution-specific clock a birth record used.

## Unresolved archival work

- City-by-city boundaries and actual adoption for the 1918/1919, 1939 and post-1945 five-zone systems.
- Which Changbai meridian (125°E or 127.5°E) was operational in each locality and period.
- Harbin Time numeric offsets and exact transitions from the 1903–1932 railway records.
- Original 1933 Guangxi standard-time order and the 1942-11-01 change order; resolve the later-note provenance in the scanned monograph.
- Original Xi'an and Chengdu 1949–1950 local time-change notices.
- Exact Xinjiang institutional use and DST practice, and the source documents behind the 1969/1975/1977/1986 notices.
- Exact Tibetan UTC+06 to Beijing UTC+08 transition date in 1959.
- Original 1945 Yan'an Huaxi-time notice and its end date.
- Original Macau 1942 DST decree image to settle 17 October vs 17 November.
- Shanghai district/institution clock histories in 1940–1949.
- Exact 1949–1950 transition from the disputed +07:56 apparent-solar calls to fixed UTC+08:00.

## Source register

- [National Time Service Center: history of Beijing Time](https://english.ntsc.cas.cn/newsroom/sr/202108/t20210811_277972.html) — official historical account.
- [Xinhua: 中国曾经有五个时区](https://www.xinhuanet.com/politics/2015-06/01/c_127863492.htm) and [“北京时间”是怎么来的](https://www.xinhuanet.com/politics/2015-10/28/c_1116958394.htm) — historical syntheses; use alongside contemporary documents.
- [封磊, 从子午炮到标准钟：近代中国城市公共标准时计的引入与设置](https://www.aisixiang.com/data/163684.html) — 2025 historical research.
- [IANA tzdb, asia](https://data.iana.org/time-zones/tzdb/asia) — technical history and explicit uncertainty notes.
- [IANA tz mailing-list discussion, March 2014](https://lists.iana.org/hyperkitty/list/tz@iana.org/2014/3/?page=2) — correspondence quoting Guo Qingsheng's work and local time-change notices.
- [Guangxi provincial-government monograph, 廣西標準時](https://upload.wikimedia.org/wikipedia/commons/7/7e/NLC416-08jh009955-8845_%E5%BB%A3%E8%A5%BF%E6%A8%99%E6%BA%96%E6%99%82.pdf) — 1938 government publication; pages 5 and 7 describe national-zone and provincial-time history.
- [申報, 1922-05-01](https://zh.wikisource.org/zh-hant/%E7%94%B3%E5%A0%B1/1922/05/01) — contemporary five-zone report, including the 127.5°E Changbai variant.
- [Wu Pengyu, An Initial Exploration of Harbin Time (1903–1932)](https://kiss.kstudy.com/Detail/Ar?key=4236703) — 2026 scholarly article; accessible abstract inspected.
- [Bradshaw railway guide, April 1926](https://sjk.se/wp-content/uploads/bibl/at/BradCont_192604/01_Direct.pdf#page=30) — contemporaneous railway guide; records a relative 1h23 difference between Chinese Eastern and South Manchuria Railway time, not an absolute UTC offset.
- [朱文哲, “传统”的异化：伪满洲国时宪书时间秩序的构造](https://www.krzzjn.com/uploadfile/2020/1127/20201127105233932.pdf) — 2018 research article citing Manchukuo decrees and almanacs.
- [Hong Kong Observatory: Summer Time](https://www.hko.gov.hk/en/gts/time/Summertime.htm) — official seasonal history.
- [Macao Meteorological and Geophysical Bureau: time system](https://www.smg.gov.mo/en/subpage/48/page/22) — official time-service page; archival compilation cross-checks earlier gazettes.
- Project Armillary, historical time-zone compilation for China/Hong Kong/Macau/Taiwan — [project site](https://projectarmillary.com/).
- National Museum of Taiwan History historical time-zone account — official museum source; see the source ID in the JSON registry.

**Privacy:** this document contains only public historical source research. No personal birth records, interviews, or private outcome evidence were used or published.
