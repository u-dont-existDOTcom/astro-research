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

Wu Pengyu's 2026 article identifies **Harbin Time** as a distinct Chinese Eastern Railway standard introduced after the railway opened in 1903 and rapidly abolished after Manchukuo's establishment in 1932. Its accessible abstract confirms multiple adjustments but does not provide their numeric offsets. The primary-source recovery now establishes several dated relations without pretending that one offset applied continuously:

- JACAR records document a one-hour advance from 1917-07-16 and restoration of the original Harbin local standard from 1918-01-11. Neither record supplies the base UTC offset.
- A 1919 JACAR railway timetable places Harbin time 90 minutes ahead of Irkutsk time. This is a relative comparison, not evidence of daylight-saving time.
- The 1924 *Manchuria Travel Guide* states Harbin-time places were 26 minutes ahead of China time, itself one hour behind Japan/Korea time.
- The 1925 national railway timetable transcription independently places Harbin time 34 minutes behind Japan/Korea time and 26 minutes ahead of South Manchuria/China-coast time. With Japan/Korea UTC+09:00, this supports UTC+08:26 for the 1924/1925 editions.
- The 1926 Bradshaw guide gives a different relative relation: Chinese Eastern Railway Time was 1 hour 23 minutes ahead of South Manchuria Railway Time. The same page says Japan time south of Antung was one hour ahead of “Manchurian and Chinese Time”. If those two South Manchuria labels refer to the same clock, the conditional implication is UTC+09:23; the guide does not explicitly establish that equivalence.
- Older time-zone database snapshots retain a low-confidence +08:30 candidate for part of 1928–1932. Current IANA notes warn that some older pre-1970 entries were unreliable.
- JACAR records the 1932 unification sequence: general Manchukuo time based on Xinjing from April 1, implementation in the Harbin-centered area from November 15, and the Chinese Eastern Railway change at midnight on November 17.
- The 1937 Manchukuo almanac uses the 135°E meridian; the 2018 historical study reports the associated regulation as issued in August 1936.

The registry therefore separates absolute anchors, relative-only relations, conditional derived candidates and low-confidence legacy database candidates. It has no automatic Harbin offset selector. The secondary claim of a separate 1919 Harbin summer-time period remains unconfirmed by a primary record and is not implemented as a confirmed overlay.

### Manchukuo and northeast China

The 2018 historical study cites State Council Order No. 4 in *Manchukuo Government Gazette* No. 2 (1932-04-15, p. 7). It quotes the requirement that administrative office hours be unified and Xinjing time adopted, and identifies the standard meridian as **120°E / UTC+08:00** from **1932-04-01**. JACAR record B04011418700 independently documents the April 1 announcement and the later Harbin/CER implementation dates.

The 2019 study of Manchukuo astronomical almanacs independently confirms Xinjing as the reference location and a change from **120°E to 135°E beginning with the 1937 almanac**. The 2018 study reports an August 1936 regulation effective 1937-01-01, but the original regulation image has not yet been inspected. Treat the 1937 almanac meridian as verified; keep the exact legal instrument's provenance open.

This conflicts with simplified summaries that place +09:00 in 1932. The project follows the decree/almanac chronology while retaining the conflicting secondary-summary claim.

