# The 1607 Xudaozang 18-Flying-Stars Zi Wei method

**Status:** primary-source scan located; source-mapped competing method; 36 birth-hour segment slots recorded (37 source occurrences); first selected-glyph collation completed; full clause-by-clause collation remains incomplete; not empirically tested or scored.

**Machine-readable registry:** `tools/timing_tests/ziwei_xudaozang_18_flying_stars.json`

**Coordinate-only helper:** `tools/timing_tests/ziwei_xudaozang_18.py`

## Primary source

The Ming continuation of the Daoist Canon, 《续道藏》, contains a three-volume text titled 《紫微斗数》. The National Library of China scan is available in three consecutive volumes:

- [Volume I, 续道藏 第167册, 卷之一](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139580_續道藏_第167冊.pdf) — 112 pages.
- [Volume II, 续道藏 第168册, 卷之二](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139581_續道藏_第168冊.pdf) — 67 pages.
- [Volume III, 续道藏 第169册, 卷之三](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139582_續道藏_第169冊.pdf) — 74 pages.

The catalogue metadata identifies the printing as Ming Wanli 35 (1607), compiled under Zhang Guoxiang and others. The three cover images were visually checked: shelf volumes 167, 168 and 169 are respectively labelled 卷之一, 卷之二 and 卷之三, so the shelf sequence agrees with the printed juan order. The full [Wikisource transcription](https://zh.wikisource.org/zh-hans/紫微斗数) is the working text witness. The birth-hour segment passage was visually located on Volume I, PDF pages 11–24; this confirms the clauses and their page ranges, but not every glyph has been collated character by character.

Authorship remains unresolved. Catalogue metadata attributes the text to Chen Tuan, while a 2021 secondary study describes the 1607 text as an eighteen-flying-star method of unknown authorship. Do not treat the Chen Tuan attribution as authenticated.

## This is a different Zi Wei method

The 1607 text shares the name 紫微斗数 with later systems, but its chart construction and timing rules are materially different from the modern 14-major-star method.

The modern engine in this repository places the fourteen principal stars using the Five-Element Bureau and lunar day. The 1607 text instead anchors a twelve-name star sequence to the natal birth-year branch, adds month-placed stars, and derives the Body palace from the 天杖 position and birth day.

These are separate candidates. Do not merge their star placements, palace calculations, period directions or outcomes.

## Star-placement construction

### Birth-year sequence

The verse gives:

紫微、虚、贵、印、寿、空、鸾、库、贯、文、福、禄.

The prose formula instead reads:

紫微、虚、实、印、寿、空、鸾、库、贯、文、福、禄.

The rule starts from 未 as the 子 position, counts forward to the natal birth-year branch, places 紫微 there, then places the remaining names in reverse branch order, one per palace.

The text's preceding 十二宫分 list prints 天寿恤天 without clear punctuation. These are preserved as source variants; 实 is not silently changed to 贵.

### Month-based stars

The text specifies four stars placed from the birth lunar month:

- 天杖 starts at 子 for month one and counts backward.
- 天异、毛头、天刃 occupy successive reverse branches from 天杖.

Two additional stars are month-placed in the forward direction:

- 天刑 starts at 酉 for month one.
- 天姚 starts at 丑 for month one.

天哭 is placed at the branch that combines with the natal birth-year branch; the source gives 子年生人 at 丑 as its example. The complete twelve-branch pairing is conventional supplementary data, not enumerated in that passage.

### The star taxonomy is internally inconsistent

The text's different star lists do not reconcile cleanly:

1. The twelve-name birth-year sequence plus four month stars and two further month stars gives eighteen placements; 天哭 is separately described through the birth-year combination.
2. The Nine Yang and Nine Yin lists contain eighteen names, but their membership does not match the placement lists: for example, 天哭 appears in Nine Yin while 天空 is absent.
3. The Nine Auspicious list names nine stars, while the section headed Nine Adverse stars enumerates only eight.
4. The source prints 绿 in the Nine Auspicious list; it may be 禄, but that is not silently emended.

All four lists remain separate in the registry.

## Life and Body palaces

The Life-palace formula is not yet executable. Its transcription includes 印时, which may be 寅时, and the example beginning 从子上起申 is not sufficiently clear to normalize.

The Body-palace rule is more explicit:

- Start from 天杖.
- Count backward one palace per 2.5 lunar days.
- Five days therefore cover two palaces.
- On lunar days 3, 8, 13, 18, 23 and 28, 午时 has not yet crossed to the next palace; 未时 has crossed.

A coordinate-only helper implements this half-day boundary. It does not convert the old ke/hour convention into modern clock minutes.

## Timing systems

### Major limit (大限)

The text gives ten years per palace:

- Yang male and Yin female: start from the natal Life palace and move forward.
- Yin male and Yang female: start from the fixed 申 branch and move backward.

The initial age boundary is not fully specified in this passage. The calculation helper therefore takes a zero-based decade index explicitly rather than inferring age from a Gregorian date.

### Small fortune (小运)

This is a separate cycle, not silently renamed modern 小限:

- Yang male and Yin female: start at 申, move backward, one palace per year.
- Yin male and Yang female: the text says 从命宫身，数，一年一宫. The anchor and direction are unclear; the helper returns unresolved Life/Body candidates rather than selecting one.

### Year-stem polarity

The source prints 甲丙戊庚王属阴 and 乙丁己辛癸属阳. 王 may be 壬, but if so the polarity groups are reversed relative to the conventional Heavenly Stem classification. The major-limit helper therefore requires explicit polarity input. A separate diagnostic exposes the literal, emended and conventional variants.

### Annual stars

The source gives a twelve-name sequence:

太岁、太阳、丧门、太阴、官符、死符、岁破、龙德、白虎、福星、吊客、病符.

A second occurrence prints 大阴 rather than 太阴. The list is headed 顺排流年例, but its placement anchor is not stated in the sequence itself. The helper preserves the ordered names and does not silently place them on branches.

## Source-backed outcome families

The three-volume text contains several distinct outcome layers:

- **Birth-hour segments:** twelve double-hours × three ordinal positions = 36 distinct slots. The transcription contains **37 source occurrences** because 亥时上四刻 appears twice, first under 天贯分宫 and again under 又天贯分宫. Both wordings are preserved as separate occurrences for the same slot. The segment claims concern parents, kin, siblings, livelihood, marriage, children, temperament and social/career standing. They are source claims, not verified event predictions.
- **Twelve-palace outcomes:** separate palace descriptions for parents, siblings, marriage, children, wealth, career, health, travel, property, fortune and servants.
- **Nine Yang/Nine Yin modifiers:** source polarity groups; the definition of Yin/Yang palace and their relation to the other star lists remain unresolved.
- **Strong/weak palace classes:** the source names strong and weak houses separately.
- **Nine Auspicious/Nine Adverse rules:** retained as a separate classification with the eight-name adverse-list mismatch.
- **Per-star branch outcomes:** the transcription contains individual star sections and branch verses; coverage is partial and requires collation against all three scans.
- **Annual/limit star outcomes:** twelve source-located summaries include 天虚、天贵、天印、天寿、红鸾、天库、贯索、文昌、天福、天禄、天姚 and 天哭.

The text also contains mortality and mourning rules. These are recorded as historical claims only; they are not applied to personal charts or scored. The 36 birth-hour slots are source-mapped at the ordinal segment level only; no clock-minute conversion or outcome scoring is admitted.

### Birth-hour segment coverage and scan locators

The machine-readable registry records one row for each source occurrence, with the literal label, short source anchor, editorial paraphrase, preceding heading context and NLC scan locator. It contains 37 rows but 36 distinct branch/position slots because the 亥 upper segment is repeated under two headings.

| Double-hour | Literal segment labels in the transcription | NLC Volume I PDF pages (1-based) |
|---|---|---:|
| 子 | 子时上四刻; 子时中四刻; 子时下四刻 | 11–12 |
| 丑 | 丑时上四刻; 丑时中四刻; 丑时下四刻 | 12–13 |
| 寅 | 寅时上四刻; 寅时中四刻; 寅时下四刻 | 13–14 |
| 卯 | 卯时上四刻; 卯时中四刻; 卯时末四刻 | 14–15 |
| 辰 | 辰时上四刻; 辰时中四刻; 辰时末 | 15–16 |
| 巳 | 巳时初四刻; 巳时中刻; 巳时末四刻 | 16–17 |
| 午 | 午时上四刻; 午时中四刻; 午时末刻 | 17–18 |
| 未 | 未时上四刻; 未时中刻; 未时下刻 | 18–19 |
| 申 | 申时上四刻; 申时中; 申时末刻 | 19–20 |
| 酉 | 酉时上四刻; 酉时中刻; 酉时末刻 | 20–21 |
| 戌 | 戌时上四刻; 戌时中刻; 戌时末刻 | 21–22 |
| 亥 | 亥时上四刻 (two source occurrences); 亥时中刻; 亥时末刻 | 23–24 |

**Interpretation limits:** upper/middle/lower is an ordinal organization of the source's 上/初, 中 and 下/末 labels only. The text does not justify converting these to modern minutes or assuming equal-duration intervals. Labels such as 辰时末, 巳时初四刻, 申时中 and 未时下刻 are preserved literally. The source's 先剋父/母 and 先刻父/母 markers are retained as wording, not translated into verified parental-death events. All outcome paraphrases are editorial summaries, not normalized scoring rules.

### First scan/transcription collation pass (2026-12-14)

The NLC Volume I scan (PDF pages 11–24) was compared visually with the current Wikisource working transcription. The downloaded scan is bound in the machine-readable registry by SHA-256 `ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760`.

| Slot | NLC primary scan | Wikisource transcription | Finding |
|---|---|---|---|
| 寅時中四刻, PDF p.14 | `輕快` | `輕怏` | Confirmed transcription variant; retain `輕快` as the scan reading. |
| 午時末刻, PDF p.18 | `先剋母` | `先剋毋` | Confirmed transcription variant; retain `先剋母` as the scan anchor. |
| 戌時中刻, PDF p.22 | `快樂` | `怏樂` | Confirmed transcription variant; retain `快樂` as the scan reading. |
| 戌時上四刻, PDF p.22 | Anchor `先刻父`; closing `損妻換續` | Anchor `先刻父`; closing `損妻換績` | The anchor agrees; the final character differs (`續` in the scan, `績` in Wikisource). A prior draft report claiming `先剋父` in Wikisource was incorrect and is withdrawn. |

The NLC scan also visibly confirms both `亥時上四刻` occurrences on PDF page 23: one under `天貫分宮`, the other under `又天貫分宮`. Their wording differs, so both remain separate source occurrences for the same ordinal slot.

The full 3,039-line Wikisource transcription contains exactly two occurrences of `怏` (lines 109 and 173); both are in this birth-hour passage. The corresponding NLC scan glyph is `快` in both clauses (寅中 `輕快`; 戌中 `快樂`). This suggests a repeated transcription-level 快/怏 substitution worth auditing elsewhere in the text. The full transcription contains two `毋` occurrences (lines 141 and 2911); the birth-hour occurrence at line 141 is `母` in the NLC scan, while the unrelated line 2911 has not yet been collated. It contains one `績` occurrence (line 171), where the NLC scan reads `續`. These are transcription witnesses, not distinct astrological rules.

This is a **selected-glyph first pass**, not a complete character-by-character collation of all 37 clauses. Full wording remains accessible in the linked Wikisource transcription and NLC scan. Other uncommon glyphs, punctuation, line breaks and possible transcription variants remain open; do not treat the four confirmed differences as an exhaustive list.

## Comparison with the modern 14-star engine

| Axis | Modern 14-star engine | 1607 Xudaozang method |
|---|---|---|
| Principal-star anchor | Five-Element Bureau + lunar day | Natal birth-year branch |
| Star set | Fourteen principal stars | Twelve-name year sequence plus month stars |
| Life palace | Lunar month/hour rule | Tian Zhang + birth-hour rule; wording unresolved |
| Body palace | Month/hour relation | Tian Zhang + 2.5-day reverse progression |
| Major limit | Adjacent natal palace progression | Life forward or fixed 申 reverse |
| Minor cycle | Source-defined 小限 | Separate 小运, with one arm unresolved |
| Annual stars | Modern Year-front/General-front families | Separate twelve-name Tai Sui sequence; anchor unresolved |
| Birth-time resolution | Double-hour branch | Three ordinal source-labelled segment positions per double-hour; literal labels vary |

The 1607 method is not an alternative parameter setting for the modern engine. It is a separate historical system.

## Research status and next steps

1. Collate the 18-star placement sequence and the disputed character variants against all three NLC scans.
2. Recover the full Life-palace rule and resolve the 印时 / 寅时 reading.
3. Confirm the annual-star sequence anchor.
4. Complete character-by-character collation of the 36 birth-hour slots against the NLC pages; resolve whether the two 亥时上四刻 entries are alternative readings or a duplicated editorial/printing passage, without merging them prematurely.
5. Extract all per-star branch verses and annual-limit rules into source-located clauses.
6. Compare the 1607 annual sequence with the later Year-front family and preserve the distinct lists.
7. Freeze the complete method before any empirical evaluation.

## Sources

- [NLC scan, Volume I, 续道藏 第167册](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139580_續道藏_第167冊.pdf)
- [NLC scan, Volume II, 续道藏 第168册](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139581_續道藏_第168冊.pdf)
- [NLC scan, Volume III, 续道藏 第169册](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139582_續道藏_第169冊.pdf)
- [Wikisource transcription: 紫微斗数](https://zh.wikisource.org/zh-hans/紫微斗数)
- 赵翊吾, “紫微斗数之起源与发展,” 云科汉学学刊 22 (July 2021), 79–98 — secondary historical study, used as a lead rather than primary proof.
- [2025 OSF preprint on Zi Wei star-placement arithmetic](https://doi.org/10.31219/osf.io/dwn8k_v1) — modern placement-method lead, not a source for the 1607 system.

**Privacy:** this document contains public historical research and generic method definitions only. No personal birth records, interviews, event histories or individual scores are included.
