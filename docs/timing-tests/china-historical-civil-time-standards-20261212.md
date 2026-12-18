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
| From 1933-09-15 (approval order 1933-09-01), Guangxi | Provincial 110°E standard, UTC+07:20 | Primary provincial report; signed preface reports first implementation September 15; exact transition hour unknown. |
| 1938, Guangxi | Wartime Zhongyuan time, UTC+08:00 | Year-level claim in Feng Lei 2020; exact local order/date not retrieved; 110°E remains a competing candidate within 1938. |
| 1939–1942-10-31, Guangxi | Reported Longshu time, UTC+07:00 | Feng Lei 2020 reports local adoption after the 1939 national change; exact local start date not established. |
| From 1942-11-01, Guangxi | 120°E, UTC+08:00 | Reported by an undated handwritten annotation on a 1938 monograph; original 1942 order not yet located. |
| 1945–1949 | Postwar five-zone framework; a revised boundary map was approved and circulated in 1948 after restoration of Northeast China and Taiwan | The two 1948 primary circulars agree on all five meridians; telegraph calibration prescribed from July 1; local clock adoption remains unverified. |
| 1949–1950 transition | “Beijing Time” first broadcast as a time label; an apparent-solar-time arm of UTC+07:56 is reported but disputed | Do not assume the first broadcast already meant a stable UTC+08 clock. |
| 1950–1953 | City-by-city convergence on 120°E time | No single national effective date is established here. |
| 1954 onward | The 1954 almanac is reported to describe temporary 120°E time outside Xinjiang and Tibet; a 1954 eclipse table uses 90°E for Xinjiang and Tibet | The almanac's original page is not yet inspected; the newspaper is direct evidence for the astronomical table, not every household clock. |
| Tibet, early PRC period | Tibetan local time UTC+06:00; Beijing Time transition reported in 1959 or 1960 | The year and exact date remain unresolved; a 1954 almanac reportedly still exempts Tibet. |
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
- **1945:** original national gazette confirms the dated 1945-11-26 revision and Executive Yuan approval by that day; publication 1945-12-29. Exact separate approval day and local implementation are unresolved.
- **1948:** a Highway Bureau circular dated 1948-04-13 transmits the revised boundary method and map after the restoration of Northeast China and Taiwan. Its cited Interior Ministry letter dated 1948-03-03 reports Executive Yuan approval, but the exact approval day is not printed. The five meridians were re-read at high resolution and corroborated by the independent postal circular. The prior reported duplicate Changbai was a transcription error. The map is not georeferenced.

### 1948 revised boundaries and railway-specific time

The 1948 Highway Bureau circular, *公路公報* (Minguo 37, combined issues 24–25, cover dated **1948-04-30**), is directly inspected at high resolution. Circular 發文總字第七二三○○號 is dated **1948-04-13** and cites:

- Interior Ministry letter no. ○四六九, dated **1948-03-03**;
- Transport Ministry order no. 六一○四, dated **1948-03-30**.

The circular says the earlier five-zone boundaries required revision after the restoration of Northeast China and Taiwan, and that the revised arrangement had received Executive Yuan approval. The attached *中國各地標準時區圖* is on PDF page 15. This is a primary policy/map witness, not yet a city-by-city clock-use record.

Reinspection of the original p.14 scan resolves the prior transcription error: 甲 Changbai (長白) at 127.5°E (+08:30), 乙 Zhongyuan (中原) at 120°E (+08:00), 丙 Longshu (隴蜀) at 105°E (+07:00), 丁 Xinzang (新藏) at 90°E (+06:00), and 戊 Kunlun (崑崙) at 82.5°E (+05:30). Article 8 makes the method effective after Executive Yuan approval, which was reported by the March 3 letter. The exact approval date is unknown. The map has not been georeferenced or digitized. The former claims of duplicate Changbai and a 120.5°E entry are withdrawn; this is a direct re-reading, not correction by analogy to the 1945 gazette.

An independent primary witness, the *交通部臺灣郵電管理局公報* vol.4 no.1 (printed pp.10–11, PDF pp.11–12), circular 電辛字第五六八七號 dated **1948-06-12**, republishes the revised telegraph calibration method. It explicitly names the same five zones and provides a corresponding-time table anchored to GMT+08 for Zhongyuan. The cover nominally says June 1, before the dated circular, so the actual printing date is left unresolved. Article 14 specifies **1948-07-01** as the prescribed effective date of this telegraph method, not the nationwide local-civil adoption date.

| Regional clock | Administrative territorial description (summary) | Time when Zhongyuan is noon |
|---|---|---:|
| Zhongyuan / 120°E | Eighteen provinces including Taiwan, Hebei, Rehe, Chahar, Xing’an, Liaobei and Liaoning | 12:00 |
| Longshu / 105°E | Suiyuan, Ningxia, Gansu, Shaanxi, Sichuan, Guizhou, Guangxi, Yunnan; Xining and environs; Xikang from Ba’an eastward | 11:00 |
| Xinzang / 90°E | Xinjiang, Tibet, western Xikang and Yushu environs, subject to Kunlun exceptions | 10:00 |
| Kunlun / 82.5°E | Suiding, Ili and Hotan in Xinjiang; western Tibet | 09:30 |
| Changbai / 127.5°E | Heilongjiang, Nenjiang, Jilin, Andong, Songjiang, Hejiang | 12:30 |

Articles 6–9 distinguish common Zhongyuan signal/reference clocks from locally converted regional clocks and require daily calibration. These instructions support institution-specific alternatives in the registry, neither a household clock nor proof of compliance. The Shaanxi/Sichuan provincial assignments support a conditional policy context for Xi’an/Chengdu only, not independently attested city-clock changes. The Xinjiang/Tibet broad tokens retain both +06:00 and +05:30 candidates; the source does not establish a modern digital boundary. The 1954 PRC eclipse timetable remains a separate astronomical-time witness.

A separate railway rule must not be conflated with the civil-zone map. Feng Lei 2020, footnote 55, cites the 1948 Transport Ministry rule *跨越中原陇蜀两区各铁路采用标准时间办法* in *交通公報* volume 11, issue 14. The article reports that it covered the extended Ping-Sui Railway and the new Xiang-Gui-Qian Railway; the Longhai Railway's cross-zone adjustment method remained unchanged, and Zhangjiakou and Dong’an were added as time-change/check stations. The original Traffic Gazette issue has not yet been retrieved, so this remains a secondary paraphrase of a primary railway rule. No absolute offset, exact effective day or station-to-route pairing is inferred.

## Region-specific findings

### Mainland coast, Shanghai and railway corridors

- The 1938 Guangxi government monograph reports UTC+08:00 as the common Customs time from 1900. Feng Lei's 2025 study dates Hart's wider coastal standardization to 1902. These may represent an initial customs-use milestone and a later broader port standardization; the project keeps both.
- Shanghai's Xujiahui observatory had a 120°E time signal from 1883. That observatory fact must be kept separate from the local mean time recorded by IANA for Shanghai before 1901.
- Feng Lei's study documents railway and telegraph standardization in the 1930s. Railway timetable time is not automatically the clock used by nearby households or birth registers.
- IANA records a 1919 Shanghai/Tianjin summer-time trial and several Shanghai clock changes in 1940–1949. Shanghai is especially complicated because different authorities controlled different districts and some institutions did not shift clocks.

### Harbin and the Chinese Eastern Railway

Wu Pengyu's 2026 article identifies **Harbin Time** as a distinct Chinese Eastern Railway standard introduced after the railway opened in 1903 and rapidly abolished after Manchukuo's establishment in 1932. Its accessible abstract confirms multiple adjustments but does not provide their numeric offsets. The primary-source recovery now establishes several dated relations without pretending that one offset applied continuously:

- JACAR records document a one-hour advance from 1917-07-16 and restoration of the original Harbin local standard from 1918-01-11. Reinspection of the 1918 original (frame 0328) recovered a handwritten 11:23 a.m. = Japan noon comparison: taking the contemporary Japanese central standard GMT+09:00 as the anchor, the restored +08:23 and immediately preceding +09:23 are derived candidates; no exact transition hour or continuous absolute base offset is established.
- A 1919 JACAR railway timetable places Harbin time 90 minutes ahead of Irkutsk time. The independent 1919 Railway Agency guide gives a +20-minute relative passenger-clock adjustment between CER and SMR. Neither establishes daylight-saving time.
- The 1924 *Manchuria Travel Guide* states Harbin-time places were 26 minutes ahead of China time, itself one hour behind Japan/Korea time.
- The 1925 national railway timetable transcription independently places Harbin time 34 minutes behind Japan/Korea time and 26 minutes ahead of South Manchuria/China-coast time. With Japan/Korea UTC+09:00, this supports UTC+08:26 for the 1924/1925 editions.
- The 1926 Bradshaw guide gives a different relative relation: Chinese Eastern Railway Time was 1 hour 23 minutes ahead of South Manchuria Railway Time. The same page says Japan time south of Antung was one hour ahead of “Manchurian and Chinese Time”. If those two South Manchuria labels refer to the same clock, the conditional implication is UTC+09:23; the guide does not explicitly establish that equivalence.
- Direct Japan Tourist Bureau 1928, 1929, 1930, 1931 and August 20, 1932 guides support edition-specific +08:26 with Japanese central standard as anchor. Independent SMR 1929 instructions and 1930 labeled clock drawings corroborate the 26-minute relation. The guide series may carry forward text; no continuity inferred.
- Older time-zone database snapshots retain a low-confidence +08:30 candidate for part of 1928–1932. Current IANA notes warn that some older pre-1970 entries were unreliable, and the later +08:26 guides weigh against a universal railway +08:30 claim.
- JACAR records the 1932 unification sequence: general Manchukuo time based on Xinjing from April 1, implementation in the Harbin-centered area from November 15, and the Chinese Eastern Railway change at midnight on November 17.
- The 1937 Manchukuo almanac uses the 135°E meridian; the 2018 historical study reports the associated regulation as issued in August 1936.

The registry therefore separates absolute anchors, relative-only relations, conditional derived candidates and low-confidence legacy database candidates. It has no automatic Harbin offset selector. The secondary claim of a separate 1919 Harbin summer-time period remains unconfirmed by a primary record and is not implemented as a confirmed overlay.

### Manchukuo and northeast China

The 2018 historical study cites State Council Order No. 4 in *Manchukuo Government Gazette* No. 2 (1932-04-15, p. 7). It quotes the requirement that administrative office hours be unified and Xinjing time adopted, and identifies the standard meridian as **120°E / UTC+08:00** from **1932-04-01**. JACAR record B04011418700 independently documents the April 1 announcement and the later Harbin/CER implementation dates.

The 2019 study independently confirms Xinjing as reference location and **120°E to 135°E from the 1937 almanac**. The August 1936 decree and December notice have now been directly inspected (see below).

This conflicts with simplified summaries that place +09:00 in 1932. The project follows the decree/almanac chronology while retaining the conflicting secondary-summary claim.