Do not confuse:
- the five-zone Changbai plan (+08:30 or the 1938 source's +08:20 alternative);
- Manchukuo's 1932–1936 government/almanac standard (+08:00);
- Manchukuo's 1937–1945 government/almanac standard (+09:00);
- Harbin's earlier institution-specific Chinese Eastern Railway clock.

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
- Harbin: absolute numeric offsets outside the 1924/1925 +08:26 editions; the 1917/1918 records establish only a one-hour relative change, and the 1919 timetable only a +90-minute Harbin/Irkutsk relation.
- Harbin: whether the secondary 1919 summer-time chronology is correct; the conditional 1926 +09:23 interpretation; the low-confidence 1928–1932 +08:30 candidate; and the practical non-railway clock used by Harbin residents during the 1932 overlap.
- Original Manchukuo 1936 regulation changing the standard meridian to 135°E; the 1937 almanac itself confirms the meridian but the legal instrument image remains to be inspected.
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
- [IANA tz mailing-list discussion, March 2014](https://lists.iana.org/hyperkitty/list/tz%40iana.org/2014/3/?page=2) — correspondence quoting Guo Qingsheng's work and local time-change notices.
- [Guangxi provincial-government monograph, 廣西標準時](https://upload.wikimedia.org/wikipedia/commons/7/7e/NLC416-08jh009955-8845_%E5%BB%A3%E8%A5%BF%E6%A8%99%E6%BA%96%E6%99%82.pdf) — 1938 government publication; pages 5 and 7 describe national-zone and provincial-time history.
- [申報, 1922-05-01](https://zh.wikisource.org/zh-hant/%E7%94%B3%E5%A0%B1/1922/05/01) — contemporary five-zone report, including the 127.5°E Changbai variant.
- [Wu Pengyu, An Initial Exploration of Harbin Time (1903–1932)](https://kiss.kstudy.com/Detail/Ar?key=4236703) — 2026 scholarly article, DOI [10.35982/jcs.115.24](https://doi.org/10.35982/jcs.115.24); accessible abstract inspected.
- [JACAR B12081037400](https://www.jacar.archives.go.jp/das/meta-en/B12081037400) — primary diplomatic record of the 1917-07-16 one-hour advance on the Chinese Eastern and Ussuri railways.
- [JACAR B12081039400](https://www.jacar.archives.go.jp/das/meta-en/B12081039400) — primary diplomatic record of the 1918-01-11 restoration of the original Harbin local standard.
- [JACAR B12081048900](https://www.jacar.archives.go.jp/das/meta-en/B12081048900) — primary 1919 Manzhouli–Chita timetable with Harbin/Irkutsk relative times.
- [満洲旅行案内 (1924), NDL scan, viewer page 32](https://dl.ndl.go.jp/pid/952900/32) — primary printed guide; printed p.20 gives Harbin time 26 minutes ahead of China time and identifies the relevant railway/local-clock places.
- [Ouchi & Yamamoto, Japan1925-GTFS (2026)](https://arxiv.org/abs/2612.05050), [dataset](https://zenodo.org/records/23200420) and [time_system_rules.csv](https://github.com/NAIST-geo-and-lang/japan1925-gtfs/blob/4b72ec8fda76f976db60c3edf89adf68d16ed522/data/tables/time_system_rules.csv) — human-reviewed transcription of the April 1925 national timetable; Harbin is 34 minutes behind Japan/Korea time and 26 minutes ahead of South Manchuria/China-coast time.
- [Bradshaw railway guide, April 1926](https://sjk.se/wp-content/uploads/bibl/at/BradCont_192604/01_Direct.pdf#page=30) — contemporaneous railway guide, printed p. lxxvii; relative +1h23 relation is direct, while +09:23 is only a conditional derivation.
- [JACAR B04011418700](https://www.jacar.archives.go.jp/das/meta-en/B04011418700) — primary diplomatic reports documenting the 1932-04-01 Xinjing-time announcement, Harbin-area implementation on November 15, and CER change at midnight November 17.
- [朱文哲, “传统”的异化：伪满洲国时宪书时间秩序的构造](https://www.krzzjn.com/uploadfile/2020/1127/20201127105233932.pdf) — 2018 historical study citing State Council Order No.4 in the 1932 Government Gazette and the 1935/1937 almanacs.
- [Choi et al., Analysis of Manchuria astronomical almanacs of 1933–1945](https://doi.org/10.1007/s12036-019-9612-3) — 2019 peer-reviewed study; full text inspected; confirms Xinjing as reference location and the 120°E to 135°E almanac-meridian change from 1937.
- [Hong Kong Observatory: Summer Time](https://www.hko.gov.hk/en/gts/time/Summertime.htm) — official seasonal history.
- [Macao Meteorological and Geophysical Bureau: time system](https://www.smg.gov.mo/en/subpage/48/page/22) — official time-service page; archival compilation cross-checks earlier gazettes.
- Project Armillary, historical time-zone compilation for China/Hong Kong/Macau/Taiwan — [project site](https://projectarmillary.com/).
- National Museum of Taiwan History historical time-zone account — official museum source; see the source ID in the JSON registry.

**Privacy:** this document contains only public historical source research. No personal birth records, interviews, or private outcome evidence were used or published.

## 12–13 December extension — Harbin / Chinese Eastern Railway clock history (revised)

The Harbin record is a family of railway and government clock standards, not one continuous offset. The 2026 Wu abstract confirms Harbin Time as a CER standard from 1903 to 1932 and reports multiple adjustments, but it does not provide the absolute offsets. The following distinctions are now source-bound:

| Date / period | Clock evidence | Offset result | Status |
|---|---|---:|---|
| 1903–1932-11-16 | Harbin Time existed as the Chinese Eastern Railway standard | Unknown across the full interval | 2026 scholarly abstract; no continuous absolute offset inferred. |
| 1917-07-16 | Russian Provisional Government order advanced CER/Ussuri clocks by one hour | +01:00 relative to the preceding Harbin standard | Primary JACAR B12081037400. |
| 1918-01-11 | CER restored the original Harbin local standard, one hour slower than the preceding clock | −01:00 relative to the preceding clock | Primary JACAR B12081039400. Neither 1917 nor 1918 record gives an absolute UTC offset. |
| August 1919 | Manzhouli–Chita timetable compares Harbin and Irkutsk time | Harbin +01:30 relative to Irkutsk | Primary JACAR B12081048900. This is a relative zone comparison, not evidence of DST. |
| 1924 guide edition | Harbin-time places are 26 minutes ahead of China time; China time is one hour behind Japan/Korea | UTC+08:26 derived using Japan/Korea UTC+09:00 | Primary NDL guide scan, printed p.20 / viewer page 32. Exact adoption day is unknown. |
| 1925 timetable | Harbin is 34 minutes behind Japan/Korea and 26 minutes ahead of South Manchuria/China-coast time | UTC+08:26 derived using Japan/Korea UTC+09:00 | Human-reviewed transcription of the primary timetable; independently confirms the 1924 relation. |
| April 1926 Bradshaw guide | CER time is 1h23 ahead of South Manchuria Railway Time; Japan time south of Antung is 1h ahead of Manchurian/Chinese Time | Conditional UTC+09:23 candidate if the two South Manchuria labels are identical | Primary printed relative relation; label equivalence is not explicit. Do not select this candidate by default. |
| 1928–1932 | Legacy tzdb +08:30 HART/Changbai candidate | UTC+08:30 | Low-confidence technical-database candidate only; later IANA maintainers warn that older pre-1970 China data were unreliable. |
| 1932-04-01 | Manchukuo general government/administrative standard based on Xinjing | UTC+08:00 (120°E) | 2018 study cites State Council Order No.4, Government Gazette No.2 (1932-04-15, p.7); JACAR confirms the April 1 announcement. |
| 1932-11-15 | Xinjing time implemented in the Harbin-centered area | UTC+08:00 | Primary JACAR B04011418700. |
| 1932-11-17, 00:00 | CER clock changed to Xinjing time after coordination with the Ussuri and Zabaikal lines | UTC+08:00 | Primary JACAR B04011418700. |
| From the 1937 almanac | Manchukuo almanac reference meridian changed to 135°E | UTC+09:00 | 2019 almanac study confirms; 2018 study reports the August 1936 regulation. The original regulation image remains uninspected. |

### Interpretation rules

1. **Do not infer an absolute 1917/1918 offset from the one-hour change.** The JACAR documents establish the relative advance and restoration only; the earlier +08:23 claim is withdrawn.
2. **Do not treat the 1919 Harbin/Irkutsk +90-minute difference as daylight-saving time.** It is a timetable comparison between two local time systems. A separate secondary claim of a 1919 Harbin summer-time interval remains unconfirmed and is not an executable overlay.
3. **Use +08:26 only for the 1924 guide and 1925 timetable evidence.** Do not extend it automatically through 1932.
4. **Keep the 1926 +1h23 Bradshaw relation.** It may indicate a real adjustment after the 1925 +08:26 system. A +09:23 candidate is retained only if South Manchuria Railway Time is the same clock as the page's “Manchurian and Chinese Time”; the source does not explicitly establish this.
5. **Keep the 1928 +08:30 tzdb candidate low-confidence.** It is not an adopted fact.
6. **Separate 1932 government time from the railway clock.** The general Manchukuo standard was announced from April 1, Harbin-area implementation began November 15, and the CER changed at midnight November 17.
7. **Do not assume the almanac meridian proves every institution's clock.** The 1937 135°E almanac reference is confirmed; local railway and household practice still requires institutional evidence.

### Remaining Harbin questions

- Absolute original Harbin/CER offset before the 1924 guide and exact date of the earlier one-hour standard restoration.
- Whether the secondary 1919 summer-time chronology is correct; no primary record was located in this pass.
- Whether the 1926 South Manchuria Railway Time label equals the same page's Manchurian/Chinese Time label.
- Whether the low-confidence 1928–1932 +08:30 candidate reflects actual local practice.
- The practical non-railway clock used by Harbin residents during the 1932 government/railway overlap.
- The original 1936 regulation image underlying the reported 1937 135°E transition.

**Privacy:** this document contains only public historical source research. No personal birth records, interviews, or private outcome evidence were used or published.
