# Zi Wei: Four Transformations, moving stars and natal binding

Task: astro-research-timing-method-coverage-20261206. Extends the [annual families and calendar bridge](ziwei-annual-families-calendar-20261210.md). The parent outcome remains open: find and independently test source-defined methods against dated life events. This checkpoint adds generic calculation coverage, not new predictive evidence. No private inputs or scores.

## Four transformations (四化)

Four marks—Lu, Quan, Ke, Ji—modify already-placed natal stars. They are not four independent mobile stars. Ten stems each select four named stars. The following complete table witnesses are independently selectable; the local differences below are relative to the first, not a combinatorial menu of hybrid rows.

| Witness ID | Source and local differences |
|---|---|
| quanshu_vol2_transcription | [Volume II chart-casting text, paragraphs 29–33](https://sndmp.com/library/quanshu/v2-01); [parallel commentary, lines 34–36](https://ziwei.ist/en/learn/classics/anshen-ming-li). Geng Ke=Tai Yin, Ji=Tian Tong; Ren Ke=Tian Fu. These parallel transcriptions do not establish independent recensions. |
| iztro_southern_manual | [iztro v2.6.5 placement manual §18](https://docs.iztro.com/zh_TW/learn/setup). Ren Ke=Zuo Fu instead of Tian Fu. |
| ncc_manual | [NCC placement manual, 安四化星](https://ncc.com.tw/fate/paleo/gv/gv_15.htm). Wu Ke=Tai Yang instead of You Bi; Geng Ke=Tian Fu instead of Tai Yin. Ren matches Vol II. |
| nanyang_7vol_transcription_provisional | [Nanyang Hall seven-volume edition, Vol III, section 20](https://www.chenshupaipan.com/books/1/3212.html), coarse electronic transcription. Geng Ke=Tian Tong, Ji=Tian Xiang. The odd Ji target is kept as a literal exploratory transcription, not verified against a page image; normalization of 巳 to 己 follows the ordered stem row and the site's gloss. |

A scanned table in the Chun Zai Tang collected volumes, [vol 97, PDF p.72](https://upload.wikimedia.org/wikipedia/commons/5/57/NLC892-GBZX0301010898-252714_%E6%98%A5%E5%9C%A8%E5%A0%82%E5%85%A8%E6%9B%B8_%E4%B8%89%E4%B8%89%E4%BA%8C%E5%8D%B7_%E7%AC%AC97%E5%86%8A.pdf#page=72), surfaced a possible Geng Ji=Wen Qu variant in the extracted table. The page screenshot failed, so this possible further witness is not admitted as verified or executable in this pass. Other variants may exist; no exhaustiveness claim.

The annual extension uses the current year's stem; the decade extension uses the original natal stem of the active decade palace. Sources: [iztro §49](https://docs.iztro.com/zh_TW/learn/setup), [Ziweicn §§42–43](https://www.ziweicn.com/ziweirumen/ziweijichu/3085.html), [modern decade and annual calculation explanation](https://knowyourbazi.com/ziwei/daxian-liunian). This is a declared modern extension of the natal tables, not proof that every historical witness taught that exact composite. The output records the selected table and scope. The rotated annual palace mapping uses current year branch as its Life palace, while the natal map remains unchanged. Missing natal star positions remain unknown, never assigned to a convenient house.

## Mobile stars (流曜)

The current-year Lu/Yang/Tuo stem ambiguity in the 7 December note is resolved for the explicit example: [Libo's parallel classical text under 安流祿流羊流陀訣](https://libokang.com/zh-hant/classics/ziwei/the-complete-book-of-purple-star-astrology/) describes the Ji-Chou *current* year separately from a Jia-Zi natal chart. This agrees with the modern transits. The previous calculator is preserved; no reclassification of the separate natal Lu/Yang/Tuo placements.

- Lu Cun from period stem; Qing Yang one branch forward, Tuo Luo one backward.
- Kui/Yue: [Vol II chart-casting paragraphs 16–17](https://sndmp.com/library/quanshu/v2-01) versus [iztro §14](https://docs.iztro.com/zh_TW/learn/setup) and [NCC](https://ncc.com.tw/fate/paleo/gv/gv_15.htm). [Modern collation](https://zhizhou.app/method/ziwei-kuiyue) explicitly supports ordered literal classical and modern alternatives. Bing/Ding classical Pig/Dog vs modern Pig/Rooster; Xin classical Tiger/Horse vs modern Horse/Tiger. The other seven stem rows agree.
- Moving Chang/Qu: [Ziweicn §42](https://www.ziweicn.com/ziweirumen/ziweijichu/3085.html) gives complete branch tables, including repeated Bing/Wu and Ding/Ji positions. Do not mechanically count ten distinct non-tomb positions. Iztro §48 restricts moving Qu to the Zhongzhou convention; explicit inclusion/exclusion retained, not automatically tied to a Four Transformations table.
- Moving Horse: [iztro §§16,49](https://docs.iztro.com/zh_TW/learn/setup): year branch for annual Horse, major-limit branch for decade Horse. The four source trine mappings are preserved. Monthly/day/hour callers must supply valid period Gan-Zhi separately; no claim that their Life-palace branch is their Gan-Zhi branch.
- Annual Jie Shen: [iztro §21](https://docs.iztro.com/zh_TW/learn/setup) explicitly describes annual Jie Shen as mobile. Its current-year backward-from-Dog arm and the earlier natal-year reading of the verse are returned separately. No silent change to the old API.
- The twelve Year-front and General-front cycles, four flying stars, and Three Killers retain their prior distinct source scopes. Natal and moving stars with similar names are not merged or pooled.

## Bounded natal core

[Volume II chart-casting paragraphs 1–17](https://sndmp.com/library/quanshu/v2-01), [iztro §§1–3, 8–13](https://docs.iztro.com/zh_TW/learn/setup), and [NCC arithmetic examples](https://ncc.com.tw/fate/paleo/gv/gv_15.htm) support the Life/Body and bureau formulas, principal-star placement, and four natal auxiliaries targeted by transformations (Chang/Qu by hour, Zuo Fu/You Bi by month).

The new scalar engine takes an explicit valid year stem/branch, signed lunar month, day, hour branch and leap policy. Life/Body and all twelve palace branches derive together; the palace stem derives from the year stem using Five Tigers; bureau derives from the Na Yin grouping. Principal-star arithmetic is the earlier AstroHD implementation recast for scalar use. The bureau shortcut is checked against all 60 Na Yin pairs. Same/next/split15 leap policies match the prior frozen vectorized comparator. The Vol II text specifically supports next-month handling; the other two are retained convention sensitivities (split15 keeps days 1–15 in the current month, and days 16 onward in the next). Month 12 wraps to 1 as in the old implementation, without incrementing the supplied year or changing the actual lunar day. These are arithmetic conventions on supplied calendar facts, not independent confirmation that all synthetic signed months occur in real years.

The bounded natal core has 18 transformation-target positions, not a complete chart of all auxiliary stars and brightness. The snapshot rejects a natal/year-coordinate mismatch and derives the bureau, Life branch permutation and decade stem together. It still requires actual lunar date/hour facts from an upstream calendar converter. Previous frozen AstroHD model code and tests are untouched.

## Finer timing geometry

Iztro placement manual §§45–47 identifies the annual Dou Jun as first lunar month's Life branch: count backward from annual branch to natal effective month, then forward by natal hour. Subsequent months advance by one; days advance from the month's palace from day one; hours advance from day palace from Zi hour. This covers placement geometry even for month/day wraps, but does not yet assert actual civil boundaries. Two monthly transformation-stem readings are explicit: Five Tigers from annual stem and lunar month ordinal (also NCC's example), or the natal palace stem at the monthly Life branch (a bounded reading of iztro's more general palace-stem wording). Do not substitute one for the other or infer the day/hour Gan-Zhi from the moving palace. No outcome rules or scoring yet.

## Reproducible verification

Code: [natal core](../../tools/timing_tests/ziwei_natal_core.py), [transit overlays](../../tools/timing_tests/ziwei_transit_stars.py), [focused regressions](../../tests/test_ziwei_transit_stars.py), [generic parity and variant sweep](../../tools/timing_tests/ziwei_transit_smoke.py). Run `python tools/timing_tests/ziwei_transit_smoke.py` with the same public AstroHD dependencies used for the retained vectorized comparator.

- Twelve new tests pass, including full 40 table rows, all 60 Na Yin pairs, the 150 bureau/day principal-star positions, leap-month boundary checks, all 60 stem/branch cycles and 240 mobile-overlay configurations, all 6,912 monthly/day/hour geometry tuples, partial-map behavior, and a coherent synthetic calendar-to-transit snapshot. Existing 32 Zi Wei tests remain unchanged.
- 207,360 generic combinations (60 year labels, 24 signed month values, four day coordinates, 12 hours, three leap policies) yielded 414,720 matching Life and Life+Body principal-star bitmask assertions against the old vectorized method. This tests computational parity, not correctness of every historical or astronomical choice, nor all individual star coordinates beyond the two masks.
- 192 artificial natal geometries (12 valid year pairs × four months × four hours, day 17) × 60 annual stem/branch pairs × four transformation tables = 46,080 overlays. Use one complete source table as the comparison reference, not a winner.

| Comparator against Vol II | Compared | Different target-star tuples | Different natal-palace tuples |
|---|---:|---:|---:|
| iztro Southern | 11,520 | 1,152 (10%) | 1,152 (10%) |
| NCC | 11,520 | 2,304 (20%) | 2,232 (19.375%) |
| Nanyang provisional | 11,520 | 1,152 (10%) | 1,152 (10%) |

The monthly-stem sensitivity differed in 41,472 of 46,080 paired configurations (90%). These proportions are deterministic properties of this designed grid, not population estimates or predictive performance. Co-located target stars can change a transformation identity without changing its natal palace (72 NCC configurations). An annual-only signal also cannot distinguish dates within a fixed calendar year; future endpoint comparisons must respect the relevant temporal resolution, rather than crediting individual day matches.

Full core repository suite: 574 tests passed under Python 3.12 with pinned calendar libraries and the public analysis dependencies. Canonical repository preflight passed. Repository audit: 0 errors and 4 existing warnings (hosted branch rules, push protection, secret scanning, missing declared license). Publication payload reviewed for only generic source methods and invented grids; no private records or scores.

## Next

[Dual-witness civil birth conversion and exact period intervals](ziwei-civil-calendar-intervals-20261210.md) now includes the independent clock/calendar-meridian axes and the period-state/interval adapter. The three issued solar-term date corrections were audited against the full ChineseZodiac v1.0.0 third witness: all are Zhongqi, all stay in the same lunar month across computed/issued dates, and none changes Zi Wei's lunar-month/LNY/Li Chun boundaries. The full third-witness audit matches sxtwl across 73,049 dates; lunar-python's only differences are the single 2057 new-moon month. Next: recover historical regional birthplace time standards, then continue source-defined event-domain outcomes. Preserve unresolved source rows and monthly-stem alternatives. Previous private-operation blockers unchanged; no personal score or private publication.

## Source attribution correction — daily/hourly palace progression

The modern iztro v2.6.5 manual §§45–47 is the source for the monthly/day/hour palace progression geometry described here. The earlier registry attribution of flow-day/flow-hour palace placement to Quanshu Vol. II lines 270–278 was incorrect: those Vol. II lines cover Dou Jun and annual star placements, not a flow-day/flow-hour palace algorithm. The candidate is now explicitly a modern implementation witness, not a classical rule. See [the 12 December source registry](ziwei-classical-outcome-rules-20261212.md).

### 2026-12-18 — attributed modern Zhongzhou provenance and contact sensitivity

[Wang Tingzhi, *Elementary Lectures*, §42 electronic transcription](https://www.64gua.com/index.php?c=son&id=14002&s=book), lines 445–461, explicitly attributes moving Qu to Zhongzhou transmission rather than common printed books, and gives stem-based Chang/Qu mnemonics for moving annual/month/day/hour scopes. Its [linked chart](https://www.64gua.com/uploadfile/202504/4f45e33cd0442.png) and another [attributed transcription](https://www.bilibili.com/opus/1015667810277261321) are source leads, not independently verified ancient print witnesses. The already registered Ziweicn complete table is unchanged. Edited Jielan attests current-year Chang, not a complete Qu table. Classical Quanshu attestations of the annual pair do not demonstrate its historical placement formula; the birth-hour verse describes natal stars.

On the modern table the two moving stars never coincide or oppose. They are trine-separated in stems Jia, Ding, Ji, Geng, Gui; separated by two branches in Yi, Bing, Wu, Xin, Ren. `annual_chang_qu_contact_geometry` tests either versus both at an explicit anchor and both within the anchor's trine/opposition group. A literal both-stars-at-one-palace prediction would be unreachable on this modern table. Do not silently translate the historical encounter expression into one of these geometric hypotheses or imply it is a classical placement table. Third [Nanyang electronic witness](https://www.chenshupaipan.com/books/1/5955.html) agrees with the negative qualification in Shidian rather than W; peculiar shared readings suggest dependent digital lineage, not independent recensions.
