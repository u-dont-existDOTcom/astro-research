# Quanshu palace verse: element, trigram and the twelve Chang Sheng stages

## Three digital witnesses, not three verified independent editions

The passage following the birth-year taboo verses and before the Tai Sui/minor-limit tables is present in different amounts:

| Witness | Locator | Extent |
|---|---|---|
| [Wikisource, Vol III](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷三) | 論立命行限宮歌, lines 311–316 | five explicit element/trigram clauses, then generic warning |
| [Shidian, Vol V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm) | lines 104–108 | only the final generic warning displayed |
| [Nanyang Hall-labelled digital edition, section 52](https://www.chenshupaipan.com/books/1/3287.html) | 卷之五・論（五）, end of line 6 before next section | only the final generic warning displayed |

The Nanyang page is located by following the previous-section link from its annual outcome table (section 53). Its taboo prose aligns closely with Shidian including 未 酉亥 and the dog/pig verse 陀. This additional transcription supports those readings but does **not** establish a separately collated printed edition, independence, or the correct emendation to Wikisource. The omission of the elemental clauses is likewise a displayed-text difference, not proof of their absence from an original print.

The Wikisource verse names these element and trigram pairs:

| Supplied element token | Literal trigram target(s) | Modern explicit branch comparator |
|---|---|---|
| Metal 金 | 坎 | 子 |
| Wood 木 | 離 | 午 |
| Water 水 | 艮 | 丑、寅 |
| Fire 火 | 兌 | 酉 |
| Earth 土 | 震、巽 | 卯、辰、巳 |

The final Earth line also refers to the east/southeast wording; the relation between the two trigram names is not turned into an OR, AND or compound trigger. The later shared generic warning has no recoverable element-specific condition by itself. The [modern commentary](https://ziwei.ist/ja/learn/classics/lun-liming-xingxian-ge), line 15, explicitly proposes a bureau-element interpretation and the six trigram/branch correspondences above. That commentary is an external interpretation, not historical authority. Four other branch indices are not given a trigram by this limited bridge; unknown is not a negative result.

## Element source and period role remain open

The [Wikisource Vol II construction text](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二), lines 137–155, describes deriving the bureau from the Life-palace stem/branch and supplies the sixty-pair Na Yin mnemonic. These are separate from the palace verse. Two potential element interpretations, birth-year Na Yin and Life-palace bureau, can be calculated with the existing project arithmetic, but the verse does not unambiguously identify which element origin applies.

Across all **720 synthetic combinations** (60 valid sexagenary birth-year pairs × 12 supplied Life branches), the two element origins agree in only **144** and differ in **576**. This enumerates arithmetic possibilities, not a sampled population or empirical result. We therefore do not silently replace one basis with the other. The moving palace's period layer is likewise unresolved: the heading refers to Life and moving limits, but does not admit an exact major/minor/Tai Sui role.

## Independent check of the modern life-stage explanation

The same Vol II witness gives the ordered twelve Chang Sheng stages and element-specific Long Life anchors (lines 252–254). Its stated direction is male forward/female reverse; other modern implementations use year-stem gender/polarity. The helper takes an **explicit** direction and does not decide either policy, and never converts stage labels to elapsed years.

| Element | Starting branch |
|---|---|
| Fire 火 | 寅 |
| Wood 木 | 亥 |
| Water 水 | 申 |
| Metal 金 | 巳 |
| Earth 土 | 申 |

The modern commentary suggests that the verse's mapped obstacle branches correspond to the stages death, decline and illness. Test exactly the eight mapped element/branch atoms under both source sequence directions (16 combinations). Twelve fit that three-stage set. Four do not:

| Element, branch | Forward stage | Reverse stage |
|---|---|---|
| 土 辰 | 墓 (tomb) | 帝旺 (peak) |
| 土 巳 | 絕 (termination) | 臨官 (office) |

The source's affirmative language about its own rules does not prove prediction. This counterexample establishes only that the modern three-stage explanation is not an exact reconstruction using the explicitly attested Vol II anchors/order and its two directions. No broadened stage set, direction or element origin was selected post hoc to eliminate a discrepancy.

## Executable evidence boundary

[ziwei_quanshu_element_trigram.py](../../tools/timing_tests/ziwei_quanshu_element_trigram.py) exposes:

- a literal supplied-element/trigram comparison per explicit textual witness; absent element clauses provide no comparison, not a negative match;
- an opt-in, explicitly partial modern branch mapping;
- two alternative element origin calculations (no selected verse referent);
- all five element-stage sequences with explicit direction, and the bounded stage-explanation diagnostic.

The outputs do not assert a star layer, period role, birth-clock convention, event, severity, or numeric score. Tests cover all eight trigrams across five elements and three witnesses, all twelve branch indices, both directions of each stage sequence, all 720 abstract element-origin combinations, and the four counterexamples. The rule remains unfrozen and unvalidated.

### Additional Nanyang timing passages

- [Section 49, 論（三）](https://www.chenshupaipan.com/books/1/3276.html), original line 9: explicit upper/lower five-ke split, corresponding to Shidian, without actual minute or civil-day mapping.
- [Section 50, 論大限十年禍福何如](https://www.chenshupaipan.com/books/1/3281.html), original line 6: same named Tian Shang 子 / Tian Shi 寅 / 歲限 丑 clamp fixture. This does not establish generalized adjacency or star layer.
- [Section 51, 論（四）](https://www.chenshupaipan.com/books/1/3282.html), original line 7: separate major/minor/Tai Sui assessment, explicit upper/lower Dipper periods, and natal/flow Yang-Tuo example, with order and timing concepts preserved.

The [birth-branch](../../tools/timing_tests/ziwei_quanshu_birth_branch_taboos.py) and [source-diagnostic](../../tools/timing_tests/ziwei_quanshu_source_diagnostics.py) helpers now admit the explicitly selected Nanyang witness with distinct section URLs, not improved historical certainty. All three digital texts' primary-image edition origins remain unverified.
