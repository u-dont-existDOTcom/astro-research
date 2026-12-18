# Xudaozang Vol II hour-table order witnesses

**Direct source:** 1607 Ming Wanli 35 [NLC shelf Vol. 167](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139580_續道藏_第167冊.pdf) PDF pp36–37, [Vol. 168](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139581_續道藏_第168冊.pdf) PDF pp7–11, 13–17. Compared against the pinned 3,111 logical-line [Wikisource transcription](https://zh.wikisource.org/zh-hans/紫微斗数), raw lines 1501–1613 and 1627–1743. PDF page numbers are one-based. Directly inspected all ten diagram leaves; images remain external, not included in the repository. These are two separate source witnesses from the historical 18-Flying-Stars system, not modern star-placement tables or a validated astrological outcome method.

## Independent nine-member order candidate

Vol I p37 directly lists nine Yang and nine Yin shorthand star names in this order (each glyph below is an editorial normalized actor label, not a facsimile transcription).

- Yang: 紫 文 福 祿 印 壽 杖 庫 姚.
- Yin: 貴 紅 異 毛 虛 貫 刑 刃 哭.

The source qualifies the favorable/adverse balance by palace polarity; temple/joy/prosperous status can make that polarity qualification unnecessary. The meaning and source basis of palace polarity are unresolved. The hour labels are not palace-polarity definitions. In p37 姚 has wood (木), while the expanded Vol II p7 卯 row prints water (水). This is a direct same-edition element conflict, not settled by the later list.

Vol II pp7–11 displays an ordered hour-labelled table beginning 卯, and pp13–17 a second table beginning 酉. Both admit a simple **candidate**: independently rotate each nine-member sequence one position to the left for each successive row, concatenate the two rotated orders; the beginning row of each diagram has phase zero. Candidate phase is row ordinal modulo nine, not the branch index modulo nine. Hence the same hour in the two tables may have different phases: e.g. 午 is phase 3 in A but phase 0 in B. Within each twelve-row source ordering, the first and tenth rows have the same conjectural order. We do not assume the phase continues across successive cycles of twelve hours, that the tables are clocks, or that the diagram phase calculates a physical star position.

## Direct diagram collation vs normalized sequence

Reading each physical column top-to-bottom, then right-to-left, A mainly has 7/7/4 shorthand positions (the expanded 卯 row also prints elements). B mainly has 8/8/2, but the electronic transcription represents both as 7/7/4. Page breaks may split one hour across leaves. We store source columns and flattened electronic token order separately. Recurrent stylized 姚, 祿, 貫 etc. are normalized actor shorthands; isolated uncertain glyphs are represented by `?`, not guessed or replaced from the rotation. In particular A 卯 position 15 appears in the transcription as 貴, where the independent nine-member list predicts 貫; we defer exact scan glyph identification.

| Diagram, hour | PDF page(s) | Outcome of comparison to candidate |
|---|---|---|
| A 卯 | 7 | Position 15 unresolved; no other definite mismatch. |
| A 辰 | 7 | Position 3 祥 rather than candidate 祿. |
| A 巳 | 7–8 | First nine labels show the preceding row's rotation, last nine match current row. |
| A 午 | 8 | Full match. |
| A 未 | 8–9 | Position 5 紅 rather than 姚; scan p8 also shows 祿 where transcription has 綠. |
| A 申 | 9 | Full match. |
| A 酉 | 9 | Position 6 uncertain; raw 得, candidate 福. |
| A 戌 | 9–10 | Full match. |
| A 亥 | 10 | Full match. |
| A 子 | 10–11 | Position 2 printed 又 where transcription/candidate 文; positions 3 and 11 uncertain. |
| A 丑 | 11 | Full match. |
| A 寅 | 11 | Full match. |
| B 酉 | 13 | Full match. |
| B 戌 | 13–14 | Full match. |
| B 亥 | 14 | Position 7 printed 紅 rather than 姚; 紅 repeated at position 18. |
| B 子 | 14 | Full match. |
| B 丑 | 14–15 | Only 15 observed actor tokens (8 + 7), also short in transcription. No positional mismatch assignment or completion. |
| B 寅 | 15 | Full match. |
| B 卯 | 15 | Full match; raw token order instead has 毛虛貫刑 in its final group, lacks 異 and repeats 刑. |
| B 辰 | 16 | Full match. |
| B 巳 | 16 | Actor order full match but label prints 陰, unlike Vol II p5 prose and raw 巳陽. |
| B 午 | 16–17 | Full match. |
| B 未 | 17 | Full match. |
| B 申 | 17 | Position 16 printed 刑 rather than 哭; 刑 repeated; raw agrees. |

Among 24 directly inspected rows, 15 fully match the **actor-order** rotation candidate (6 of 12 in A, 9 of 12 in B). This is an exact deterministic textual comparison, not a fitted event score. Six rows have clear order deviations or a short length; A 卯, 酉 and 子 have unresolved cells (A 子 also has a confirmed mismatch). No printed deviation is overridden. Repeated hours/models are not independent evidence of empirical accuracy.

## Implementation and limits

`tools/timing_tests/ziwei_xudaozang_hour_tables.py` exposes the immutable observation rows, independent nine-name groups and their elements, a separately named rotation candidate, and explicit diagnostics requiring a supplied branch and diagram. A short row is not padded; positional mismatch count is left unknown on unequal lengths. Unresolved characters are not scored. The source-local polarity disagreement is returned separately from the row-order comparison. No phase, diagram, star taxonomic resolution, minute conversion, palace mapping, timing judgment or event interpretation is selected. The preceding discussion (Vol II p5) mentions matching stars/palaces, day/night and ordinal ke; no checked passage here says that a position in these diagrams equals a specific ke, house, or period. These rows therefore are a textual/structure witness, not an executable historical forecast.

Focused synthetic tests verify all 24 row anchors and branches, two rotation origins and recurrence, observed layout dimensions, B short/duplicate/conflicting cells, explicit unknowns and strict input rejection. The existing hour-landmark and dignity witnesses are unchanged. A later glyph-by-glyph palaeographic pass should revisit the uncertain cells and the original diagram symbols; do not infer their geometry or meaning from this structural comparison.
