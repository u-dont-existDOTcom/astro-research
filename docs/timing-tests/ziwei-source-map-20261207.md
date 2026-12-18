# Zi Wei Dou Shu — cycle, annual-star and childhood-limit source map

**Task:** astro-research-timing-method-coverage-20261206

**Status:** cycle/age-coordinate refactor and annual-star module implemented; childhood-limit rule identified but only partially specified; no personal chart calculation.

## Source witnesses

- Wikisource, *Zi Wei Dou Shu Quan Shu*, Volume II: major-limit and minor-limit rules.
- Wikisource, *Zi Wei Dou Shu Quan Shu*, Volume III: Tai Sui/Dou Jun context and annual palace effects.
- Libo parallel full-text transcription/translation: childhood-limit verse and annual auxiliary-star placements (Tian De, Yue De, Jie Shen, Sangmen, Diaoke, Baihu, Guanfu, Flying Three Killers, Dou Jun, and a stem-keyed Lu/Yang/Tuo example).

These are parallel text witnesses, not a critical edition. Where the Wikisource transcription omits a passage that appears in the Libo transcription, the latter is named separately rather than silently treated as identical.

## Coordinate model

The core engine now separates:
- **Earthly branch index** (0–11);
- **natal palace index** (Life palace = 0, then Siblings, Spouse, Children, Wealth, Health, Travel, Servants, Career, Property, Fortune, Parents);
- **natal palace-to-branch permutation** (the 12 branches in palace order).

This prevents a branch number from being mistaken for a palace index. Annual Tai Sui and other annual branches are mapped into natal palaces only through the supplied branch permutation.

## Major limits (大限)

- The first major decade starts at the **bureau number** age.
- Yang male and Yin female proceed forward from the Life palace, beginning in Parents.
- Yin male and Yang female proceed backward from the Life palace, beginning in Siblings.
- Each decade covers ten years.
- The five-year split is represented explicitly: years 1–5 and 6–10 within each decade are separate phases.
- A separate modern software comparator (Suanqiu Zi Wei Chart v0.1.0) is retained only as a comparator; it is not substituted for the classical adjacent-palace rule.

The engine takes the five-element bureau and current nominal age as explicit inputs. It does not infer the user's traditional age from a Gregorian date, because the year boundary convention (Lunar New Year vs Li Chun) is not fixed by these source passages.

## Minor limits (小限)

- The starting branch is selected from the birth-year branch group.
- The source rule moves forward for males and backward for females.
- Age one is treated as the first nominal year at the starting branch; subsequent ages move one branch at a time.
- The engine maps each branch to a natal palace through the supplied 12-branch permutation.
- It reports when the minor limit, major decade and annual Tai Sui occupy the same natal palace.

The nominal-age-one interpretation is the primary source-based convention. A completed-age/zero-index implementation is not used as the primary rule.

## Childhood limit (童限) — identified, not fully implemented

The Libo parallel transcription preserves a separate childhood-limit mnemonic:
- age 1: Life;
- age 2: Wealth;
- age 3: Health;
- age 4: Spouse;
- age 5: Fortune;
- age 6: Career;
- remaining years proceed in a continuous sequence;
- age 15 is checked against Life again.

This is a separate childhood rule, not the same as the regular Minor Limit. The source gives the first six assignments and the age-15 Life check, but the exact palace sequence for ages 7–14 needs further collation before a calculator is admitted. It is documented as a partial method only.

## Annual auxiliary stars

The annual-star module keeps branch positions separate from palace positions:

| Star/rule | Source rule represented | Implementation |
|---|---|---|
| Tai Sui | Current year's Earthly Branch | Direct current-year branch |
| Sangmen | Two branches forward from Tai Sui | `Tai Sui + 2` |
| Diaoke | Two branches behind Tai Sui | `Tai Sui - 2` |
| Baihu | Opposite Sangmen | `Sangmen + 6` |
| Guanfu | Opposite Diaoke | `Diaoke + 6` |
| Tian De | Rooster at Rat year, then forward with the year branch | `(9 + current_year_branch) mod 12` |
| Yue De | Rat at Rat year, then forward with the year branch | `current_year_branch` |
| Jie Shen | Dog at Rat year, then backward using the natal birth-year branch | `(10 - birth_year_branch) mod 12` |
| Flying Three Killers | Four three-branch groups selected by annual branch trine | Explicit four-group mapping |
| Dou Jun | Start at annual Tai Sui for lunar month 1; count backward to natal lunar month, then forward from Zi to birth hour branch | Explicit month/hour arithmetic |

The stem-keyed Liu Lu/Yang Ren/Tuo Luo mapping is also implemented, with Yang one branch after Lu Cun and Tuo one branch before. The Libo transcription supplies a Ji-Chou example (Lu at Horse, Yang at Goat, Tuo at Snake) and a parallel table. The generalized ten-stem lookup is retained as a **source-composed/provisional variant**: the cited example alone does not fully establish whether the stem input should always be the current year's stem or the natal year's stem. Keep the input explicitly named; do not hide the ambiguity.

Annual branch positions are converted to natal palace indexes only through the same branch-to-palace permutation used by the cycle engine.

## Implementation

- `tools/timing_tests/ziwei_classical_cycles.py`: branch/palace separation, major-decade direction/start, nominal age, minor-limit branch and palace, and Tai Sui palace mapping.
- `tests/test_ziwei_classical_cycles.py`: synthetic boundary tests for decade start, five-year split, nominal age one, birth-year branch groups, and branch-to-palace mapping.
- `tools/timing_tests/ziwei_annual_stars.py`: annual auxiliary-star branch positions and mapping to natal palaces.
- `tests/test_ziwei_annual_stars.py`: synthetic branch/stem examples and boundary checks.

