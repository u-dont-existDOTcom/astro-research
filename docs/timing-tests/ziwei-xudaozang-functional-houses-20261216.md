# 1607 Xudaozang: complete functional-house headings and limit geometry

## Source and scope

Directly collated the twelve numbered section headings in Ming Wanli 35 (1607), [NLC shelf vol. 167, printed juan I](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139580_續道藏_第167冊.pdf), against the project's pinned [Wikisource transcription](https://zh.wikisource.org/zh-hans/紫微斗数). PDF pages and logical raw lines below are 1-based. These are the historical 18-Flying-Stars system's house names, not the modern 14-major-star Zi Wei house layout.

| Number | Printed heading | English gloss | PDF page | Raw line |
|---:|---|---|---:|---:|
| 1 | 一命宮 | Life | 45 | 367 |
| 2 | 二財帛宮 | Wealth | 49 | 423 |
| 3 | 三兄弟宮 | Siblings | 53 | 495 |
| 4 | 四田宅宮 | Property | 56 | 557 |
| 5 | 五男女宮 | Children | 57 | 573 |
| 6 | 六奴僕宮 | Servants | 59 | 607 |
| 7 | 七妻妾宮 | Spouse/partners | 60 | 623 |
| 8 | 八疾厄宮 | Disease/affliction | 62 | 647 |
| 9 | 九遷移宮 | Movement | 64 | 683 |
| 10 | 十官祿宮 | Office/emolument | 66 | 701 |
| 11 | 十一福德宮 | Blessings/virtue | 67 | 725 |
| 12 | 十二相貌宮 | Appearance | 68 | 745 |

The raw transcription replaces the first numeral with a fullwidth dash (－命宮) and uses 仆 for 僕 in the sixth heading. Those differences are recorded. The English glosses and simplified lookup keys are editorial aids. 父母 occurs elsewhere (including p44 raw 343) but does not have a numbered heading in this series; do not substitute it for 相貌.

The Vol I diagrams p25 and pp26–27 establish the clockwise increasing **branch** progression but do not label these functional houses. The separate Vol II ([NLC shelf vol. 168](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139581_續道藏_第168冊.pdf)) diagrams directly checked on pp7–11 and 13–17 are hour-labeled star/element lists rather than numbered-house layouts; they do not resolve functional-house allocation direction. The numbered headings are directly attested; consecutiveness and either direction of spatial assignment remain hypotheses.

## Branch geometry under explicit assumptions

If numbered houses are assumed to occupy consecutive branches from an independently supplied Life branch L, the two alternative assignments are `(L + (n-1)) mod 12` and `(L - (n-1)) mod 12`. Neither is the default. In order of the headings above, a synthetic Life branch 子 (index zero) would produce:

- forward consecutive: 子丑寅卯辰巳午未申酉戌亥
- reverse consecutive: 子亥戌酉申未午巳辰卯寅丑

The previously checked Vol II p27/raw 1805–1811 四正 verse names 田宅, 妻妾, 官祿, 命宮. Under either consecutive hypothesis those four form the same group {L, L+3, L+6, L+9} modulo twelve; their named labels can differ. Vol I p44/raw 341, 精粹限歌斷, reads 男女遷合三合方. This names the fifth and ninth houses with 三合 wording, whose candidate branch positions are L+4 and L+8 under either direction as an unordered pair. Life geometrically completes the 0/4/8 set, but the verse does not unambiguously state that it is the third textual term. The executable contract accordingly distinguishes the directly named pair from the hypothesized completed triad. It does not equate 四正 with modern opposition-plus-trines.

## Direct qualitative classifications (not weights)

Vol I p41/raw 317–319 prints 七強宮 and describes these groups; pp41–42/raw 321–323 prints 五強宮 yet its following prose describes weak or adverse positions. Retain that inconsistent heading without silently emending it to 五弱宮. The wealth name here is written 才帛, unlike the 財帛 numbered heading.

| Printed heading | Printed qualifier | House numbers |
|---|---|---|
| 七強宮 | 高強 | 1, 4, 7, 10 |
| 七強宮 | 次強 | 5, 11 |
| 七強宮 | 近強 | 2 |
| 五強宮 | 惡弱又陷之地 | 12, 6 |
| 五強宮 | 半陷宮又為閑極宮 | 3 |
| 五強宮 | 次惡 | 8, 9 |

The line break across pp41–42 separates 半 from 陷宮, the raw reads 閑極官 rather than the scan's 閑極宮, and the prose permits adverse stars at temple placement to be exceptional. The p44 limit verse separately calls Life and Office strongest, names the Children/Movement trine wording, and gives other qualifiers; it is not collapsed into a single numerical house strength scale. In particular, do not turn these source descriptions into personal findings, numeric weights, outcomes or timing scores.

## Executable contract and verification

`tools/timing_tests/ziwei_xudaozang_functional_houses.py` exposes immutable numbered-heading records, qualitative group records and named relation witnesses. `functional_house_candidate` requires an explicit forward/reverse consecutive choice; `functional_house_geometry_candidates` exposes both alternatives, directly named angular and trine-pair groups, explicitly hypothetical completed trine groups, and qualitative label groups. It leaves direction, textual third-trine member, numeric weights and prediction default unselected.

Focused tests in `tests/test_ziwei_xudaozang_functional_houses.py` checked every heading's page and raw anchor, all twelve group members, all 24 Life/direction maps, branch bijection, compatibility with the existing angular candidate, trine geometry and strict input rejection (5 tests passed). These are synthetic source-coordinate and evidence tests, not prediction validation. No modern house order, private birth information or personal event data is used.
