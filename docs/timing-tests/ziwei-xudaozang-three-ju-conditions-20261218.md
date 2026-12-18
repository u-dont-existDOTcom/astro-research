# 1607 Xudaozang: local 三局 and 三才 conditions

## Source and collation

Direct visual inspection of the 1607 [NLC shelf volume 168, PDF pp12, 18–19, 22–24](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139581_續道藏_第168冊.pdf), separately compared to the pinned [Wikisource transcription](https://zh.wikisource.org/zh-hans/紫微斗数) logical lines. Source PDF SHA-256 620b91ec07d670a4eec28e7848a2f58a4d921f08dc192060cfb01e0a9a5986c4; raw transcription SHA-256 223de663bfa45e5421a07f5af8b718d1c725e9ceda1f84e3480e100104e9cf78. The transcription is a secondary textual witness, not an independently dated edition. PDF page numbers are 1-based NLC shelf-volume scan positions, not printed folio numbers.

The three-configuration chapter 骨肉三局賦 begins at raw 1499. It does not use a simple additive, fixed weighting formula. The prose explicitly distinguishes named actors, which locations receive contacts, strength, subdivisions of an hour/day, and scope. The source’s historical event/wealth associations are descriptive records of the tradition, not established effects or forecasts.

| PDF page / raw line | Selected direct scan reading | Boundary |
|---|---|---|
| 12 / 1621 | 身命三日後輔四宮皆吉; 本日生時合刻; 三分善星一分廟旺 | Preserve 後 (different from 三日宮 below). Do not assign the four palaces, integer counts, fractions, or whether 善星 and 廟旺 overlap. The text says 12 hours/100 刻 but does not resolve these dependencies. |
| 18 / 1747 | 獨輔星高身命但得一星廟旺[damaged]一高強之位; 三日宮八刻內占其六陰之域 | The linking glyph is damaged in the scan, transcribed 昭 (possibly 照). Compare one dignified star and one illuminated high/strong position as independent existential conditions versus same-actor binding, without selecting either. The eight 刻 and six-yin-domain phrase does not establish six equal slots or a clock boundary. |
| 18–19 / 1749 | 台輔星獨高身命及三日宮俱得善星三合又得善星 | The lower-configuration clause explicitly mentions Body/Life, 三日宮 and 三合, then another benefic-star mention. It does not resolve whether the extra benefic is distinct or specify trine target quantification. Do not derive a full classifier. |
| 19 / 1751 | 不入局常人之命 … 台輔不得位富人命 | The non-configuration category is not a universal negative outcome: wealth is expressly discussed within this category. |
| 19 / 1753 | 或遇吉限善星財亦不積聚 | A specifically adverse root pattern can still be described as not accumulating wealth despite a favorable limit or star encounter; the pattern's grammar and target assignments need further resolution. It does not license a universal natal veto. |
| 22–23 / 1763–1765 | 天地人全…虛哭刑刃不照者為全照破者為之不全 | Keep the explicit four adversarial star shorthands separate, preserve contact absence versus destructive contact, and avoid imposing a single universal 照 geometry. |
| 23 / 1765 | 限入陽宮遇陽星者陰宮遇陰星者; 避忌之年遇哭星立見應也 | Explicit same-polarity relation and separately qualified year/crying-star encounter. The year-avoidance lookup and polarity/layer selection remain open. |
| 24 / 1769 | 天印入運限更在高強宮入廟則有重權之喜雖不入局主有吉慶之事 | Scan 則, not transcription 財. The enhanced-place clause states period entry plus high/strong palace and specifically 廟 (not merely 旺). The following concession explicitly admits favorable events even outside natal configuration. Do not infer a universal condition or settle the scope of the less-specific favorable clause. |

## Executable scope

The separate module `tools/timing_tests/ziwei_xudaozang_three_ju.py` adds local diagnostic candidates only; the nine existing historical timing-layer records remain metadata and the separate previous limit-clause bindings are unchanged.

- `middle_ju_one_star_candidates`: an explicitly supplied roster and scope, with star-level tri-state dignity and target-contact observations. Retains both same-actor and independent-actor existential readings; incomplete roster supplies unknowns, never assumed failures. This is a minimum-one diagnostic, not an exact-one requirement or a completed 中局 criterion.
- `three_talents_contact_candidates`: a source-ordered four-star set, all-no-illumination candidate plus any/all destructive-illumination scope candidates. No equivalence between the two contact relations, no selected scope and no precedence. This does not establish a natal ranking.
- `period_ju_conditions`: explicit star/palace polarity equality (including unknown), year-avoidance and crying-star encounter conjunction, and Tian Yin period-entry/high-place/廟 conjunction. Natal 局 membership is not a gate on the latter; the additional outside-局 diagnostic is explicitly separate. No authority, marriage, wealth or other event is predicted.

Each result preserves unknown evidence and `selected_rule: None`. Scope labels are explicit descriptions supplied by the caller, not validated historical layer assignments. Synthetic tests cover all 3^4 ordinary/destructive-state combinations on the four-star roster, all 3^4 period-entry/high-place/廟/membership combinations, all polarity pairs, one-star truth values, incomplete rosters, and invalid inputs. They establish only the stated logical relations.

The code does not implement 上局/中局/下局 classification, the 100-刻 civil conversion, 三日後/三日宮 mapping, universal contact geometry, high/low palace status, strength-witness blending, interpretive precedence, default polarity/table, event score or any personal outcome. Independent primary witnesses and external outcome validation remain necessary.
