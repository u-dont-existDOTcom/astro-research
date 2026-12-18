# Quanshu Vol. III: natal-star layer, birth-year groups and Miao-status comparison

**Status:** source-bound coordinate and filter structure; no outcomes scored.

**Registry:** `tools/timing_tests/ziwei_classical_outcome_rules.json`

**Adapter:** `tools/timing_tests/ziwei_annual_clause_bindings.py`

**Dignity helper:** `tools/timing_tests/ziwei_quanshu_miao_status.py`

## 1. The star layer is natal, not an annual moving-star overlay

The twelve-branch annual matrix in Quanshu Vol. III (lines 318–458) names annual Tai Sui and the minor limit as the moving time coordinates. The star groups are the stars occupying the named natal palace:

- 子's favorable prose explicitly says 七杀、破军 are in 子 and 守岁限.
- 子's adverse prose explicitly says 紫微 is in 子 and 守命及岁限.
- Other prose examples use 守命 or explicitly name the branch palace.
- The separate annual list is headed 太岁所值吉凶星.

The adapter therefore binds the listed stars to **natal star placements at the target natal palace**. It does not substitute the annual moving-star placements. The exact palace relation remains clause-specific:

| Source wording / context | Binding meaning |
|---|---|
| 守命 / 在命 | The target branch is the natal Life palace. |
| 守岁限 | The target branch is the natal palace occupied by the current minor limit; it need not be natal Life. |
| 守命及岁限 | Both natal Life and current minor limit are at the target branch. |
| Explicit “在 X 宫” | The natal palace at the named branch. |
| No separate location phrase | Target palace is inherited from the branch heading; do not invent a Life-palace condition. |
| 太岁所值吉凶星 | Natal star occupants at the annual Tai Sui branch. |

The chart adapter checks the natal Life branch only where the source says 守命. It keeps Tai Sui, minor limit and natal star occupancy as separate variables. Annual moving-star occupancy is returned only as a comparison, not as the source's star layer.

## 2. Birth-year filters are bound to individual star groups

All 24 favorable/adverse branch clauses now have structured groups. Each group records:

- raw star tokens;
- birth-year stems and their original subgrouping;
- any Ganzhi pair;
- the source line locator;
- outcome direction and an authored paraphrase;
- whether the star/filter association is explicit or an unresolved continuation.

The twelve annual Tai Sui star-list clauses have positive and adverse star sets but no birth-year stem filter; none is invented.

Important preserved edge cases:

- **申 favorable:** the primary text repeats 甲庚癸 for two different star groups. Both occurrences are retained. A final 庚生人 clause follows the 天机 group and is stored as a probable continuation, not silently merged.
- **卯 adverse:** 庚生人 follows the 太阴 group but does not repeat the star name. It remains an unassigned continuation candidate.
- **寅 adverse:** 甲子生人不喜寅申岁限 is a separate branch-level Ganzhi condition, not a filter attached to the 廉贞/贪狼/破军 group.
- **午 adverse:** Wikisource reads 贪狼在丙午壬癸生人; Nanyang reads 贪狼在午，丙壬癸生人. The primary 丙午 token and Nanyang's extra 丙 stem remain separate.
- **申 favorable:** Wikisource has 廉侦; Nanyang reads 廉贞. The raw token and candidate normalization are both retained.

No birth-year group is chosen by outcome fit. The Nanyang and Shidian Guji witness variants remain separate from the primary Wikisource group mapping.

## 3. Per-star dignity table recovered from the same volume

Quanshu Vol. III also contains “論諸星同垣各司所宜分别富贵贫贱夭寿” (lines 463–742), a per-star dignity table. The registry now records the literal categories 庙、旺、地、利、平、陷 for 21 stars. The following is the source's exact 庙 membership only; other categories are retained separately in the JSON.

| Star | Branches explicitly listed as 庙 |
|---|---|
| 紫微 | 丑、未、午 |
| 天府 | 子、丑、未、寅、辰、戌 |
| 天相 | 子、午、丑、寅、申 |
| 天梁 | 子、午、寅、卯、辰、戌 |
| 天同 | 巳、亥 |
| 天机 | 子、午 |
| 太阳 | 卯 |
| 太阴 | 亥、子、丑 |
| 文昌 | 巳、酉、丑 |
| 文曲 | 巳、酉、丑 |
| 武曲 | 辰、戌、丑、未 |
| 贪狼 | 辰、戌、丑、未 |
| 廉贞 | 寅、申 |
| 巨门 | 寅、申、卯、酉 |
| 七杀 | 辰、戌、丑、未、寅、申 |
| 破军 | 子、午 |
| 擎羊 | 辰、戌、丑、未 |
| 陀罗 | 辰、戌、丑、未 |
| 火星 | 寅、午、戌 |
| 铃星 | 寅、午、戌 |
| 禄存 | 十二宫皆入庙 |

This is a same-volume witness, not a proven automatic key for the annual table's binary headings.

## 4. Why the Miao table does not yet resolve 入庙 / 不入庙

The annual table uses the headings 入庙化吉 and 不入庙化凶. But direct examples in the same volume do not support a simple star-by-star binary join:

1. The favorable 子 group includes 天同 at 子; the dignity table lists 天同 at 子 as 旺, not 庙.
2. The adverse 丑 group includes 太阴 at 丑; the dignity table lists 太阴 at 丑 as 庙.
3. The adverse 寅 group includes 廉贞 at 寅; the dignity table lists 廉贞 at 寅 as 庙.
4. The favorable 巳 group includes 太阴 at 巳, where the dignity table lists 陷; the accompanying prose says 破财.

Possible explanations include broader 庙旺 wording, a group-level condition, a distinct source convention, or textual/edition differences. The source does not state an aggregation rule. The implementation therefore returns exact per-star categories and a diagnostic comparison only. It does not decide that all stars, any star, or a principal star controls the heading.

## 5. Implementation and tests

- `ziwei_quanshu_miao_status.py` returns the literal per-star category, or an explicit not-stated/unclassified result.
- `ziwei_annual_clause_bindings.py` exposes natal star occupants, source star groups, stem filters and per-star dignity diagnostics.
- No birth-year filter is evaluated as an event outcome; no Miao comparison is used to score a clause.
- The focused source/coordinate suite exercises all 36 clause records and the same-volume Miao counterexamples with synthetic inputs.

## Sources

- [Quanshu Vol. III, annual branch table](https://zh.wikisource.org/wiki/紫微斗數全書/卷三) — lines 318–458.
- [Quanshu Vol. III, per-star dignity table](https://zh.wikisource.org/wiki/紫微斗數全書/卷三) — lines 463–742.
- [Nanyang Hall seven-volume edition, Vol. V](https://www.chenshupaipan.com/books/1/3289.html) — parallel annual-table witness; edition independence remains unknown.
- [Shidian Guji, Vol. V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm) — third digital transcription; not counted as an independent historical recension.

**Privacy:** public-source research and generic calculation only. No personal birth records, private event histories or outcome scores are included.
