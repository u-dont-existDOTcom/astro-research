# Quanshu geometry: paired clamping and childhood-limit endpoint

## Paired flanking

The same [Wikisource Vol III](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷三)
contains eight coordinate-explicit examples identified as clamp configurations.

| Source line | Target | Actor A branch | Actor B branch | Bilateral flank? |
|---:|---|---|---|---|
| 262 | sui/limit 丑 | Tian Shang 子 | Tian Shi 寅 | yes |
| 584 | Life 丑 | Wen Chang 寅 | Wen Qu 子 | yes |
| 701 | Life with Ji 申 | Qing Yang 酉 | Tuo Luo 未 | yes |
| 723 | Life 辰 | Tian Kui 卯 | Tian Yue 巳 | yes |
| 733 | Life 丑 | Zuo Fu 子 | You Bi 寅 | yes |
| 763 | Life 子 | Lu 亥 | Quan 丑 | yes |
| 804 | Wealth 未 | Sun 午 | Moon 申 | yes |
| 771 | Life 亥 | Jie 子 | Kong 亥 | **no** |

The final example explicitly places one actor on the target, conflicting with
a bilateral neighbor geometry. [CIALLO rendering of the Shidian-labelled text](https://cialloshushu.com/hant/library/SDZJ0170/6.html)
l754 also displays the anomaly. The Shidian page does not display the
full example; the CIALLO rendering is not a verified independent physical
edition. Do not emend 亥 to 戌 or silently exclude this counterexample. The
three previously compared period clamp examples (Vol III l262, Shidian Vol V
l54, Nanyang Vol V section 50) all support that one literal pattern.

The named examples support testing unordered circular offsets −1,+1, including
wraparound, but do not prove a universal rule for every named pair or identify
natal vs moving star layers. Other stated qualifiers (e.g., month conditions
in l733) are not part of this pure geometry comparison. The existing exact
named-clamp diagnostic remains distinct; the general candidate is not exact.

Vol III l149 explicitly ties the three-direction assessment to Movement,
Wealth and Career relative to Life; l655 supplies an example of Sun 午 and
Ju Men 戌 in the named arched-contact relation. Neither observation identifies
all uses of the terms across other contexts.

## Childhood-limit endpoint contradiction

[Wikisource Vol II](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二)
l304 and [CIALLO rendering](https://cialloshushu.com/hant/library/SDZJ0170/4.html)
l170 explicitly place ages 1–6 in Life, Wealth, Health, Spouse, Fortune, Career,
respectively, and age 15 back in Life. The intervening age slots are not named.
Vol II's own numbered house labels (ll58–69) place Career ninth (index 8) and
Life first (index 0). Even choosing either interpretation of forward/reverse
as uninterrupted adjacent movement, nine steps from index 8 arrive at 5 or 11,
not 0. Thus neither simple continuation meets the stated endpoint; no unique
ages 7–14 are recovered.

The parallel [Qizheng source](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/24)
lines 113–115 and a [1921 Japanese historical Qizheng witness](https://commons.wikimedia.org/w/index.php?page=72&title=File:NDL922480_天命理数造化之枢機_1巻_part1.pdf)
printed pp96–99/PDF pp71–72 attest related formulas, with the latter explicitly
describing a jump between ten and eleven in its own framework. These are
different traditions; the diagram/path is not fully recovered and cannot be
imported as the missing Zi Wei sequence.

[Executable diagnostic](../../tools/timing_tests/ziwei_quanshu_source_diagnostics.py)
returns the seven specified ordinal placements, unknown for 7–14, and the two
counterexamples. The bounded modern pre-major childhood routine remains
separate. No age boundary, chart placement for unlisted ages, event or score
is inferred.

### Further named-relation and natal placement cross-check

[Vol II](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二), ll143–145 names reverse natal house allocation. [Vol III](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷三), ll149–154 explicitly names Movement, Wealth and Career as the three-direction set relative to Life, Wealth and Career as the named arch pair, and Fortune opposite Wealth. Thus the relative branch offsets are respectively {6,8,4}, {8,4}, and six. These named sets do not authorize a generic contact definition. Vol II ll216–220 names Tian Shang/Servants and Tian Shi/Health, whose relative branch offsets are +5 and +7; Movement lies between them at +6. This recovers the prior named fixture Shang Rat/Shi Tiger/limit Ox if the natal layer and Life Goat are supplied; the actual Vol III fixture's layer is still unknown.

Vol II ll210–214 explicitly places Jie and Kong together in Pig at Rat hour then advances Jie and reverses Kong, giving Rat/Dog at Ox hour. Across the twelve birth-hour coordinates the literal Vol III l771 Rat/Pig pair is never attained by this same-layer formula. A [modern secondary quotation](https://iztro.com/en_US/learn/pattern) instead gives Rat/Dog, geometrically consistent at Ox hour. Do not emend the historical transcription. Exhaustive 144 target×hour comparison yields four bilateral clamp configurations under the natal formula (targets Pig/Snake; hours Ox/Pig and Snake/Goat respectively).

Vol III l687 explicitly qualifies a paired-star expression that might otherwise be read as same-palace; l810 says the named Wealth pattern may involve either Wu Qu or Tai Yin, not necessarily both in one limit. These narrow textual distinctions are not a universal disjunction rule. See the [new finite diagnostic](../../tools/timing_tests/ziwei_quanshu_source_diagnostics.py), and [parallel named relations](https://www.chenshupaipan.com/books/1/3269.html); parallel edition independence remains unestablished.