No personal birth record, personal chart, private interview, or individual event is included.

## Remaining work

1. Acquire a stronger textual witness for the childhood-limit sequence at ages 7–14.
2. Confirm whether the stem-keyed Lu/Yang/Tuo table is applied to the current annual stem or natal-year stem in the relevant passage.
3. Compare the full annual-star placements across the Wikisource and Libo witnesses; keep translation/edition differences separate.
4. Establish the user's nominal-age boundary convention only when a chart is later supplied; do not infer it here.

## Sources

- Wikisource, *Zi Wei Dou Shu Quan Shu*, Volume II: https://zh.wikisource.org/wiki/紫微斗數全書/卷二
- Wikisource, *Zi Wei Dou Shu Quan Shu*, Volume III: https://zh.wikisource.org/wiki/紫微斗數全書/卷三
- Libo parallel full-text transcription/translation consulted for the childhood-limit and annual auxiliary-star passages; canonical URL not yet verified for archival citation.
- Suanqiu Zi Wei Chart v0.1.0 (software comparator only): https://github.com/suanqiu-oss/ziwei-chart


**10 December follow-up:** [Four Transformations and mobile-star source audit](ziwei-transformations-transits-20261210.md) resolves the explicit Ji-Chou current-year Lu/Yang/Tuo example, retains the earlier Jie Shen natal-coordinate reading alongside a modern annual-coordinate variant, and adds the separate calendar and transit bindings. Historical text uncertainties remain as stated there.


**12 December historical clock/calendar integration and third-witness audit:** [Dual-witness conversion and exact intervals](ziwei-civil-calendar-intervals-20261210.md) now keeps birthplace/hour-clock basis independent from the lunar-calendar date meridian. The issued-date rule is UTC+8 before 1914, Beijing LMT (UT1+7:45:40) in 1914–1928, UT1+8 in 1929–1971, and UTC+8 from 1972. The Qing 1742 apparent-solar calculation is a distinct historical algorithm; the modern apparent-solar arm is not claimed to reproduce it. The three issued solar-term date corrections are all Zhongqi, remain in the same lunar month and do not alter Zi Wei month/year boundaries. The full ChineseZodiac v1.0.0 third-witness audit covers 73,049 dates and 4,800 terms: it matches sxtwl on every compared field, while lunar-python's only differences are in the one 2057 new-moon month. HKO/ChineseZodiac give 2057-09-28 as lunar 9/1, matching sxtwl; lunar-python and modern ephemerides favour Sep29. The final 2057 almanac remains pending.

## 2026-12-12 outcome-rule expansion

The source-located outcome and timing registry is now in [ziwei-classical-outcome-rules-20261212.md](ziwei-classical-outcome-rules-20261212.md) and `tools/timing_tests/ziwei_classical_outcome_rules.json`.

Newly indexed Vol. III clauses include the decade-level major-limit rules, five-year subdivision, major/minor/Tai Sui interaction, annual Tai Sui triad/opposition, repeated Yang/Tuo and Qi Sha conditions, branch-conditioned taboos, and the twelve-branch annual outcome table. Vol. II coverage now explicitly includes Red Luan/Tian Xi age conditions, annual year-front stars, Dou Jun monthly placement, flow-day/hour positional rules, and annual Lu/Yang/Tuo placement.

The twelve-branch table has 36 source-located clause records with coordinate-binding contracts; its complete event conditions remain unresolved and it is not scored. Classical claims remain historical source claims, not empirical findings.

## 2026-12-12 clause-level annual table normalization

The Vol. III twelve-branch annual table now has 36 clause records with source line locators, authored paraphrases, structured star tokens and chart-variable binding contracts. All 36 were compared with the Nanyang Hall seven-volume witness and a third Shidian Guji digital transcription; the latter appears textually aligned with Nanyang, but edition independence is unknown. Eighteen material/moderate or low-confidence differences and six OCR/transcription anomalies are retained, including the 巳 破財/發財 polarity reversal. The binding adapter reports coordinate matches only; natal-versus-moving star layer, per-star Miao/Xian and star-group-specific birth-year filters remain unresolved. No clause is scored.

Source correction: the Vol. II cited passage does not establish a classical flow-day/flow-hour palace placement algorithm. The day/hour palace progression currently used in the project is explicitly classified as a modern iztro v2.6.5 implementation witness. The Quanshu Vol. III ten-ke Zi-hour statement is separately registered as a historical birth-hour boundary candidate and has not been converted to modern minutes.


## 2026-12-12 — 1607 Xudaozang 18-Flying-Stars candidate

Located all three National Library of China scans of the Ming Wanli 35 (1607) 《续道藏》 text 《紫微斗数》 (shelf volumes 167–169; covers verify 卷之一/之二/之三). This is a separate historical system from the modern 14-major-star engine: its twelve-name year-branch sequence, month-placed stars, Tian Zhang-based Body-palace timing, major limit, separate 小运 and annual-star list are registered in [the 1607 source map](ziwei-xudaozang-18-flying-stars-20261212.md). Its birth-hour section now has 36 distinct branch/position slots and 37 source occurrences because 亥时上四刻 appears twice under separate 天贯 headings; all are located on Volume I scan pages 11–24. Glyph-level collation remains incomplete, and no outcome is scored.

## 2026-12-12 — Jielan/Jingxiang Ji provenance correction

The annual branch table in the Shixingji edited text appears under Jielan Vol II subsection (五), but TianjiHQ labels the same passage 紫微斗数精详集卷之二. The relationship to the claimed 1581 facsimile is unresolved. The colophon also disputes the Chen Xiyi attribution and questions the 1550 Luo preface. The table remains a separate source-mapped candidate, not verified content of the 1581 base.