Do not confuse:
- the five-zone Changbai plan (+08:30 or the 1938 source's +08:20 alternative);
- Manchukuo's 1932–1936 government/almanac standard (+08:00);
- Manchukuo's 1937–1945 government/almanac standard (+09:00);
- Harbin's earlier institution-specific Chinese Eastern Railway clock.

### Guangxi: a separate provincial clock with wartime changes

The 1933 primary report, *廣西省採定標準時刻之經過*, contains Guangxi Provincial Government instruction 秘字第五七八四號 dated **1933-09-01**, approving the provincial standard-time plan. The report selects **110°E / UTC+07:20** and describes the provincial clock/time-signal system: government offices coordinated clocks, vehicles and vessels were instructed to follow the standard, and noon signals were used to synchronize local clocks. Direct reinspection of the signed preface, printed p1/PDF p2, establishes the separately author-reported first implementation day: **1933-09-15**. The previous undecoded OCR reading is superseded; no transition hour or household compliance is established.

The 1938 government monograph, published in June 1938 (PDF p30 colophon), still documents 110°E. Feng Lei's 2020 historical article reports that Guangxi changed to **Zhongyuan time / UTC+08:00 during 1938**, then to **Longshu time / UTC+07:00 in 1939** after the national wartime standard changed. These are year-level secondary reports: the cited Guangxi Gazette references establish the 110°E standard, but the specific local 1938/1939 transition orders and effective days have not been retrieved. The registry therefore keeps the 1938 110°E and UTC+08 candidates separate and does not select either automatically.

A later **handwritten, undated and unsigned annotation** appears on PDF page 3 of the 1938 monograph. It reports that, for the South China war situation and military communications, the province had approval to change to **120°E from 1942-11-01**. The date and meridian are legible, but the final phrase after the meridian is not securely transcribed. This is not the original 1942 order; its author and authority remain unknown. The original provincial order is still needed.

### Yan'an / Shaan-Gan-Ning border region

A regional historical report cites a 1945-02-06 Liberation Daily notice establishing Huaxi Standard Time, described as 18 minutes behind Yan'an sundial time and equivalent to Longshu UTC+07:00. The 2026 National Time Service Center paper independently identifies a wartime Yan'an time system.

The original 1945 notice and the exact end date have not yet been retrieved. Treat UTC+07:00 as a well-supported regional candidate, not a fully closed archival record.

### Beijing Time, 1949–1954

- The first Beijing Time radio call is reported on 1949-09-28; the earliest written use found by Guo Qingsheng is reported on 1949-10-07.
- A 1949 apparent/true-solar-time implementation of approximately GMT+07:56 is reported from two sources in Guo's 2003 article, but Guo himself reportedly doubts whether it was implemented. IANA preserves the doubt.
- Xi'an: a municipal notice dated 1949-11-02 is quoted as stopping Longshu time and adopting Beijing Time from 1949-11-03. Xinhua's 2015 account reproduces the notice; the original signed notice or gazette scan has not been retrieved.
- Chengdu: the 2014 IANA correspondence quotes a Chengdu Garrison Command instruction dated 1950-01-06 and says watches were synchronized by daily noon sirens. Xinhua reports adoption within about ten days after liberation on 1949-12-27. An earlier 2010 IANA message reports 1949-12-27 as the announcement date, but the same thread identifies it as the liberation date and says the switch was announced about ten days later; the 2014 correspondence quotes the more specific 1950-01-06 Garrison Command notice. The original notice has not been retrieved.
- For most other cities, convergence on 120°E time was gradual during 1950–1953.
- The 1954 *天文年历* is catalogued as a Purple Mountain Observatory publication (catalogue record 10253517); its original time-zone page has not yet been inspected. Guo Qingsheng 2003 and later citations report that it said all regions except Xinjiang and Tibet were **temporarily** using 120°E standard time after liberation, while a new formal zone division still awaited further study. Keep this as a secondary quotation until the almanac page is inspected.

A contemporary *People’s Daily* article dated **1954-06-22** directly reproduces the Purple Mountain Observatory's solar-eclipse predictions and states that Gansu used 120°E standard time while Xinjiang and Tibet used 90°E standard time for the listed predictions. This is direct evidence for the astronomical timetable's regional time basis, not proof that every household or institution used the same clock. The registry therefore separates the 1949 “Beijing Time” label, the disputed +07:56 apparent-solar candidate, city-specific 1950–1953 transitions, the 1954 temporary 120°E general standard, and the 90°E Xinjiang/Tibet exceptions.

### Xi'an in 1936: three coexisting clock practices

Directly inspected [西京日報 1936-03-26, seventh edition/PDF p.7](https://archive.org/download/xijing-ribao-1936.03.26/1936.03.26.pdf#page=7), the observatory's reported memorandum on standard-clock installation. It distinguishes actual users of local true (apparent) solar time, local mean solar time, and 120°E standard time. The headline specifically recommends 105°E for proposed standardized city clocks; that is evidence of a proposal, not adoption. The [historical study by 田武雄](https://www.aisixiang.com/data/124065.html), section 一 and notes 6–8, reports April/May further preparations and radio listings July–October referring to Nanjing standard time with variable 45–60-minute differences from local clocks; the April 4, May 15, July 28, August 1, August 5 and October 3 notices have now been directly inspected (below). The mechanized registry records three non-default candidates for evidence-year 1936, leaving solar clocks as nonfixed offsets and the proposal as provenance only. No exact year-round implementation date, +07 actual clock default, or universal local offset is inferred.

### Xinjiang and Tibet

**Xinjiang**
- A 1954-06-22 *People’s Daily* eclipse-prediction article explicitly uses 90°E standard time for Xinjiang; this is direct PRC astronomical-table evidence, not the exact adoption date or proof of every institution’s clock. The earlier 1948 ROC postal/telegraph policy is independently documented but kept separate from customary local use.
- A 1969-06-09 regional notice put Beijing Time into effect province-wide from 1969-07-01.
- A 1975-04-07 notice prescribed Urumqi Time for government, factory, mine, business and school work schedules from 1975-05-01, while exempting military, railway, civil aviation, postal and telecommunications services. Implementation was poor.
- A 1977-06-10 notice reiterated Urumqi Time for work and meeting schedules across the province.
- From 1986-02-01, Urumqi Time became the province-wide default; Beijing Time was to be stated explicitly when used.
- Both Beijing Time (+08:00) and Xinjiang local time (+06:00) continued to be used. During the 1986–1991 DST period, four clock bases could coexist: Beijing +08/+09 and Xinjiang +06/+07.

**Tibet**
- The 1954 *天文年历* is reported to describe temporary 120°E time outside Xinjiang and Tibet; its original page remains uninspected. The 1954-06-22 *People’s Daily* eclipse table directly specifies 90°E for Tibet, but this is evidence for the published astronomical time basis rather than every civil clock.
- The IANA tzdb maintainer note cites the translator's introduction (p. x) to Tubten Khétsun's 2008 memoir for withdrawal of Tibet's separate UTC+06 time in 1959. The cited page (printed p. x, PDF p.10) is now directly inspected: Akester's retrospective introduction states a two-hour lag behind Beijing and withdrawal in 1959. This is a translator's account, not the memoir author's first-hand claim or an original directive.
- A 2014 IANA correspondent reports UTC+06 before March 1959 but explicitly calls a second-half-1959 switch a conjecture and says no first-hand account had been found. A 2010 IANA discussion reproducing Jonathan Hassid’s translation of Guo Qingsheng 2003 reports that Tibet began using Beijing Time in the latter half of 1960; Feng Lei 2020 says “after 1959”.
- Preserve both a 1959 Beijing-Time candidate and a latter-half-1960 Beijing-Time candidate, with UTC+06 retained as a competing 1959 candidate and conditional pre-transition 1960 candidate under the later-transition account. A separate conditional +08 continuation under the earlier 1959 account covers first-half 1960, rather than dropping that rival interpretation. No exact day or primary Tibetan/PRC civil-time directive has been located.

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

The original 1942 gazettes are now inspected. DIL 764, *Boletim Oficial* n.º 9 (1942-04-30), Article 1, orders the colony clocks advanced by one hour at 23:00 on 30 April; the diploma is signed 18 April. DIL 781, *Boletim Oficial* n.º 21 (1942-10-10), revokes DIL 764 and says the clocks are to be set back at 23:00 on “o próximo dia 17”. The decree does **not** name the month. Project Armillary reads 17 October; Paul Chan's 2018 IANA chronology reads 17 November. Both candidates are preserved; the 1942 end date is not automatically selected.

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

The helper returns all candidate records; it intentionally has no “resolve one offset” function. Date-level filtering annotates year-only bounds and enforces any source-supported start_not_before lower bound; it still does not resolve exact transition days when only a year/half-year is known, time-of-day transitions, or which institution-specific clock a birth record used.

## Unresolved archival work

- City-by-city boundaries and actual adoption for the 1918/1919, 1939 and post-1945 five-zone systems. The 1948 boundary map is located and inspected but not digitized; the five meridians are reverified and the exact Executive Yuan approval date is not printed.
- Which Changbai meridian (125°E or 127.5°E) was operational in each locality and period.
- Harbin: continuous absolute numeric chronology outside the Jan 1918 restoration comparison (derived +08:23, preceding +09:23) the March 1922 +08:23 guide edition, and the 1924/1925 +08:26 editions is unresolved; the 1919 timetable supplies only a +90-minute Harbin/Irkutsk relation.
- Harbin: whether the secondary 1919 summer-time chronology is correct; the conditional 1926 +09:23 interpretation; the low-confidence 1928–1932 +08:30 candidate; and the practical non-railway clock used by Harbin residents during the 1932 overlap.
- Original Manchukuo 1936 regulation changing the standard meridian to 135°E; the 1937 almanac itself confirms the meridian but the legal instrument image remains to be inspected.
- Guangxi: original 1942 order for the 120°E change from 1942-11-01; author/provenance of the undated handwritten annotation; primary local notices for the reported 1938 Zhongyuan and 1939 Longshu changes; exact transition hour and individual clock use under the 1933 110°E standard.
- Original Xi'an and Chengdu 1949–1950 local time-change notices.
- Exact Xinjiang institutional use and DST practice, and the source documents behind the 1969/1975/1977/1986 notices. The 1954-06-22 eclipse table establishes 90°E for published predictions but not the exact adoption date or every local clock.
- Tibet: resolve the 1959 vs 1960 transition-year reports; retrieve the original 1954 almanac page and a primary Tibetan/PRC civil-time directive; the memoir translator’s introduction cited by IANA has now been inspected. The 1954-06-22 eclipse table directly specifies 90°E for its Tibet predictions but does not establish every civil clock.
- Original 1945 Yan'an Huaxi-time notice and its end date.
- Macau: DIL 764 and DIL 781 original scans are now retrieved. DIL 781 omits the month for “next day 17”; obtain a contemporary notice or independent legal interpretation to resolve 17 October vs 17 November, the original 1943 Portaria 3434 and 3504 scans are now recovered (see 18 December extension below).
- The original *交通公報* volume 11, issue 14 (1948), cited for *跨越中原陇蜀两区各铁路采用标准时间办法*; the current operational description is mediated through Feng Lei 2020, footnote 55.
- The original 1954 *天文年历* time-zone page; catalogue identity is known (record 10253517), but the time-zone statement is currently mediated through Guo Qingsheng 2003 and later citations.
- Shanghai district/institution clock histories in 1940–1949.
- Exact 1949–1950 transition from the disputed +07:56 apparent-solar calls to fixed UTC+08:00.

## Source register

- [National Time Service Center: history of Beijing Time](https://english.ntsc.cas.cn/newsroom/sr/202108/t20210811_277972.html) — official historical account.
- [Xinhua: 中国曾经有五个时区](https://www.xinhuanet.com/politics/2015-06/01/c_127863492.htm) and [“北京时间”是怎么来的](https://www.xinhuanet.com/politics/2015-10/28/c_1116958394.htm) — historical syntheses; use alongside contemporary documents.
- [封磊, 从子午炮到标准钟：近代中国城市公共标准时计的引入与设置](https://www.aisixiang.com/data/163684.html) — 2025 historical research.
- [IANA tzdb, asia](https://data.iana.org/time-zones/tzdb/asia) — technical history and explicit uncertainty notes.
- [IANA tz mailing-list discussion, March 2014](https://lists.iana.org/hyperkitty/list/tz%40iana.org/2014/3/?page=2) — correspondence quoting Guo Qingsheng's work and local time-change notices.
- [IANA tz mailing-list discussion, 2010](https://lists.iana.org/hyperkitty/list/tz%40iana.org/thread/ZS6Z4Z3RRHVMXZGBFQE37BHDAQRHVTKF/) — quotes Guo Qingsheng 2003 and reports a 1960 Tibet transition, among other early-PRC local adoption details.
- [Tubten Khétsun, *Memories of Life in Lhasa under Chinese Rule* (2008)](https://ciaotest.cc.columbia.edu/book/cup10714/cup10714.pdf#page=10) — directly inspected Matthew Akester's translator's introduction, printed p. x/PDF p.10: two hours behind Beijing, withdrawal in 1959. Retrospective, no exact transition date or primary decree.
- [Guangxi provincial-government monograph, 廣西標準時](https://upload.wikimedia.org/wikipedia/commons/7/7e/NLC416-08jh009955-8845_%E5%BB%A3%E8%A5%BF%E6%A8%99%E6%BA%96%E6%99%82.pdf) — 1938 government publication; pages 5 and 7 describe national-zone and provincial-time history.
- [Guangxi provincial-government report, 廣西省採定標準時刻之經過 (1933)](https://upload.wikimedia.org/wikipedia/commons/c/cc/NLC511-027032013010985-20171_%E5%BB%A3%E8%A5%BF%E7%9C%81%E9%87%87%E5%AE%9A%E6%A8%99%E6%BA%96%E6%99%82%E5%88%BB%E4%B9%8B%E7%B6%93%E9%81%8E.pdf) — primary report; signed preface PDF p.2 gives 1933-09-15 first implementation, PDF p.3 contains the 1933-09-01 provincial approval order, and pp.5–7 describe the 110°E standard.
- [封磊, 从海关时到北京时：近代中国的“时区政治”及其嬗替 (2020)](https://www.aisixiang.com/data/123263.html) — scholarly account of Guangxi's reported 1938 Zhongyuan and 1939 Longshu changes, and the 1948 cross-zone railway rule cited in footnote 55; the original 1948 Traffic Gazette issue has not yet been retrieved.
- [申報, 1922-05-01](https://zh.wikisource.org/zh-hant/%E7%94%B3%E5%A0%B1/1922/05/01) — contemporary five-zone report, including the 127.5°E Changbai variant.
- [1948 Highway Bureau circular and attached time-zone map, *公路公報* Minguo 37, issues 24–25, PDF pp.14–15](https://upload.wikimedia.org/wikipedia/commons/f/f7/NLC404-01J001047-35146_%E5%85%AC%E8%B7%AF%E5%85%AC%E5%A0%B1_1948%E5%B9%B424%E2%80%9325%E6%9C%9F.pdf) — primary circular dated 1948-04-13; cites Interior Ministry letter 1948-03-03 and Transport Ministry order 1948-03-30; cover dated 1948-04-30; all five meridians confirmed and map present, undigitized.
- [1948 Taiwan postal/telegraph administrative circular, *交通部臺灣郵電管理局公報* vol.4 no.1, printed pp.10–11/PDF pp.11–12](https://upload.wikimedia.org/wikipedia/commons/f/f5/NLC404-01J001104-16869_%E4%BA%A4%E9%80%9A%E9%83%A8%E5%8F%B0%E7%81%A3%E9%83%B5%E9%9B%BB%E7%AE%A1%E7%90%86%E5%B1%80%E5%85%AC%E5%A0%B1_1948%E5%B9%B44%E5%8D%B71%E6%9C%9F.pdf#page=11) — five zones, territorial assignments, corresponding-time table, separate common signal-reference clock, and explicit institutional start day 1948-07-01.
- [1954-06-22 *People’s Daily*, p.3, “我国西部本月末将见日偏食”](https://cn.govopendata.com/renminribao/1954/06/22/3/) — contemporary report reproducing Purple Mountain Observatory eclipse predictions; specifies 120°E for Gansu and 90°E for Xinjiang and Tibet in the published table.
- [1954 *天文年历*, Purple Mountain Observatory, catalogue record 10253517](https://www.xianzhiguan.com/wenxian/13961.html) — bibliographic index only; original almanac time-zone page has not yet been inspected.
- [Wu Pengyu, An Initial Exploration of Harbin Time (1903–1932)](https://kiss.kstudy.com/Detail/Ar?key=4236703) — 2026 scholarly article, DOI [10.35982/jcs.115.24](https://doi.org/10.35982/jcs.115.24); accessible abstract inspected.
- [JACAR B12081037400](https://www.jacar.archives.go.jp/das/meta-en/B12081037400) — primary diplomatic record of the 1917-07-16 one-hour advance on the Chinese Eastern and Ussuri railways.
- [JACAR B12081039400](https://www.jacar.archives.go.jp/das/meta-en/B12081039400) — primary diplomatic record of the 1918-01-11 restoration of the original Harbin local standard, including the 11:23 a.m. = Japan noon comparison in [original PDF p. 3 / frame 0328](https://www.jacar.archives.go.jp/content/item/aj12/C200161664300/raw/B12081039400.b3_0100.3-2283.00000326.pdf#page=3).
- [Japanese Imperial Ordinance No. 51 (1886)](https://laws.e-gov.go.jp/law/119IO0000000051) and [National Archives historical account of regional standard time](https://www.archives.go.jp/naj_news/10/anohi.html) — central Japanese 135°E/GMT+09:00 anchor; ordinary central clock assumed for the Harbin consular comparison.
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
- [Macau DIL 764, *Boletim Oficial* n.º 9 (1942-04-30), original scan](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1942_04/MO_AH_PUB_BO_1942_04_00021_Grey.JPG) — Article 1 advances colony clocks at 23:00 on 30 April.
- [Macau DIL 781, *Boletim Oficial* n.º 21 (1942-10-10), original scan](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1942_10/MO_AH_PUB_BO_1942_10_00002_Grey.JPG) — revokes DIL 764; the rollback paragraph says “o próximo dia 17” but omits the month.
- [Paul Chan, IANA tz mailing-list thread, “Time in Macau” (2018)](https://lists.iana.org/hyperkitty/list/tz%40iana.org/thread/MI2QTKP2SSJM2UA3WPB2MY53LOBQ6WML/) — interprets DIL 781 as 17 November; this remains one candidate, not a resolution of the primary text.
- National Museum of Taiwan History historical time-zone account — official museum source; see the source ID in the JSON registry.

**Privacy:** this document contains only public historical source research. No personal birth records, interviews, or private outcome evidence were used or published.

## 12–13 December extension — Harbin / Chinese Eastern Railway clock history (revised)

The Harbin record is a family of railway and government clock standards, not one continuous offset. The 2026 Wu abstract confirms Harbin Time as a CER standard from 1903 to 1932 and reports multiple adjustments, but it does not provide the absolute offsets. The following distinctions are now source-bound:

| Date / period | Clock evidence | Offset result | Status |
|---|---|---:|---|
| 1903–1932-11-16 | Harbin Time existed as the Chinese Eastern Railway standard | Unknown across the full interval | 2026 scholarly abstract; no continuous absolute offset inferred. |
| 1917-07-16 | Russian Provisional Government order advanced CER/Ussuri clocks by one hour | +01:00 relative to the preceding Harbin standard | Primary JACAR B12081037400. |
| 1918-01-11 | CER restored the original local standard, one hour slower; frame 0328 marginal note equates Harbin 11:23 a.m. with Japan noon | −01:00 from preceding clock; derived restored +08:23 and immediate predecessor +09:23 | Primary JACAR B12081039400; contemporaneous Japanese central GMT+09:00 anchor assumed explicitly. Transition hour and continuity unknown. |
| 1919 guide | Changchun watch-adjustment guidance between CER and SMR | CER +20 minutes relative | Primary NDL print p147. No absolute anchor in the passage. |
| August 1919 | Manzhouli–Chita timetable compares Harbin and Irkutsk time | Harbin +01:30 relative to Irkutsk | Primary JACAR B12081048900. This is a relative zone comparison, not evidence of DST. |
| March 1922 guide revision | CER 12:23 when Japan/Korea line is 13:00 and mainland South Manchuria/China is noon | UTC+08:23 derived with Japan central GMT+09:00 | Primary NDL guide p.20 / viewer 19; independently corroborated by another 1922 guide relative +23 minutes. No effective date stated. |
| 1924 guide edition | Harbin-time places are 26 minutes ahead of China time; China time is one hour behind Japan/Korea | UTC+08:26 derived using Japan/Korea UTC+09:00 | Primary NDL guide scan, printed p.20 / viewer page 32. Exact adoption day is unknown. |
| 1925 timetable | Harbin is 34 minutes behind Japan/Korea and 26 minutes ahead of South Manchuria/China-coast time | UTC+08:26 derived using Japan/Korea UTC+09:00 | Human-reviewed transcription of the primary timetable; independently confirms the 1924 relation. |
| April 1926 Bradshaw guide | CER time is 1h23 ahead of South Manchuria Railway Time; Japan time south of Antung is 1h ahead of Manchurian/Chinese Time | Conditional UTC+09:23 candidate if the two South Manchuria labels are identical | Primary printed relative relation; label equivalence is not explicit. Do not select this candidate by default. |
| April–August 1927 pamphlet volume | South Manchuria Railway noon = CER 12:23 | +23 minutes relative | Primary NDL pamphlet p.45 / viewer 65; no absolute offset inferred or exact issue date established. |
| 1928, 1929, 1930, 1931 and 1932-08-20 guide editions | CER 12:26 or 11:26 relative to Japan/Korea 13:00 or noon | UTC+08:26 derived using Japan central GMT+09:00 | Direct JTB print; 1929 SMR and 1930 SMR sources corroborate. Evidence windows only; JTB editions not independent observations. |
| 1928–1932 | Legacy tzdb +08:30 HART/Changbai candidate | UTC+08:30 | Low-confidence technical-database candidate only; later IANA maintainers warn that older pre-1970 China data were unreliable. |
| 1932-04-01 | Manchukuo general government/administrative standard based on Xinjing | UTC+08:00 (120°E) | 2018 study cites State Council Order No.4, Government Gazette No.2 (1932-04-15, p.7); JACAR confirms the April 1 announcement. |
| 1932-11-15 | Xinjing time implemented in the Harbin-centered area | UTC+08:00 | Primary JACAR B04011418700. |
| 1932-11-17, 00:00 | CER clock changed to Xinjing time after coordination with the Ussuri and Zabaikal lines | UTC+08:00 | Primary JACAR B04011418700. |
| From the 1937 almanac | Manchukuo almanac reference meridian changed to 135°E | UTC+09:00 | 2019 almanac study confirms; 2018 study reports the August 1936 regulation. The original decree and precise-change notice are now directly inspected. |

### Interpretation rules

1. **Do not infer absolute offsets from the one-hour change alone.** The separate handwritten clock comparison in frame 0328 of the 1918 original supplies the missing Japan-time relation; +08:23 restored and +09:23 immediately preceding are derived using the ordinary Japanese central GMT+09:00 anchor. No exact transition hour or continuity across either interval is established.
2. **Do not treat the 1919 Harbin/Irkutsk +90-minute difference as daylight-saving time.** It is a timetable comparison between two local time systems. A separate secondary claim of a 1919 Harbin summer-time interval remains unconfirmed and is not an executable overlay.
3. **Keep guide-edition candidates separate:** March 1922 +08:23, 1924 guide and 1925 timetable +08:26, and five later +08:26 guide editions (1928–1931 and 1932-08-20). Do not infer continuous use or collapse the 1926/1927 contrasts.
4. **Keep the 1926 +1h23 Bradshaw relation.** It may indicate a real adjustment after the 1925 +08:26 system. A +09:23 candidate is retained only if South Manchuria Railway Time is the same clock as the page's “Manchurian and Chinese Time”; the source does not explicitly establish this.
5. **Keep the 1928 +08:30 tzdb candidate low-confidence.** Direct +08:26 guide comparisons in 1928–1932 weaken the claim of a general +08:30 CER standard; they do not establish the use of an individual clock. It is not an adopted fact.
6. **Separate 1932 government time from the railway clock.** The general Manchukuo standard was announced from April 1, Harbin-area implementation began November 15, and the CER changed at midnight November 17.
7. **Do not assume the almanac meridian proves every institution's clock.** The 1937 135°E almanac reference is confirmed; local railway and household practice still requires institutional evidence.

### Remaining Harbin questions

- Continuity of the +08:23 restored and +09:23 immediately preceding clocks across earlier/later periods, exact restoration hour on 1918-01-11 and effective date of the change to the +08:26 evidenced in 1924.
- Whether the secondary 1919 summer-time chronology is correct; no primary record was located in this pass.
- Whether the 1926 South Manchuria Railway Time label equals the same page's Manchurian/Chinese Time label.
- Whether the low-confidence 1928–1932 +08:30 candidate reflects actual local practice.
- The practical non-railway clock used by Harbin residents during the 1932 government/railway overlap.
- The original 1936 regulation image underlying the reported 1937 135°E transition.

**Privacy:** this document contains only public historical source research. No personal birth records, interviews, or private outcome evidence were used or published.


## 13 December extension — Guangxi, Macau and post-1949 regional clocks

### Guangxi source recovery

- The 1933 NLC report is now directly inspected. It includes provincial approval instruction 秘字第五七八四號 dated 1933-09-01 and selects 110°E / UTC+07:20; corrected after direct reinspection: the signed preface reports first implementation 1933-09-15.
- The 1938 government monograph (published June 1938) still documents 110°E. An undated, unsigned handwritten annotation on PDF page 3 reports a further approved change to 120°E from 1942-11-01. It is not the original 1942 order; its author and provenance are unknown.
- Feng Lei 2020 reports a within-1938 change to Zhongyuan (+08:00) and a 1939 change to Longshu (+07:00). The article's cited Guangxi Gazette references establish the 110°E standard, not the specific local transition orders. The registry therefore returns year-level alternatives for 1938/1939 and does not select them automatically.
- The 1942 handwritten note's final phrase after the 120°E reference is not confidently transcribed; no normalization is made.

### Macau primary-gazette recovery

- DIL 764 is now directly inspected: clocks advanced one hour at 23:00 on 1942-04-30.
- DIL 781 is now directly inspected: it revokes DIL 764 and orders a one-hour rollback at 23:00 on “o próximo dia 17”, but the month is absent. Project Armillary reads October 17; the 2018 IANA chronology reads November 17. Both remain in the registry as candidate dates.
- The 1943 dates were initially quoted from 2018 IANA correspondence; both original Portarias are now directly verified in the 18 December extension below.

### Xi'an, Chengdu and Tibet

- Xinhua 2015 reproduces the Xi'an municipal notice dated 1949-11-02 and effective 1949-11-03. The original signed notice is still missing.
- The 2014 IANA correspondence quotes a Chengdu Garrison Command instruction dated 1950-01-06 and a daily-noon-siren synchronization procedure. Xinhua's “within ten days after 1949-12-27” chronology is consistent with this; 1949-12-27 is the liberation date, not the verified time-change date.
- Tibet's 1954 exception is reported through Guo 2003 and the 2014 IANA correspondence. IANA's tzdb note cites Tubten Khétsun's memoir translator's introduction for a 1959 withdrawal; a 2010 IANA discussion reproducing Jonathan Hassid's translation of Guo 2003 reports a latter-half-1960 switch; Feng Lei 2020 says after 1959; the 2014 correspondent's second-half-1959 date is conjectural. Directly inspected Akester printed p. x/PDF p.10. Preserve both 1959 and latter-half-1960 Beijing-Time candidates against UTC+06; 1960 UTC+06 is a conditional pre-transition candidate for the latter interpretation, not a direct report. No exact transition date is established.


### 15 December archive acquisition leads

- [Peking University Library old periodical holdings catalogue](https://upload.wikimedia.org/wikipedia/commons/1/18/SSID-10477025_%E5%8C%97%E4%BA%AC%E5%A4%A7%E5%AD%A6%E5%9B%BE%E4%B9%A6%E9%A6%86%E4%B8%AD%E6%96%87%E8%88%8A%E6%9C%9F%E5%88%8A%E7%9B%AE%E9%8C%84_%E4%B8%8A%E3%80%81%E4%B8%AD.pdf#page=200), printed p.195/PDF p.200, lists 1948 交通公報 v11 issues 1–3 and 6–18, including the sought issue 14. This is a catalogue entry, not the map or Gazette itself; current access needs confirmation.
- The 1936 Xi'an follow-up newspaper issues [April 4](https://archive.org/details/xijing-ribao-1936.04.04), [July 28](https://archive.org/details/xijing-ribao-1936.07.28), [August 5](https://archive.org/details/xijing-ribao-1936.08.05), [October 3](https://archive.org/details/xijing-ribao-1936.10.03) are indexed in the Internet Archive. Directly inspected the October 3 issue [PDF p.7](https://archive.org/download/xijing-ribao-1936.10.03/1936.10.03.pdf#page=7): the bordered radio notice says standard time was three quarter-hours (45 minutes) ahead of local time. It does not state either absolute offset or legal clock practice. Directly inspected [April 4 PDF p.7](https://archive.org/download/xijing-ribao-1936.04.04/1936.04.04.pdf#page=7): the municipal authorities decided to install standard clocks, but preparations were still ongoing. This confirms the decision, not adoption. Subsequent direct scans locate the remaining notices as described in the 16 December extension.
- The [Japan National Diet Library holdings list](https://ndlsearch.ndl.go.jp/rnavi/asia/post_47) identifies West Capital Daily 1934–1946 and Masses Daily 1947–1949 microfilms; the exact 1949 Xi'an notice remains to be retrieved.

## 16 December — directly inspected remaining Xi’an radio and preparation notices

- [May 15 PDF p7](https://archive.org/download/xijing-ribao-1936.05.15/1936.05.15.pdf#page=7): observatory director investigated standard-clock preparations in Shanghai and planned to submit material to authorities. Not installation or adoption.
- [July 28 PDF p7](https://archive.org/download/xijing-ribao-1936.07.28/1936.07.28.pdf#page=7): the article continuation specifies a scheduled meteorological report for the broadcasting station from August 1 at 9 pm, explicitly 120°E standard time. This is a specified institutional procedure.
- [August 1 PDF p7](https://archive.org/download/xijing-ribao-1936.08.01/1936.08.01.pdf#page=7): radio opening schedule uses Nanjing Central Radio time, approximately 60 minutes ahead of local.
- [August 5 PDF p7](https://archive.org/download/xijing-ribao-1936.08.05/1936.08.05.pdf#page=7): Nanjing standard clock approximately 50 minutes ahead of Xi’an clock.

Together with the October 3 explicit 45-minute difference, these independently show variations in reported relative comparisons. No arithmetic subtraction from the 120°E standard is promoted to an official local offset. The March 26 three non-default candidate clocks remain separate.

The [Tianjin library historical full catalogue entry](https://upload.wikimedia.org/wikipedia/commons/a/aa/SSID-11172738_%E5%A4%A9%E6%B4%A5%E5%9C%96%E6%9B%B8%E9%A4%A8%E4%B8%AD%E6%96%87%E6%99%AE%E9%80%9A%E5%9C%96%E6%9B%B8%E9%A4%A8%E8%97%8F%E7%9B%AE%E9%8C%84_1949-1975_%E8%87%AA%E7%84%B6%E7%A7%91%E5%AD%B8%E5%88%86%E5%86%8A_%E4%B8%80%E3%80%81%E4%BA%8C.pdf#page=124) identifies the 1954 almanac (printed p112, entry 02093; call number 323.024/56277-3; Beijing 1953). It proves a historical catalogue holding, not the time-zone text. The [Tianjin library document delivery route](https://www.tjl.tj.cn/ArticleChannel.aspx?ChannelID=299), [Purple Mountain Observatory public contact](https://www.pmo.cas.cn/ztjj2019/lxfs2019/201910/t20191022_5411227.html) and [Peking University Library external-reader delivery service](https://www.lib.pku.edu.cn/portal/cn/fw/gjhj/fuwuneirong) are now concrete access routes. Nonbinding institutional enquiries are outstanding; no fee has been authorized. No correspondence or personal identifiers are included in this repository.

## 16 December continuation — original 1945 national gazette, not just a reprint

The [original 國民政府公報, 渝字第945號, 1945-12-29, p6/PDF p6](https://upload.wikimedia.org/wikipedia/commons/b/b4/ROC1945-12-29%E5%9C%8B%E6%B0%91%E6%94%BF%E5%BA%9C%E5%85%AC%E5%A0%B1%E6%B8%9D945.pdf#page=6) has now been recovered and directly visually inspected. It contains the Interior Ministry's dated letter and the adjacent amended nine-article standard-time regulation.

- The heading states 1939-05-11 as the earlier Executive Yuan authorization for implementation, followed by revision on 1945-11-26. This is distinct from the previously reported June 1 1939 start of national wartime Longshu use.
- The accompanying Ministry letter, dated 1945-11-26, states the wartime national temporary Longshu rule had previously circulated, the war had ended, and the revision had received Executive Yuan authorization. Thus approval was no later than November 26; the exact separate approval day or instrument is not printed. Article 9 conditions implementation on approval. December 29 is the gazette publication day; neither date establishes each region's actual clock-change day.
- Article 1 specifies 120°E Zhongyuan, 105°E Longshu, 90°E Huizang, 82.5°E **Kunlun (崑崙區)**, and 127.5°E Changbai. The [Resource Committee bulletin reprint, vol10 combined issues 1–2, printed p27/PDF29](https://upload.wikimedia.org/wikipedia/commons/0/0b/SSID-10006592_%E5%9C%8B%E6%B0%91%E6%94%BF%E5%BA%9C%E8%B3%87%E6%BA%90%E5%A7%94%E5%93%A1%E6%9C%83%E5%85%AC%E5%A0%B1_%E7%AC%AC10%E5%8D%B7_%E4%B8%AD%E8%8F%AF%E6%B0%91%E5%9C%8B35%E5%B9%B4_01-06_%E6%9C%88.pdf#page=29) was visually rechecked: both facsimiles read Kunlun. The earlier OCR-derived Kashi reading is withdrawn. Separate high-resolution reinspection of the 1948 circular independently confirms the Kunlun label.
- Articles 2–8 prescribe coordinated Academia Sinica time service and central broadcasting, zone-specific telecommunication clocks, government standard clocks/radio reception, noon signals or other public signals, DAILY agency-clock calibration and repair or replacement of local-government clocks drifting more than five minutes per day. Prescription is not proof of compliance.
- The [1946 主計通訊 issue 72 p20/PDF20](https://upload.wikimedia.org/wikipedia/commons/7/7e/NLC404-01J001145-47991_%E4%B8%BB%E8%A8%88%E9%80%9A%E8%A8%8A_1946%E5%B9%B472%E6%9C%9F.pdf#page=20) is an independently inspected reprint of the companion letter.

The source registry now separates prior authorization, amendment, approval by the dated letter, original publication, reported policy start and actual local use. Each postwar five-zone candidate carries the primary source and a lower-bound policy date, not an exact effective day or default clock. The 1948 map geometry, national railway rules and 1954 almanac remain distinct outstanding source problems; the 1948 circular’s printed meridians and telegraph calibration have now been directly inspected.


## 16 December — direct 1948 Pingjin bureau train-operation order

The [Pingjin Railway Administration Gazette, vol.3 no.42](https://commons.wikimedia.org/wiki/File:NLC404-00J002284-88162_交通部平津區鐵路管理局公報_1948年第三卷第三十一六十期.pdf) is now directly inspected: combined issues 31–60, PDF p3 (printed index p2), PDF p148 (cover, printed 1/493), PDF p149 (printed 2/494). Both issue and bureau order 總文37字第九八號 are dated 1948-05-04. The order cites the same Interior 1948-03-03 and Transport 1948-03-30 notices; its attached reprint repeats the five policy meridians but omits the map.

The bureau expressly identifies its Ping-Sui line crossing Zhongyuan and Longshu. It permits railway office hours to follow the corresponding regional time used by the local administrative authority, while prescribing Zhongyuan time for all train operations in its jurisdiction. The reprinted 120°E entry yields UTC+08:00 as the prescribed railway standard, distinct from the optional regional office clock. This is a dated institutional rule rather than evidence of actual clock use, DST observance or a separate implementation day.

Two non-default candidate rows return from the dated order for explicitly selected Pingjin-administration/Ping-Sui tokens only. The office-clock row intentionally provides no offset; no general civil clock or broader railway default follows. The national railway-specific order cited by Feng Lei in 交通公報 v11 no14 remains independently unresolved. Its reported station-change details are not merged with this local bureau rule.


## 16 December — targeted Guangxi Gazette acquisition leads

Two public catalogues now identify where to seek the original local orders, independently of the 1938 booklet's undated handwritten annotation:

- [National Chengchi University (NCCU) acquisition report, 2011-02-24](https://nccur.lib.nccu.edu.tw/retrieve/79926/972420H004.pdf#page=38), project NSC 97-2420-H-004-163-2E, pp. 2–3 and appendix 1 printed p. 37: item **A0154** lists 廣西省政府公報, ROC year 31 (1942) October–December, issues **1500–1576**. The report describes microfilm acquired from the KMT Party History Institute and reports the acquired reels catalogued and shelved. A0154 is the report's acquisition-list identifier, not a verified current shelfmark. This precisely brackets the candidate 1942-11-01 change but does not identify its order.
- [Japan NII record AA12806367](https://ge.nii.ac.jp/ncid/AA12806367): National Museum of Ethnology holding 015 lists two separate Gazette runs, 1934–1937 (issues 1–196) and 1937–1949 (issues 1–2361). The 1996 microfilm notes identify Hunan Library as the photographing institution, reel label 8/J-0810 and container label CJ-11209. This is a separate possible route to the 1938/1939 orders and the 1942 order.

The precise relevant issue(s), pages, current availability and order text remain unverified. These catalogue records are **not** cited as evidence for any clock rule. The candidate 1942-11-01 date remains sourced to the undated handwriting; both Longshu and 120°E alternatives remain non-default. No civil-clock offset, operative date or geographic boundary changes follow from the holdings alone. NCCU's [published overseas ILL policy](https://www.lib.nccu.edu.tw/p/404-1000-281.php) limits formal requests to library-to-library and lists microfilm-copy fees; access or any independent-reader exception requires confirmation.

## 17 December — exact Xi’an 1949 newspaper reel

The [National Diet Library item catalogue for 群眾日報, reel 4](https://ndlsearch.ndl.go.jp/books/R100000002-Ia0000054201-i25319882) was directly retrieved. Bibliographic ID **a0000054201**, item **i25319882**, shelfmark **YB-AC28**, reel/通号 **4**, 35 mm microfilm made by the National Library of China, Beijing, with issue date coverage **1949-08-09 to 1949-12-31**; original newspaper publisher 群眾日報社. The general catalogue notes an original-paper gap on 1948-07-13, outside the targeted reel; it does not guarantee every issue or page in reel 4 survives.

This item-level catalogue is a concrete acquisition route for the 1949-11-01 reported railway notice and 1949-11-02 municipal directive effective 1949-11-03. Request a nonbinding check for the notices in the November 1–3 issues through the [NDL overseas remote photoduplication service](https://www.ndl.go.jp/en/copy/remote/overseas); exact page, issue completeness, registration and reproduction terms remain outstanding. The original notices were **not** retrieved. The catalogue is not linked as clock-rule evidence, and the prior non-default Xi’an candidate remains unchanged.


## 17 December — exact 1933 implementation day and 1935 railway rule

- [Original Guangxi report, printed p1/PDF p2](https://upload.wikimedia.org/wikipedia/commons/c/cc/NLC511-027032013010985-20171_%E5%BB%A3%E8%A5%BF%E7%9C%81%E9%87%87%E5%AE%9A%E6%A8%99%E6%BA%96%E6%99%82%E5%88%BB%E4%B9%8B%E7%B6%93%E9%81%8E.pdf#page=2): two independent direct visual readers confirmed the preface's ROC-year date 22-09-15 and explicit first-implementation-day wording. This corrects the earlier undecoded OCR; August retrospective notification, September 1 approval and September 15 implementation are three separate claims. The author-reported day supplies the date-level 110°E candidate boundary, not a time-of-day or universal household default.
- [1938 monograph, PDF p30](https://upload.wikimedia.org/wikipedia/commons/7/7e/NLC416-08jh009955-8845_%E5%BB%A3%E8%A5%BF%E6%A8%99%E6%BA%96%E6%99%82.pdf#page=30): the colophon specifies June publication; the earlier May publication assumption is withdrawn. Its printed p8/PDF p15 retrospectively describes an August 1933 directive; do not use this to erase the contemporary preface's day.
- [Railway Magazine 1935 vol.1 no.4, printed p10/cumulative p100/PDF p108](https://upload.wikimedia.org/wikipedia/commons/e/e3/NLC404-01J002279-58178_%E9%90%B5%E8%B7%AF%E9%9B%9C%E8%AA%8C_1935%E5%B9%B41%E5%8D%B74%E6%9C%9F.pdf#page=108): direct visual review of the contemporary August Railway Ministry affairs report gives **1935-07-25** as start of the railway-wide calibration prescription except northeastern Changbai railways. Common Zhongyuan time (120°E) is used for train operation/reference and daily radio calibration. Ping-Sui Pingdiquan and Longhai Tongguan station clocks follow Longshu (105°E); arrivals remain on the Zhongyuan reference, with westbound subtraction/eastbound addition of one hour. Two separate scope-specific rows are limited to the directly evidenced 1935 window (not a claimed cessation date). This is institutional procedure, not civil time or the unrecovered national 1948 railway order.
- [Official 2021 Guangxi Gazette facsimile catalogue](https://www.nlcpress.com/ProductView.aspx?Id=11681), ISBN 978-7-5013-7311-6: 91 volumes compiled by the Guangxi regional library; volume 38 brackets 1938 issue 54; volumes 48–49 cover the 1939 national-policy period; volume 76 covers issues 1496–1534 (September 26–November 11 1942), and volume 77 contains the November cumulative index. These are targeted acquisition leads only; the original 1938/1939/1942 change orders are still not retrieved.

## 17 December — primary Manchukuo decree and precise clock jump

Two original government gazette images are now directly visually verified in the National Archives of Japan's current native archive viewer, after identifying the migrated item IDs from [the official collection listing](https://www.digital.archives.go.jp/file/1230665). The old archive link redirects no longer resolve; the native PDFs preserve the Chinese original (upper) and Japanese translation (lower).

- [Government Gazette 715, 1936-08-06, PDF p71/printed p236](https://www.digital.archives.go.jp/img/719026#71), JACAR A06031000700: **Decree 133**, 135°E meridian mean solar time as the general domestic standard, effective 1937-01-01. Both language panels independently read 135°, not the automated OCR's erroneous 130° or decree numbers 332/333.
- [Government Gazette 813, 1936-12-05, PDF p58/printed p89](https://www.digital.archives.go.jp/img/718839#58), JACAR A06031001100: **State Council Notice 3** specifically implementing Decree 133, equates old local Dec 31 at 23:00 with Jan 1 at 00:00 on the new clock. Both language panels agree. With the preceding UTC+08:00 and new UTC+09:00 standards, this derives transition instant **1936-12-31 15:00 UTC** and old local gap [23:00,24:00).

The official standard candidate remains non-default for any given birth record: the new [conditional clock diagnostic](../../tools/timing_tests/china_historical_civil_time.py) distinguishes the valid old/new standard labels from the one-hour gap for the two adjacent dates without selecting actual record basis. Date-only lookups continue to include the old standard on its transition day and are not full-day time-of-day assertions. A gap-labelled record under an unverified clock basis does not establish error, fabrication or impossible occurrence. The 1932 transition and 1945 cessation remain distinct.

Additional public acquisition routes [Taiwan NDDS participation guide](https://ndds.stpi.niar.org.tw/doc/ndds_about.pdf#page=1), which describes institution-mediated domestic requests, and [Shanghai Library document delivery service](https://www.ssme.sh.gov.cn/public/product!serviceDetail.do?productId=2c91c28c6ed59ff4016ed99659ba45df) are catalogue/access leads only; no evidence of the missing 1948 railway, 1942 Guangxi or 1954 almanac contents follows.


### 2026-12-18 — primary 1932 administrative order and independent 1934 meridian; separate Kwantung jurisdiction

Direct National Archives of Japan Japanese-translation Gazette scans: [No. 2, printed p6/PDF p43](https://www.digital.archives.go.jp/img/718738#43), Order 4 dated April 1, 1932, orders provincial/open-port government work times unified on Xinjing time. [No. 2, printed pp9–10/PDF pp44–45](https://www.digital.archives.go.jp/img/718738#44), Instruction 10 dated April 15, directs departments, Civil Affairs and CER supervision to relay the rule, with public notices in provinces. [No. 6, printed p6/PDF p72](https://www.digital.archives.go.jp/img/718738#72), Instruction 473 dated April 8 and published May 10, requires regional subordinate offices to follow Xinjing time. These are Japanese translations, not the Chinese p7 cited by Zhu; no numerical meridian or exact switch hour in these three clauses. The order and later notifications are not evidence of universal compliance.

[1932 Journal of Geography 44(5), p298](https://www.jstage.jst.go.jp/article/jgeography1889/44/5/44_5_298/_pdf/-char/ja) gives contemporaneous corroboration: March 31 decision, capital Xinjing time equal to Dalian, expected one-hour difference to Japan; mentions three competing Harbin standards before unification. [1934 official Manchukuo Shixianshu, printed p6/NDL frame 7](https://dl.ndl.go.jp/pid/1146622/1/7), lower-right notes, directly prints mean time based on 120°E. This is numerical primary almanac evidence, not a numerical phrase in the April order or proof of a particular recorded birth clock.

**Kwantung** (separate jurisdiction): [JACAR A01200730900 / NAJ item 1688461 image 5](https://www.digital.archives.go.jp/img/1688461#5) contains a gazette extra with Kwantung Bureau Notice 84 dated August 6, 1936, setting 135°E for the Kwantung leased territory and South Manchuria Railway attached territory effective January 1, 1937, and abolishing 1907 Notice 35. The [September 11 covering letter, images 3–4](https://www.digital.archives.go.jp/img/1688461#3) directly names the previous 120°E standard and specifies old December 31 23:00 as new January 1 00:00. The derived instant is 1936-12-31 15:00 UTC. This independently confirms an identical *official* jump in the named adjacent jurisdiction. The 1907 notice is now recovered (see next section); exact end in 1945 and actual clock compliance unverified. The candidates for the leased territory, SMR attached territory and Dalian are distinct from Manchukuo/Harbin and do not extend to all railway activity or all China. The helper kwantung_official_transition_diagnostic returns a conditional one-hour gap or offset without default selection.

### 2026-12-18 — original 1907 Kwantung notice and postwar Northeast seasonal clocks

**Kwantung:** [Official Gazette no. 7166, printed p573, NDL frame 1](https://dl.ndl.go.jp/pid/2950512/1/1), lower-left notice, directly names Kwantung Governor-General Notice 35 dated May 14, 1907, requiring imperial Western Standard Time effective May 16. [Imperial Decree 167 (1895), NAJ 159142](https://www.digital.archives.go.jp/file/159142), Article 2, defines that time at 120°E; the 1936 covering letter also gives the numeric meridian. The territorial candidate now starts on the precise day; the original notice supplies neither previous offset nor switch hour. The [SMR company twenty-year history, 1927, p85/NDL frame 99](https://dl.ndl.go.jp/pid/1272721/1/99) separately reports that the company changed from Japanese Central to Western standard at midnight on May 16, one hour behind its preceding clock. The retrospective institutional record supplies the hour, but the precise old/new label convention and scope of company usage require confirmation; no territorial midnight or absolute fold asserted from it.

**Northeast liberated areas:** the retrospectively compiled [Jilin chronology, printed p35/PDF p36](https://www.jllib.com/szzy/jlsbnjs/201101/P020110118730824947128.pdf#page=36) reports Shanghai standard 120°E adoption from April 1, 1947. The original April order remains unavailable. Four directly checked later administrative notices establish the separate seasonal order chronology:

| Actual issue/page | Effective day | Direct content and limits |
|---|---|---|
| [Vol 1 issue 4, printed p56/PDF p14](https://upload.wikimedia.org/wikipedia/commons/e/e7/NLC511-023031103090242-57659_%E6%9D%B1%E5%8C%97%E8%A1%8C%E6%94%BF%E5%B0%8E%E5%A0%B1_%E7%AC%AC11%E5%8D%B7.pdf#page=14) | 1947-05-11 | April 25 notice advances clock one hour to Shanghai summer time; radio announcements; no hour. May 26 railway approval keeps the old clock permanently, offset unspecified. |
| [Vol 1 issue 5, printed p102/PDF p48](https://upload.wikimedia.org/wikipedia/commons/f/f1/NLC511-023031103090242-55065_%E6%9D%B1%E5%8C%97%E8%A1%8C%E6%94%BF%E5%B0%8E%E5%A0%B1_%E7%AC%AC3%E5%8D%B7.pdf#page=48) | 1947-11-07 | Restore winter time; date-specific correspondence old noon = new 11:00 on the 7th. Strong evidence of a one-hour reversal, but not a literal instruction to switch at noon. |
| [Vol 2 issue 2, printed p31/PDF p33](https://upload.wikimedia.org/wikipedia/commons/9/9e/NLC511-023031103090242-55067_%E6%9D%B1%E5%8C%97%E8%A1%8C%E6%94%BF%E5%B0%8E%E5%A0%B1_%E7%AC%AC5%E5%8D%B7.pdf#page=33) | 1948-06-15 | June 12 notice advances one hour; old noon corresponds to new 13:00; explicitly keep railway clock fixed. Hour illustration is not a dated switch. |
| [Vol 2 issue 5, printed p25/digital frame 27](https://commons.wikimedia.org/wiki/File:CADAL03016040_%E6%9D%B1%E5%8C%97%E8%A1%8C%E6%94%BF%E5%B0%8E%E5%A0%B1.djvu?page=27) | 1948-10-01 | September 12 notice returns one hour to winter time; old 13:00 corresponds to noon; exact switch hour unspecified. |

The file-bundle numbers do not equal the printed volume/issue numbers. These orders apply to Northeast liberated areas, not all Northeast China, all Harbin/Dalian records, Soviet/ROC-held territory, or the exempt railways. Both annual overlays are non-default (start/end day marked uncertain within day). If the base 120°E retrospective report applies, the summer candidate is UTC+9. The 1947 explicitly dated correspondence additionally makes a noon-transition interpretation testable: only under that interpretation the local [11:00,12:00) hour repeats; UTC candidates additionally require the +9/+8 base assumptions. The helper northeast_liberated_1947_winter_noon_hypothesis labels both assumptions and returns both candidate instants, not a confirmed exact change hour or selected birth clock.

**Anshan:** [Matsumoto 1996, p161/PDF p15](https://ousar.lib.okayama-u.ac.jp/files/public/4/41618/2016052804283565911/oer_028_1_147_174.pdf#page=15), drawing on a contemporary company clerk's diary (source Y described on p154), reports a change to Chinese standard time on 1945-09-30. Original diary selection in [1957 collection, NDL PID 2489216](https://dl.ndl.go.jp/pid/2489216) is an access lead only. The offset and shift hour remain unknown. This does not establish the official 1945 cessation date for Dalian/Kwantung.

**Yan'an:** [NDL holdings list](https://ndlsearch.ndl.go.jp/rnavi/asia/post_47) lists Liberation Daily microfilms YB-AC18 and YB-187 covering the date of the reported February 6, 1945 original notice. [East View archive description](https://www.eastview.com/resources/newspapers/jiefang-ribao/) likewise describes full-page Yan'an images for 1941–1947. These are acquisition leads, not inspected source pages; no Huaxi rule is upgraded from them.

### 2026-12-18 — Shanghai city order and Beiping broadcast reference, 1949

- [Shanghai Military Control Commission policy/decree compilation, printed p4/PDF p14](https://upload.wikimedia.org/wikipedia/commons/2/27/SSID-13163573_%E4%B8%8A%E6%B5%B7%E5%B8%82%E8%BB%8D%E7%AE%A1%E6%9C%83%E6%94%BF%E7%AD%96%E6%B3%95%E4%BB%A4%E5%8C%AF%E7%B7%A8.pdf#page=14), right-hand municipal notice 用字第一號 dated May 31, directs the city to use Beiping time from June 1 zero hour and correct standard clocks. Original image inspected. Date/hour is an administrative label; the notice does not specify a numerical meridian, old clock, rollback amount or old/new label convention.
- [People's Daily, July 10, 1949 p1 top right](https://archive.org/download/renminribao-1949.07.10/page/n0.jpg), original Xinhua July 9 wire, reports a new daily broadcast from July 8: Beiping 01:00 corresponds to approximately Greenwich 17:00 (previous GMT day). This directly anchors a nominal eight-hour reference for the reported broadcaster schedule, not an exact-second calibration, initial switch day or general civil clock. The Shanghai order's named reference is conditionally +08 if unchanged through the July report; the newly encoded city candidate is non-default and bounded to 1949.
- [Shanghai broadcasting history](https://guangdianyanjiu.smgtech.net/e/action/ShowInfo.php?classid=14&id=705), footnote 22, cites June 1, 1949 Xinmin Bao evening edition p2 for a one-hour rollback. This was secondary attribution, not the direct municipal notice. The exact Xinmin Bao page is now recovered below; earlier China Press May 1 p5 and North-China Daily News June 1 p1 remain retrieval targets. Do not infer an exact fold or UTC instant.
- Separate nominal ROC April 23 telegram 22883 ([NLC catalogue E1068952](https://gaz.ncl.edu.tw/detail.jsp?sysid=E1068952), summer issue 19 p296) and April 28 telegram 24214 ([E1061042](https://gaz.ncl.edu.tw/detail.jsp?sysid=E1061042), summer issue 23 p342, Executive Yuan telegram 京機145) prescribe a one-hour advance May 1 00:00 through September 30 24:00. The government catalogue and [primary-text transcription](https://zh.wikisource.org/wiki/電省屬各機關學校為奉行政院電知本年夏令時間仍照成例鐘點撥早一小時_(民國38年臺灣省政府代電)) are available; the original image links failed. Oct 1 is merely normalized date for lookup. This is a non-default nominal policy scope, not actual mainland or individual Taiwan clock implementation. Do not conflate it with the June municipal change.
- Bounded title search of the [Northeast Administrative Guide/Gazette bibliography](https://spc.jst.go.jp/cad/literatures/download/5793) returned the previously inspected 1947/48 notices and railway exception, not a 1949 new clock-order title; other series and newspaper records remain open. At the earlier checkpoint the Macau archive search recovered surrounding frames only; targeted retrieval has since succeeded (below).


### 2026-12-18 — five additional original Macau legal notices

| Source | Direct rule | Unresolved label/absolute offset |
|---|---|---|
| [Portaria 204, *Boletim Official* no.44, p360, signed 1904-10-21](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1904_10/MO_AH_PUB_BO_1904_10_00025_Grey.JPG) | Macau peninsula and dependent adjacent islands enter the Greenwich 120°E reference from October 30 inclusive; clocks advance 25m50s relative to S. Paulo do Monte fortress mean time. | Derived fortress reference +07:34:10 = +08:00 minus 25m50s. Exact switch hour, earlier effective interval, and any record's actual local clock unknown. |
| [DIL 732, *Boletim Oficial* no.51, 1941-12-20, p874](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1941_12/MO_AH_PUB_BO_1941_12_00014_Grey.JPG) | Art.1 advances colony clocks one hour at 23:00 December 21, distinct from immediate legal effect and Art.3 office timetable. | Neither old/new offsets nor explicit clock label pair. Under pre-change label and compiled +08→+09, gap December 21 23:00–December 22 00:00, nominal GMT transition December 21 15:00. |
| [Portaria 3434, supplement no.8, 1943-04-17, p247](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1943_04/MO_AH_PUB_BO_1943_04_00014_Grey.JPG) | One-hour advance at 23:00 April 30; May 1–September 30 office schedule, with special-office exception. Invokes Art.1 of DIL 781. | Conditional gap April 30 23:00–May 1 00:00, with compiled +09→+10 nominal GMT April 30 14:00. |
| [Portaria 3504, no.20, 1943-09-25, p495](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1943_09/MO_AH_PUB_BO_1943_09_00022_Grey.JPG) | One-hour rollback at 23:00 September 30; winter schedule from October 1. Invokes Art.1 of DIL 781. | Conditional repeated September 30 22:00–23:00, compiled +10→+09, nominal GMT September 30 13:00. |
| [Portaria 3843, no.39, 1945-09-29, p332](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_09/MO_AH_PUB_BO_1945_09_00017_Grey.JPG) | One-hour rollback at **24:00** September 30; distinct from 1943 23:00. Winter schedule from October 1; cites DIL 781. | Conditional repeated September 30 23:00–October 1 00:00, compiled +09→+08, nominal GMT September 30 15:00. |

All five originals visually inspected; precise relative shifts and numeric 1904 zone are direct. Later numerical offsets depend on the earlier reference plus intervening clock history/independent compilation, not wording in each order. The repeated or skipped intervals are half-open and assume the specified hour is the old-clock label. The 1904 territorial rule is not a regional China standard; legal office hours are not a measurement of civil compliance. The 1943 date-level seasonal lookup now has explicit transition days, while the 1942 month ambiguity remains. The [1944 spring Portaria 3595, April 22 p158](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1944_04/MO_AH_PUB_BO_1944_04_00014_Grey.JPG) and [1945 spring Portaria 3777, April 21 p140](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_04/MO_AH_PUB_BO_1945_04_00014_Grey.JPG) were also directly inspected: both cite DIL 781 and prescribe May–September office hours, 09:00–13:30 on working days, plus special-office schedules; neither contains a clock adjustment clause. These are positive office-schedule witnesses, not proof that other notices did not order shifts. The [1942 bilingual issue summary](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1942_10/MO_AH_PUB_BO_1942_10_00001_Grey.JPG) does not name rollback day/month. A full 1944–45 intervening-order search and actual individual clock basis are still unresolved. Diagnostic `macau_wartime_transition_hypothesis` requires explicit pre-change-label and compiled-offset assumptions; if only relative assumption is selected it exposes fold/gap labels without UTC.

### 2026-12-18 — Shanghai original newspaper rollback and two midnight-label hypotheses

Official modern-history portal [issue reader](https://www.modernhistory.org.cn/#/Detailedreading?title=%E6%96%B0%E6%B0%91%E6%8A%A5%E6%99%9A%E5%88%8A&id=86764172&fileCode=1905_bz_00000090&docType=bz&treeId=107240561&bzId=1949-06-01&dirCode=1949-06-01&uniqTag=1949-06-01&contUrl=https%3A%2F%2Fiiif-json.modernhistory.org.cn%2F1905_bz_00000090%2F19481201%2F1948-12-01.json) and [exact dated IIIF manifest](https://iiif-json.modernhistory.org.cn/1905_bz_00000090/19490601/1949-06-01.json) identify Xinmin Bao evening issue June 1, 1949, p2 canvas 107240562/image 00154695 (Fudan University History Department attribution). The boxed item 統一時間 / 撥回一點鐘 in the upper-right of p2 was visually read in the public viewer. It explicitly reports the citywide instruction to use Beiping time from that day and roll clocks back one hour. Standalone IIIF image service returned access restriction; viewer was sufficient for direct reading. The direct municipal notice separately specifies June 1 zero hour; neither source explicitly states whether that label is old or new.

| Interpretation of zero hour | Old-clock label → new-clock label | Conditional repeated local labels | Nominal GMT switch, assuming June Beiping +08 |
|---|---|---|---|
| Old midnight | June 1 00:00 → May 31 23:00 | May 31 23:00–June 1 00:00 | May 31 15:00 |
| New midnight | June 1 01:00 → June 1 00:00 | June 1 00:00–01:00 | May 31 16:00 |

The later July broadcaster correspondence is approximate and continuity to June 1 remains conditional. Under that assumption only, old +09/new +08 are nominal derived offsets. The helper `shanghai_1949_midnight_rollback_hypotheses` returns both arms with optional UTC candidates, no selection or identification of an individual's actual clock. Original May 1 China Press and June 1 North-China Daily News remain useful independent acquisition targets.

### Additional exact Xi'an newspaper issue access, not a clock claim

The official modern-history portal exposes exact dated *Qunzhong Ribao* issue manifests: [November 1](https://iiif-json.modernhistory.org.cn/0001_bz_10000216/19491101/1949-11-01.json) (canvases 227179456/457), [November 2](https://iiif-json.modernhistory.org.cn/0001_bz_10000216/19491102/1949-11-02.json) (458/459), [November 3](https://iiif-json.modernhistory.org.cn/0001_bz_10000216/19491103/1949-11-03.json) (460/461). Each represents two facing-page spreads; the source attribution is CASS Institute of Modern History. All six spreads for November 1–3 now loaded visibly in the public reader, accessible through the [Nov 3 reader](https://www.modernhistory.org.cn/#/Detailedreading?title=%E7%BE%A4%E4%BC%97%E6%97%A5%E6%8A%A5&id=113235114&fileCode=0001_bz_10000216&docType=bz&treeId=227179460&bzId=1949-11-03&dirCode=1949-11-03&uniqTag=1949-11-03&contUrl=https%3A%2F%2Fiiif-json.modernhistory.org.cn%2F0001_bz_10000216%2F19470701%2F1947-07-01.json) date selector. All available spreads received visual headline/short-notice review, including top, middle, bottom and gutters; no target article identified. Crucially the November 1 masthead declares six printed pages while the two captured spreads show printed pages 1/4 and 3/2 only. Pages 5–6 are missing from this digital representation and are priority acquisition targets, including the already identified NDL microfilm reel. November 2 and November 3 each declare four pages and appear complete (Nov 3 issue 1215). This is not a character-by-character body-text transcription, nor a claim the target notice was absent from the original. No historical rule or offset changed from this review.

### 2026-12-18 — Macau 1944 winter schedule and bounded 1945 issue contents

- [Portaria 3641, Boletim Oficial no.39 p340, signed 1944-09-23](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1944_09/MO_AH_PUB_BO_1944_09_00016_Grey.JPG), directly inspected left page right column: invokes DIL 781 art.1, prescribes 1944-10-01 to 1945-04-30 office hours 09–13 and 15–17, Saturdays 09–13. Its sole substantive clause is an office schedule, not a clock change. [September 23 cover](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1944_09/MO_AH_PUB_BO_1944_09_00015_Grey.JPG) confirms topic; [September 30 no.40 cover](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1944_09/MO_AH_PUB_BO_1944_09_00020_Grey.JPG) has no listed clock order.
- Seven consecutive ordinary-gazette contents pages visually checked: [Aug 11 no.32](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_08/MO_AH_PUB_BO_1945_08_00004_Grey.JPG), [Aug 18](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_08/MO_AH_PUB_BO_1945_08_00008_Grey.JPG), [Aug 25](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_08/MO_AH_PUB_BO_1945_08_00012_Grey.JPG), [Sep 1](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_08/MO_AH_PUB_BO_1945_08_00015_Grey.JPG), [Sep 8 no.36](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_09/MO_AH_PUB_BO_1945_09_00005_Grey.JPG), [Sep 15](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_09/MO_AH_PUB_BO_1945_09_00008_Grey.JPG) and [Sep 22](https://igallery.icm.gov.mo/Images/Archives/BO/MO_AH_PUB_BO_1945_09/MO_AH_PUB_BO_1945_09_00012_Grey.JPG). None lists a clock-change order before the already confirmed Sep 29 Portaria 3843. This bounded negative evidence and the directly read 1944 winter office-only schedule support, but cannot establish, continuity of the compiled +09 wartime candidate. Supplements, orders outside the range and actual local clocks are not excluded; no registry rule, confidence or default changed.
- The public Macao Library periodical calendar for A Voz de Macau 1942 returned only Jan 15 and Dec 22 date entries; targeted Oct/Nov dates were unavailable there. The library's [historical reference service](https://www.library.gov.mo/en/service-guide/reference/macao-info), [onsite WWII clipping collection](https://www.library.gov.mo/en/library-collections/e-resources/digital-collection) and [Jornal Va Kio archive](https://www.library.gov.mo/zh-hant/library-collections/e-resources/children-study) provide targeted lawful access routes. Search October 10–18 and November 15–18 1942 for official clock notices. No contemporary rollback-month page verified; preserve October 17 and November 17 alternatives.

### 2026-12-18 — targeted regional newspaper holdings and institutional reference evidence

- Guangxi: [Minpaku catalogue AA12807778](https://opac.minpaku.ac.jp/webopac/ctlsrh.do?ncid=AA12807778&search_mode=detail&tab_num=0&locale=en), [CiNii](https://ci.nii.ac.jp/ncid/AA12807778?l=en), identifies original-issue **Guangxi Ribao** microfilm, call 012 / SB21146912, 1937–49; long issue intervals through March 1944 are catalogued, but the exact November 1, 1942 issue survival/date mapping is not established. This is separate from the provincial gazette. Specific prior studies cite Guilin editions [Oct 1 / Dec 7 1942](https://xwxz.cbpt.cnki.net/portal/journal/portal/client/paper/2e2f505a101edfd60b22aad6112bab25) and [Oct 9 1942](https://xwxz.cbpt.cnki.net/portal/journal/portal/client/paper/f3139aca7f591dc49ac2c30522b7ae37); these do not prove survival of the target issue. A second primary-image access route is [CEPIEC Ta Kung Pao database](https://www.cepiec.com.cn/info/81.cshtml) Guilin edition 1941–44, 5,024 scans with possible gaps; institutional notices [Tsinghua](https://lib.tsinghua.edu.cn/info/1076/2266.htm) and [PKU](https://www.lib.pku.edu.cn/portal/cn/news/0000001611). Priority browse Oct 27–Nov 5 1942. Neither target notice nor date-specific newspaper issue inspected.
- Yan’an: active institution-only original image trials for Yan'an University organ newspaper database, [BNU Zhuhai Nov 6–Dec 31 2026](https://library.bnuzh.edu.cn/zy/zydt/a8f0d9fd4cbd4e13b8166808240fe67a.htm) documenting search and restricted preview, [Henan Normal University Dec 11](https://www.htu.edu.cn/lib/2026/1211/c20637a417591/page.htm). These describe access, not target contents. [Shaanxi archive official response](https://daj.shaanxi.gov.cn/Message/View/2089) says relevant border government records are at Central Archives; access approval required, exact item not confirmed. [US diplomatic dispatch Sept 21 1944](https://history.state.gov/historicaldocuments/frus1944v06/d443) reports experimental Yenan broadcasts from Aug 15 using GMT for international Morse transmissions. This is a schedule reference, no local clock conversion and not the 1945 Huaxi directive.
- Chengdu: [People's Daily Jan 6 1950 p1 transcription](https://cn.govopendata.com/renminribao/1950/01/06/1/) reports Xinhua's account that local 川西日报 began January 1. Target Jan 6–8 editions; [Chengdu Library](https://www.cdclib.cn/books/census.html) offers local newspaper/reproduction services and describes holdings from 1950, but this title/date is not specifically confirmed. No local directive or clock transition read.
- Tibet: matching [People's Daily Nov 5 1957 p8 transcription](https://cn.govopendata.com/renminribao/1957/11/05/8/) and [Wikisource witness](https://zh.wikisource.org/wiki/人民日報/1957/11/05) explicitly report a Lhasa scientific satellite observation in Beijing time. Original scan not yet read. This is evidence of reported time convention, not evidence that local civil clocks were synchronized in 1957, and does not resolve the 1959/1960 local transition candidates.
No new clock default or registry rule added; archive routes and institutional reference evidence are kept distinct from verified local-clock implementation.


## 1962 direct contemporary counterevidence to a universal Tibet switch

A visually inspected primary printed Xinhua reprint by Zhang Feng, [新湖南报 1962-08-18, p4, PDF p69](https://upload.wikimedia.org/wikipedia/commons/d/d4/NLC511-012031312030011-52393_新湖南報_第157卷.pdf#page=69), describes the Shanghai Observatory's broadcast Beijing Time as 120°E/East Zone 8, adopted generally across the country with explicit Xinjiang and Tibet exceptions. Masthead and final column inspected separately at magnification; the OCR omitted the critical sentence. The same Xinhua report appeared in [People's Daily 1962-08-14 p2](https://zh.wikisource.org/wiki/人民日報/1962/08/14) (electronic text only; not an independent news report). A separate [1957-12-29 p8 explanatory article](https://zh.wikisource.org/wiki/人民日報/1957/12/29) likewise describes 120°E as generally used except Xinjiang/Tibet, but its original scan remains uninspected. This strengthens the distinction between reference/broadcast time, actual local usage, and institutional reporting (1957 Lhasa satellite report in Beijing Time).

The 1962 report is later than both competing 1959/1960 retrospective Tibet switch claims; it challenges the inference of a **complete region-wide change** by those dates. It does not state an alternative Tibetan or Xinjiang offset, show that every local clock rejected Beijing Time, prove uninterrupted +06 usage, or supply a legal adoption date. Registry records retain the conflicting +08 candidates and expose dated adoption observations separately via `clock_adoption_observations_for_region`. No 1962 conversion candidate or new exact transition day is inferred. The original 1954 almanac and 1948 Traffic Gazette issue 14 remain unresolved. A commercial catalogue of neighboring Traffic Gazette issues omits no14; a 2020 reprint-set catalogue (ISBN 9787555412045) mentions the series but does not establish the issue's contents. Exact Peking University Library holding remains the preferred acquisition route.


## Independent foreign chart and Tibetan newspaper acquisition lead (1962)

Directly inspected original [British Admiralty World Time Zone Chart No. 5006](https://commons.wikimedia.org/wiki/File:Admiralty_Chart_No_5006_World_Time_Zones,_Published_1962.jpg), edition 13 April 1962 (bottom margin; Crown Copyright 1962). Separate zoom checks confirm zone labels −8 in Tibet, the present-day Xinjiang region and China proper, and −9 in Manchuria. The chart legend gives the opposite sign convention to modern UTC offsets: subtract eight/nine hours from local clock to obtain GMT; the land depiction describes time normally kept. In modern notation these are +08:00 and +09:00 respectively. This is a contemporary **foreign nautical/cartographic representation**, not a domestic civil-time order, observed household clocks, or proof of regional transitions. Its Tibet/Xinjiang +08 portrayal differs from the August 1962 domestic Xinhua report's explicit exceptions; different scope, foreign knowledge or timing could contribute. Neither source alone decides actual birthplace civil time. No offset registry or conversion rule changes.

A new [digitized Tibetan newspaper corpus (1950–1965)](https://zenodo.org/records/20795805) provides OCR/text and source image identifiers; [search portal](https://tibetcorpus.uni-leipzig.de/search/). A bounded imperfect OCR search of Tibet Daily, July 15–November 1, 1962, located two foreign-event reporting references to Beijing time (Aug 15 p2 and Aug 16 p1, image not verified), not a local standard or transition. No negative proof from OCR. The [US official publications catalogue, March 1951 p67](https://www.govinfo.gov/content/pkg/GOVPUB-GP3-684807f057b3247d62efd68c10eb3af3/pdf/GOVPUB-GP3-684807f057b3247d62efd68c10eb3af3.pdf#page=67) lists Hydrographic Office Chart 5192, December 1950, 16th ed., entry 5410, as a further exact acquisition lead, not inspected map contents. The original 1948 Traffic Gazette no. 14 and 1954 astronomical almanac page remain pending.


## 18 December extension — recovered 1918 Harbin marginal clock comparison

Reinspection of the original [JACAR B12081039400 PDF](https://www.jacar.archives.go.jp/content/item/aj12/C200161664300/raw/B12081039400.b3_0100.3-2283.00000326.pdf#page=3), dated 1918-01-12 concerning the 1918-01-11 CER restoration, identified a small vertical handwritten marginal addition on the third PDF page, archival frame 0328 (not the preceding frame 0327):

> 午前十一時二十三分＝日本時刻正午

It reads “11:23 a.m. = Japan time noon.” Contemporary Japan's ordinary central standard was 135°E, GMT+09:00, under [Imperial Ordinance No. 51](https://laws.e-gov.go.jp/law/119IO0000000051); the [National Archives](https://www.archives.go.jp/naj_news/10/anohi.html) distinguishes the central and restricted western standards. Assuming the consular comparison uses the ordinary central standard, the restored Harbin clock was 37 minutes behind it: +09:00 − 00:37 = **+08:23** (30,180 s). The original explicitly reports restoring the prior local standard by making the CER clock one hour slower; the immediately preceding clock therefore derives as **+09:23** (33,780 s). These are modern UTC-offset representations of the historical GMT relation, not literal UTC offsets printed in the source. PDF SHA-256: `76b6b3cf30d993f10c06752cb2ac9f958513e517627b2736d5680d4ed97a5733`.

This supersedes the earlier negative finding about the 1918 record. The comparison supports a non-default railway/local-standard candidate in a deliberately narrow Jan 11–12 lookup window (restoration date and report date), not a legally bounded use interval; no cessation on Jan 12 is asserted. No exact restoration hour, continuity of either absolute offset across the full 1917–1918 relative overlay, or household/institution-specific record clock is established. The immediately preceding derived clock is retained as relation metadata, not an independent base candidate to which the one-hour DST overlay could be applied again.


### Additional direct railway/travel witnesses

- March 1922 revision of *鮮満支観光旅程*, prepared by the South Manchuria Railway Korea–Manchuria Guide Office, [NDL 965084 viewer 19, printed p.20](https://dl.ndl.go.jp/pid/965084/19) ([original IIIF image](https://dl.ndl.go.jp/api/iiif/965084/R0000019/full/full/0/default.jpg), SHA-256 `e45bbc63819b71b6915dc12d74259aea891ccf3719961b17411c91f4b7fdc590`). The table 標準時 compares mainland South Manchuria and Chinese railways at noon, South Manchuria Korea line and Japanese Railway Ministry line at 13:00, and the CER at 12:23. It instructs travelers to advance their watches by 23 minutes from Changchun to Harbin. Derivation using Japanese central GMT+09:00: **+08:23**. The March 1–31 date-query window denotes the publication month, not actual effective or cessation dates; this remains a non-default railway-clock candidate, distinct from the +08:26 witnessed in 1924/1925.
- *内地・鮮満・支那・西利・台湾・樺太全国鉄道旅行案内* (1922), [NDL 964410 viewer 306, p.568](https://dl.ndl.go.jp/pid/964410/306) ([original IIIF image](https://dl.ndl.go.jp/api/iiif/964410/R0000306/full/full/0/default.jpg), SHA-256 `3805000657da4855431d74ce99f53c42898a8ff78f4f4953ff488b80c59c8985`). Independently says South Manchuria Railway noon is CER 12:23. Relative corroboration only.
- *哈爾濱商品陳列館パンフレツト*, numbers 61–70, April–August 1927 bound-volume catalogue date, [NDL 1886278 viewer 65, p.45](https://dl.ndl.go.jp/pid/1886278/65) ([original IIIF image](https://dl.ndl.go.jp/api/iiif/1886278/R0000065/full/full/0/default.jpg), SHA-256 `06a2bcd21e9632553132e005039389781c61fa52c0c353b51a67ae2116e5850c`). Explicitly equates South Manchuria Railway noon and CER 12:23. The precise issue date and absolute anchor are not established; retain the +23-minute relation without assigning an absolute offset or dismissing the differing 1924/1925 +26 and 1926 Bradshaw +83-minute evidence as errors.

All three originals and their NDL IIIF bibliographic manifests were inspected. These publication-specific railway witnesses constrain the chronology but do not demonstrate continuity, date of a change, or the clock used by any personal birth record.


### 2026-12-18 — Harbin late guide witnesses, unrelated to the legacy +08:30 database claim

See the [direct edition collation](china-harbin-time-timeline-20261212.md#later-edition-collation-1919-and-19281932-2026-12-18) for eight original scanned witnesses, catalogue dates and page locators. New +08:26 candidates derive only from relative railway tables compared with Japanese central GMT+09:00; 1932 colophon fixes the last corrected edition publication day 1932-08-20. The year and day lookup bounds do not establish adoption or cessation. The separate 1919 +20-minute CER/SMR passenger instruction and 1929 +26-minute instruction remain relative-only registry rows. This does not resolve the +23/+26/+83 contrasts or the actual civil/household clock.
