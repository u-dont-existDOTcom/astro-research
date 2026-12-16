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

Full character-level collation and the operational mapping from clock time to ordinal slots are incomplete. These are historical source diagnostics only; no person, record or empirical outcome entered this analysis.
