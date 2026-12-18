# Wang Caisan's attributed continuous daily Dou Jun cursor

## Source and competing coordinate formula

The [publisher's description of Dou Shu Xuan Wei](https://publish.sunyata.hk/archives/20), lines 82–89, dates Wang Caisan's (王裁珊/王栽珊) two-fascicle work to 1935 and reports later abridgment. Question 21 survives in [association transcription, lines 96–98](https://qqqtseng.pixnet.net/blog/posts/9436885099) and [ECFA transcription, lines 49–50](https://abcetgtv.pixnet.net/blog/posts/6001099278). Both contrast restarting the daily count on each monthly palace with counting successive days continuously from the annual Dou Jun through months of either length. The answer prefers the latter. These are electronic transcriptions attributed to the historical work, not an inspected original page or independent recensions. The association text numbers this question 21.

Let D be an externally supplied annual Dou Jun branch (Zi=0), d the lunar day in a regular month, and L_i the actual supplied lengths of the completed regular lunar months. The attributed continuous-day arm is (D + sum(L_i) + d - 1) mod 12. The competing [edited Jielan ordinal rule](https://shixingji.club/public/ziweidoushujielan#zwjl-6-55) and existing modern iztro kernel reset the daily count at the monthly anchor: (D + m - 1 + d - 1) mod 12 with m the effective ordinal month.

For D=0, month two day one lands at 5 after a 29-day month or 6 after a 30-day month under the continuous arm, rather than 1 under the reset arm. Both agree throughout the first month. The difference is a real coordinate change, not a weighting change.

`tools/timing_tests/ziwei_wang_daily_cursor.py` compares the two on explicitly supplied non-intercalary lunar month sequences only. No selection of birth/target calendar, leap-month handling, Wang monthly palace, hourly direction or event outcome is implemented. The question reports hour counting begins from the day, but no complete rule is inferred. Actual calendar date conversion and leap months need source-specific evidence before full integration.

## Further source-specific conflicts (not implemented as outcome rules)

Wang Q22 rejects the adverse flying trio 奏書/將軍/直符, in part because 奏書 is favorable within another source-local family, and favors an annual three-killer family. Q19 explicitly keeps the natal lunar year's stem-branch despite an intervening Li Chun for this method. These are attributed transcription claims; source page and exact implementation remain open.

The [Quanshu W Vol II](https://zh.wikisource.org/wiki/紫微斗數全書/卷二) annual Tai Sui clause names distinct positive and adverse actors, whereas its general Dou Jun clause does not name actors. [W Vol III](https://zh.wikisource.org/wiki/紫微斗數全書/卷三), line 262, associates moving-limit encounters with two branch-specific groups; [Shidian V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm), lines 54–55, and [Nanyang section 50](https://www.chenshupaipan.com/books/1/3281.html), line 8, have parallel text. Their potential branch/role/layer bindings, glyph differences and the meaning of literal 空 require another clause-by-clause check. No generic positive/adverse status is transferred to the Dou Jun cursor. None of these coordinate or provenance checks tests predictive validity.
