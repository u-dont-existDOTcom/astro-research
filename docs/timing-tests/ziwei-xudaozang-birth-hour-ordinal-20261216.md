# 1607 Xudaozang: ordinal birth-hour source-occurrence lookup

## Source and coordinate contract

The Vol. I primary witness (NLC 続道藏第167册, PDF pp. 11–24) and pinned Wikisource raw lines 93–185 contain 36 ordinal branch/segment slots in 37 source occurrences. The linked [source inventory](ziwei-xudaozang-18-flying-stars-20261212.md) records the scan URL, hash, each occurrence's locator and the limitations of partial character collation.

The function `birth_hour_segment_evidence` in `tools/timing_tests/ziwei_xudaozang_birth_hour_segments.py` retrieves all source occurrences for an explicitly supplied zero-based branch and upper/middle/lower segment. The lookup does not calculate a segment from a clock time; it has no default. Both 亥-upper variants (raw lines 179 and 183) are retained with distinct headings and source identifiers.

## Literal opening-marker inventory (not outcome claims)

| Opening text category | Source occurrences |
|---|---:|
| Mother named first (刻 or 剋) | 13 |
| Father named first (刻 or 剋) | 11 |
| Explicit 無剋破 wording | 11 |
| No parental marker stated in opening | 2 |
| Total | 37 |

All non-巳 branches contain one slot in each of the first three categories. The two 亥-upper occurrences have the same opening marker but different surrounding wording. 巳 upper and lower begin with other topics, and are not assigned any parent-order or no-conflict marker by analogy. The two graphic forms 刻 and 剋 are preserved; the category groups by the named parent only. 無剋破 is a literal text class, not a prediction that parents will remain alive. A marker absent from the opening is not a proven negative rule.

## Selected continued primary-image review

The scan and transcription agree on the substance of several previously under-described or inaccurately paraphrased clauses. Corrections are editorial, not new character variants:

- 丑 middle, pp. 12–13 (raw 103): strained kin/sibling relationships and difficulty/delay concerning children occur in addition to the previously summarized livelihood and temperament themes. 寅 upper, p. 13 (107): youth hardship, weak kin and ancestral resources, self-support and later improvement.
- 寅 middle, p. 14 (109): both weak extended-kin support and a separate sibling phrase are present. The unpunctuated sibling/child phrase needs cautious parsing. The existing 輕快/輕怏 variant remains separately recorded.
- 卯 upper, pp. 14–15 (115): the already registered 奔波/奔彼 variant is visible; the children phrase contrasts early uncertainty with later realization. 卯 middle, p. 15 (117): the child phrase and limited sibling support must not disappear from the paraphrase.
- 辰 middle and lower, p. 16 (125, 127): child-related clauses (including 子息不孤 and initial uncertainty/later realization) explicitly appear; 辰 lower also mentions marital harmony. These cannot be treated as absent domains.
- 午 upper, pp. 17–18 (137): source gives sufficient livelihood, proximity to status, literary/martial or artistic ability and a strained-kin image, 六親冰炭. The former claim of harmonious kin and safety in danger is not supported by this passage. Preserve the ambiguous sibling wording instead of guessing. 午 lower, p. 18 (141): mother-first scan anchor and child-related phrase both occur; repeated setbacks and household establishment are distinct clauses.

### Later slots (未–亥)

Selected clause/domain review directly compared all 16 later occurrences with Vol. I PDF pp. 18–24. It supplements the opening-anchor and glyph-variant inventory rather than replacing it.

| Branch/segment | PDF page / raw line | Substantive editorial correction |
|---|---|---|
| 未 upper/middle/lower | 18–19 / 145; 19 / 149, 151 | Upright conduct and attracting resentment despite kindness; upper mentions ancestral property and an uncertain kin-clause boundary; middle also establishes a household apart from ancestry. Lower describes alternating joys and worries, and stability across life, not a later-life-only statement. |
| 申 upper/middle/lower | 20 / 155, 157, 159 | Upper adds proximity to rank and reduction of difficulties; middle adds a marriage clause and eventual household establishment. Lower describes early marital harmony, followed by an ambiguous child/peach-blossom expression: early childbearing is not established by the text. |
| 酉 upper/middle/lower | 21 / 163, 165, 167 | Upper adds cleverness and household formation; middle restores livelihood, household formation away from ancestry and children; lower restores attracting resentment and advances/retreats alongside independent household livelihood. |
| 戌 upper/middle/lower | 22 / 171, 173; 22–23 / 175 | Upper adds windfall wealth, limited filial conduct and the marital closing (already registered 續/績 variant); the child wording orders realized then uncertain. Middle adds the child clause and uses the scan's 快樂 reading. Lower adds literary/martial proficiency, authority and wealth/status, while the scope of 出家 and sibling wording remains unresolved. |
| 亥 upper (two), middle, lower | 23 / 179, 183; 24 / 185 | First upper has middle-to-late favor and no explicit child clause; second upper adds delayed children and later-years favor. Middle has a distinct parental age phrase and ancestral property, but no inference of parental death age; lower concerns the first marriage and early reversals before later household formation. |

The unpunctuated 申 lower and 亥 middle phrases and the 戌 lower 出家 wording explicitly retain interpretive limits; no exact ages, childbearing ages, marriage events or clock-minute cutoffs are derived from these terms. The seven existing confirmed character variants remain unchanged; the 戌 middle variant note's raw-line pointer is corrected to 173. The selected editorial tags and event domains are evidence-coverage aids, not outcome rules or a scoring rubric.

Full character-level collation and the operational mapping from clock time to ordinal slots are incomplete. These are historical source diagnostics only; no person, record or empirical outcome entered this analysis.
