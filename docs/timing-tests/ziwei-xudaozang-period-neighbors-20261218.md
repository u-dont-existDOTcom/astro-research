# 1607 Xudaozang: additional adjacent-palace phrases and birth polarity

## Primary witness and scope

Directly re-opened the Ming Wanli 35 [NLC shelf volume 167](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139580_續道藏_第167冊.pdf), PDF pp110–111, under 運限定論, and [volume 168](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139581_續道藏_第168冊.pdf), p5. SHA-256 respectively `ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760` and `620b91ec07d670a4eec28e7848a2f58a4d921f08dc192060cfb01e0a9a5986c4`. Compared with the 3,111-line raw [Wikisource textual witness](https://zh.wikisource.org/zh-hans/紫微斗数), SHA-256 `223de663bfa45e5421a07f5af8b718d1c725e9ceda1f84e3480e100104e9cf78`. Page numbers refer to one-based PDF scan positions. Only short anchors and selected month glyphs have been collated here, not the entire dense placement passage. These are historical source diagnostics, not empirically validated astrology.

## Neighbor coordinates, not a complete annual or monthly layout

The preceding p110 小限 opposite-start and one-star-per-palace passage is already represented in the [timing geometry](ziwei-xudaozang-timing-geometry-20261215.md). Raw line 1475 continues with a distinct, dense placement passage in which the following short anchors are visible:

| PDF page | Printed anchor | Directly supported relation | Still unresolved |
|---:|---|---|---|
| 110 | 流年太歲前一宮 | one palace in front of annual Tai Sui | Which subsequent/preceding named actor attaches to this clause; meaning/direction of 前; syntax around 逆 |
| 111 | 申前一宮為輔甫 | one palace in front of the printed 申 glyph if taken literally as the branch | How to parse preceding 小哭位 and bind 輔甫; whether 申 functions as a literal branch reference; meaning/direction of 前 |
| 111 | 身後一宮三日住 | one palace behind Body | What 三日 denotes; whether it is a temporal index or separately named placement; meaning/direction of 後 |

The source lacks modern punctuation at these column breaks. No named star assignment is inferred from a coordinate phrase. The character order on p110 also places 逆 after 一宮; that alone does not establish the coordinate sense of 前. The p111 continuation again mentions 三日 in conjunction with auspicious stars and 遷移, but does not provide a calendar conversion for the term.

For the increasing branch order 子、丑、寅、卯、辰、巳、午、未、申、酉、戌、亥, let supplied annual Tai Sui be `t` and Body `b`. The two explicit readings are:

| Relative phrase | If 前 means increasing branch order | If 前 means decreasing branch order |
|---|---:|---:|
| Tai Sui 前一宮 | `(t + 1) % 12` | `(t - 1) % 12` |
| Literal 申 前一宮, conditional branch reading | 酉 | 未 |
| Body 後一宮 | `(b - 1) % 12` | `(b + 1) % 12` |

The columns are mathematical alternatives, not evidence of a shared orientation across all three phrases. No choice is made from gender, star placement direction, chart visual clockwise movement, or other conventions. With synthetic Tai Sui 子 and Body 卯, the coordinates are 丑/亥, 酉/未, and 寅/辰 respectively. Unknown annual or Body anchors remain unknown independently. No claim is made that this synthetic example is a historical worked chart.

## Month label sequence as a negative structural test

P111 visibly prints the distinct month ordinals and labels `正雞 二蛇 三馬 四羊 五虎 六兔 七龍 八豬 九犬 十羊 十一猴 十二鼠`. The scan has 八豬 where raw line 1475 reads 八堵. Fourth and tenth both read 羊. This gives eleven distinct animal labels, not a permutation of the conventional twelve animals; 牛 is absent. Under an *explicitly separate conventional animal-to-branch comparator*, both ordinals 4 and 10 map to 未, and no ordinal maps to 丑. Thus a unique one-month-per-branch assignment cannot be inferred from this printed list. No correction to the tenth label, intercalary-month handling, date conversion, actor-layer binding, or month period is selected.

## Two different polarity relationships, not one dignity table

Volume 168 p5 visually confirms two consecutive statements:

- Raw 1493: stars residing in same-polarity locations are described as 得地 (and opposite polarity as 不得地, with 陰陽錯雜). This is a source-local match, not a definition of every dignity.
- Raw 1495: `人生寓陰宮可忌晝生` and `生寓陽宮可忌夜生`. This compares a person's birth day/night group with a palace polarity, not the star's polarity. The preceding prose explicitly labels 卯 through 申 as yang/day and 酉 through 寅 yin/night.

The text does not give the palace index or its polarity-assignment algorithm in this passage. The source-local birth-palace avoidance clause is therefore evaluated only against a caller-supplied palace and its polarity, using the p5 prose hour witness. A synthetic yin palace, yin star, and 卯 birth activates both the star-palace agreement and the separate day/night mismatch; neither overrides the other. The separately observed p16 巳 diagram conflict is preserved in the returned hour witness, not silently used as a new day/night rule. Nor are 得地, 廟旺, 刻數, or a modern clock/sunrise calculation treated as interchangeable.

The following p5 prose (上下不同, 刻數不均, 對合, 非廟旺) includes additional conditions and then calls for consideration of the stars encountered at a limit. Their joint logic, targets and quantitative balance are not fixed here. No general natal outcome, period outcome or astrological score follows.

## Executable diagnostic and test boundary

`tools/timing_tests/ziwei_xudaozang_period_neighbors.py` isolates the source phrase candidates, month-label comparator and p5 polarity relationship. `tests/test_ziwei_xudaozang_period_neighbors.py` checks all 144 combinations of annual/Body branch anchors, unknown anchors, all twelve printed month labels and repeated/missing labels, the full birth hour × palace polarity × star polarity truth table (including unknown and the separate 巳 witness), and invalid-input rejection. No existing timing engine, personal birth record, result score, shared source index or frozen predictive rule is altered.
