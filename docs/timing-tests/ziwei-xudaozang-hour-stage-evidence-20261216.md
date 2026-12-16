# Xudaozang hour landmarks, ke witnesses and limit-stage evidence

This continuation of the [source-specific timing geometry](ziwei-xudaozang-timing-geometry-20261215.md) uses direct visual checks of the 1607 text in [NLC shelf volume 167](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139580_續道藏_第167冊.pdf), [168](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139581_續道藏_第168冊.pdf) and [169](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139582_續道藏_第169冊.pdf). Page numbers are one-based PDF pages; raw logical-line numbers refer to the pinned transcription in the previous source map. The evidence is historical text, not validated forecasts.

## Hour landmark and polarity witnesses

Vol I p11, raw 81/83/85/87, 定時刻例, identifies twelve traditional landmarks rather than minute boundaries. The callable returns these supplied-branch labels:

| Candidate branch | Short landmark |
|---|---|
| 子 | 半夜 |
| 丑 | 雞鳴 |
| 寅 | 平旦 |
| 卯 | 日出 |
| 辰 | 食時 |
| 巳 | 屬中 (print 己, not secure 巳) |
| 午 | 日中 |
| 未 | 日側 |
| 申 | 晡時 |
| 酉 | 日入 |
| 戌 | 黃昏 |
| 亥 | 睡 |

The p11 glyph in 屬中己 is retained separately from the contextual branch candidate 巳; the uncertain row is not claimed as a normalized reading. These names are not a civil-to-solar-clock algorithm.

Vol II p5/raw 1493/1495 explicitly classifies 卯 through 申 as six yang/day hours and 酉 through 寅 as six yin/night hours. This prose witness is separately callable for all twelve supplied hour branches, not applied to palace or stem polarity and not a physical sunrise/sunset calculation. The p16 diagram visibly prints 巳陰, contrary to the prose and raw line 1707 (巳陽). The callable exposes that checked diagram conflict without choosing a replacement; other diagram rows remain uncollated here.

## Ordinal ke witnesses

Vol II pp3–4/raw 1491 names the first through fourth ke and another group through the eighth. The ordinal helper supports only 1–8, separating 1–4 and 5–8 for that witness. It does not substitute for the separately named Vol I birth-hour upper/middle/lower segmentation, nor assume equal durations.

Vol II p12/raw 1621 also explicitly prints 十二時中分為百刻 (the first 十 is at the end of the preceding column). The eight-position passage and hundred-ke day statement have different scopes; twelve times eight is 96, not 100. The text as checked does not give a unique modern-minute conversion or reconciliation. We preserve both count witnesses rather than selecting a clock convention.

## Named limit-stage qualifiers

| Stage wording | Shelf / PDF page | Raw line(s) | Scope |
|---|---|---|---|
| 初限 | 168/23 | 1767 | At-birth 紫紅貴 in Body/Life, followed by first-limit condition. |
| 初限 / 晚年 | 168/42 | 2017–2019 | 天貴 卯 branch verse distinguishes first limit from later life. |
| 中限 | 169/41 | 2815–2817 | 天刃 辰 branch verse names middle limit. |
| 限初交 / 臨限 | 168/24–25 | 1771 | Distinct textual stage terms, not date-window thresholds. |
| 大限將欲盡 | 167/45 | 361–363 | Imminent major-limit end, with additional star-contact and annual qualifiers. |
| 限若通 | 167/44 | 351–355 | Limit condition qualifies an annual adverse encounter separately. |

None of the initial/middle/late-life/entry/imminent-end expressions specifies a civil age or fixed year index. The module returns source metadata only; no mapping to a tenth-year, decade number, month or hour is inferred. It does not evaluate the text's life-outcome wording.

The dense limit-layout passage Vol I pp110–111/raw 1473–1475 additionally names month, annual Tai Sui, adjacent-palace and smaller crying-star terms, but no unique monthly formula. The printed month list repeats 羊 in positions 4 and 10 and reads 豬 at position 8 (raw 堵). Neither the anomalous list nor a modern monthly sequence is made a default.

Independent synthetic tests in `tests/test_ziwei_xudaozang_hour_evidence.py` cover every landmark and prose day/night branch, the selected diagram variant, ordinal groups, unknown-input rejection and stage distinction. The separate module `tools/timing_tests/ziwei_xudaozang_hour_evidence.py` does not alter the coordinate engine or event rules.
