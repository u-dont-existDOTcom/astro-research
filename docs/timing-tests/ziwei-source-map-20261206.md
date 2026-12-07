# Zi Wei Dou Shu source map — classical limits and annual timing

**Task:** astro-research-timing-method-coverage-20261206
**Status:** a classical source-defined timing family is identified; the software convention conflict must be preserved as a separate variant. No personal chart or event has been scored.

## Source and edition

The primary text witness is the three-volume Qing-dynasty compilation 紫微斗數全書 (Complete Book of Zi Wei Dou Shu) transcribed on Wikisource. The work page identifies the compilation as Qing-era. Volume 2 contains chart-placement and limit-start rules; volume 3 contains the ten-year, minor-limit, annual Tai Sui and North/South Dipper timing chapters.

This is a source text, not a modern critical edition. Do not attribute every passage to one historical author or treat one modern software implementation as the definitive rule.

## 1. Decade limit (大限)

Volume 2, “安大限訣”, gives the starting palace and direction:
- Yang-year male and Yin-year female: begin one palace before the natal Life palace and move forward; the first palace is the Parents palace.
- Yin-year male and Yang-year female: begin one palace after the natal Life palace and move backward; the first palace is the Siblings palace.

The starting age is determined by the Five Elements Bureau. The Volume 2 bureau tables give the first limit age according to the bureau (Water 2, Wood 3, Metal 4, Earth 5, Fire 6), then the decade limits proceed in ten-year blocks.

The source's adjacent-palace starting rule must be treated as the classical arm. A software implementation that starts the first decade in the natal Life palace is a separate convention, not a silent replacement.

## 2. Minor limit (小限)

Volume 2, “安小限訣”, says all men count forward regardless of Yin/Yang, and all women count backward regardless of Yin/Yang. The starting palace depends on the birth-year branch group:
- Yin/Wu/Xu: start at Chen.
- Shen/Zi/Chen: start at Xu.
- Si/You/Chou: start at Wei.
- Hai/Mao/Wei: start at Chou.

The primary passage gives the starting palace and direction. A separate transcription/commentary of the same Complete Book explicitly identifies that palace as age one; independent modern Chinese explanations also use virtual age (birth year counts as one, then the age increments at the relevant lunar-year boundary). Therefore age_one_at_start with a virtual-age input is the source-supported arm. The age_zero_diagnostic in code is only an off-by-one test, not a candidate method. The exact year-boundary convention for converting dates to virtual age (Chinese New Year versus Li Chun) remains a separate unresolved input.

## 3. Annual Tai Sui and annual stars

Volume 3, “安丧门白虎吊客官府四飞星诀”, gives four annual flying stars: Sang Men is two branches ahead of Tai Sui (+2); Diao Ke is two behind (−2); Bai Hu opposes Sang Men (+8); and the source's 官府 opposes Diao Ke (+4). A separate transcription/commentary confirms these offsets. Preserve the source spelling 官府; do not silently merge it with 官符 in the separate twelve administrative stars.

The “流禄流羊流陀” rule uses the current year's stem, not the birth-year stem. The text's example is 己丑: annual Lu at Horse, annual Yang at Goat, annual Tuo at Snake. The synthetic module now implements the stem-to-Lu-Cun mapping and the adjacent Yang/Tuo positions.

The “飞天三杀” rule maps each annual year-branch triad to a destination triad, but the text does not say which of the three named stars occupies each individual branch. The module does not invent that assignment. The “天德/月德/解神” passage is retained literally as a separate source rule; the printed 月德 formula places it at the annual Tai Sui palace, which a second transcription confirms rather than correcting by assumption.

Do not conflate these annual placements with the separate natal Lu-Cun-anchored 博士十二神 cycle or the birth-year 太岁十二神 sequence found in other classical compilations.

Volume 3 says to judge the annual Tai Sui by the stars in its trine and opposition, and that Tai Sui passing through the natal Life palace makes the year's effects especially strong.

## 4. Decade, minor limit and Tai Sui interaction

Volume 3, “論大限十年禍福何如”, gives qualitative decade rules:
- A decade palace with auspicious stars in strong positions and without the six malefics indicates a relatively settled ten-year period.
- Mixed malefics indicate uneven success and setbacks.
- Fallen stars with malefics, annual malefics and minor-limit malefics indicate serious adversity.

Volume 3, “論二限太歲吉凶”, explicitly says to assess the decade limit, minor limit and Tai Sui separately, then assess their pairwise combinations and clashes. If the year and limits are jointly adverse, the result is adverse. This is a source-defined interaction structure; do not replace it with an invented weighted sum.

## 5. Timing within the decade and year

Volume 3, “論行限分南北斗”, assigns the Northern Dipper's effects to the first five years of a decade limit and the first half of a minor-limit year; the Southern Dipper's effects apply to the latter five years and latter half-year. The passage also distinguishes which Dipper is auspicious by the Yin/Yang and sex combination. Preserve that rule as a separate timing layer.

The source's printed/transcribed punctuation is imperfect in the “first five years” line, but the contrast between the upper five years and lower five years is clear in the parallel clauses. Check against a second transcription before treating exact anniversary boundaries as settled. A synthetic cycle-index module now exists in tools/timing_tests/ziwei_classical_cycles.py. It computes the classical adjacent-palace and modern Life-palace decade starts, bureau start age, decade index, first-five/last-five phase, the source-supported age-one minor-limit sequence (with a zero-index diagnostic only), Tai Sui, the four annual flying stars, and annual Lu/Yang/Tuo when the year stem is supplied. It does not calculate brightness, transformations, aspects or qualitative event strength.


### 2.1 Source collation update — 7 December 2026

The age-index ambiguity is narrowed: the Complete Book's start-palace verse is glossed by a separate transcription/commentary as “that box is age one,” and modern Chinese explanations consistently use 虚岁 (birth year = age one). The executable source arm is therefore age_one_at_start. The alternative zero-index mode is retained only as a regression diagnostic. The calendar boundary for converting a civil date to 虚岁 is still unresolved and must not be inferred from personal outcomes.

Annual placements now have a source-backed synthetic implementation for the four flying stars and current-year-stem Lu/Yang/Tuo. The remaining annual families are deliberately not guessed: the flying Three Sha passage gives only a three-branch destination group, not a star-to-branch assignment; the literal Tian De/Yue De wording is retained separately; and the natal Lu-Cun-anchored 博士十二神 and birth-year 太岁十二神 are not treated as the annual four-star group.

## 6. Candidate specification

A source-faithful candidate family can be decomposed into independent, inspectable components:
1. Classical decade-limit palace sequence and start age.
2. Minor-limit sequence and annual age index.
3. Annual Tai Sui palace, four annual flying stars, and annual Lu/Yang/Tuo placements.
4. Decade-palace auspicious/adverse testimony from star positions.
5. Minor-limit and Tai Sui testimony.
6. Pairwise interactions and Tai Sui clashes.
7. North/South Dipper first-half/second-half timing.

Keep these features separate. The text supplies qualitative categories and combinations, not a calibrated numerical score. If a later scoring layer is required, freeze its mapping from the source clauses before testing. Do not select a star weighting by looking at personal events.

## 7. Software implementation cross-check

The open-source Python project suanqiu-oss/ziwei-chart (Apache-2.0, version 0.1.0) provides a deterministic natal chart and decade/year/month views, with tests and rule data. Its decennial-cycle implementation begins the first decade in the natal Life palace using the Five Elements Bureau start age. That differs from the classical Volume 2 “安大限訣” adjacent-palace start described above. It also does not implement the full classical minor-limit sequence required by the three-layer method.

Use this package only as a chart-calculation cross-check or as a separately labelled modern-software variant. It is not authority for the classical source. Its golden tests are regression fixtures from the implementation lineage, not independent validation against a historical manuscript.

## Source links

- Wikisource, Complete Book of Zi Wei Dou Shu, Qing-era work page: https://zh.wikisource.org/wiki/紫微斗數全書
- Wikisource, Volume 2 chart and limit-start rules: https://zh.wikisource.org/wiki/紫微斗數全書/卷二
- Wikisource, Volume 3 decade, minor-limit, Tai Sui and Dipper rules: https://zh.wikisource.org/wiki/紫微斗數全書/卷三
- Software cross-check (Apache-2.0, version 0.1.0): https://github.com/suanqiu-oss/ziwei-chart
- Complete Book transcription/commentary with explicit age-one and annual-star offsets: https://ziwei.ist/en/learn/classics/anshen-ming-li
- Independent Chinese collation of the Complete Book's annual-star rules: https://lhttjdr.github.io/calendar/docs/folk/ziwei
- Classical source glossary for the four annual flying stars: https://www.chenshupaipan.com/terms/丧门.html

The synthetic cycle-index module in tools/timing_tests/ziwei_classical_cycles.py implements the classical adjacent-palace rule and the named suanqiu-oss/ziwei-chart 0.1.0 Life-palace variant separately. It also implements the bureau start age, decade index, first-five/last-five phase, the source-supported age-one minor-limit sequence (with a zero-index diagnostic only), Tai Sui, the four annual flying stars, and annual Lu/Yang/Tuo when the year stem is supplied. It does not calculate brightness, transformations, aspects or qualitative event strength. Synthetic tests are in tests/test_ziwei_classical_cycles.py. No event scoring has been run.
