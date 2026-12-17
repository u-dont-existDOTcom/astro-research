# Quanshu North/South Dipper timing and star classification

## Source-local timing, not a new interpretation of natal placement

The three digital period witnesses agree on the two separate coordinates: North
Dipper effects in years 1–5 of the major limit and first half of the minor
limit; South Dipper effects in years 6–10 and second half. The text separately
calls South favorable for yang male/yin female, North favorable for yin
male/yang female. These are not commands to reverse the chronological halves
by gender, nor statements that every star in the favorable family always gives
a favorable result.

- [Wikisource Vol III](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷三), 論行限分南北斗, lines 269–273.
- [Shidian Vol V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm), lines 60–62.
- [Nanyang Hall-labelled Vol V](https://www.chenshupaipan.com/books/1/3282.html), section 51, original line 9.

## Which stars do the source classifications actually include?

[Vol I's star discussions](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷一)
give seven numbered North-Dipper entities: Tan Lang (1, l464), Ju Men (2, l469),
Lu Cun (3, l560), Wen Qu (4, l516), Lian Zhen (5, l444), Wu Qu (6, l434),
Po Jun (7, l501). Six numbered South entities are Tian Fu (1, l453),
Tian Liang (2, l483), Tian Ji (3, l408), Tian Tong (4, l439),
Tian Xiang (5, l474), Qi Sha (6, l492). The Tian Tong line says Southern
fourth and explicitly associates it with the South Dipper elsewhere in the
same paragraph. This is not the modern fourteen principal-star roster.
Vol I also explicitly affiliates Qing Yang and Tuo Luo with North (ll604–615)
and Huo Xing and Ling Xing with South (ll627–645), and calls Zi Wei central
(ll392, 403), without assigning a chronological half.

[Vol II's compact classification](https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二)
(ll345–371) names 19 distinct stars from Zi Wei through the two assistants
(including Lu Cun), even though its count says eighteen. It names four
additional North/South auxiliary stars. Preserve this count discrepancy rather
than dropping a named star or relabelling a later separate star as principal.
Its separate detailed opening descriptions (ll680–1158) do not mention
Tan Lang's Dipper in that specific opening, and describe both assistants as
joint where the compact list associates them with North. Other passages
may be more explicit; absence from this one opening is not a global negative.

The corresponding [Shidian Vol III classification](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzooy7dkbhh)
(ll192–238) and [Nanyang Vol III section 23](https://www.chenshupaipan.com/books/1/3238.html)
(original l8) also describe both assistants as joint. Both repeat the stated
eighteen count and 19 distinctly named principal entities. These two closely
aligned digital transcriptions are not established independent print witnesses.

| Passage-specific classification | North | South | Joint | Central-only |
|---|---:|---:|---:|---:|
| Vol I numbered | 7 | 6 | 0 | 0 |
| Vol I explicit including auxiliaries | 9 | 8 | 0 | 1 |
| Vol II compact (Wikisource) | 11 | 8 | 4 | 0 |
| Vol II individual openings (Wikisource) | 8 | 8 | 6 | 0 |
| Vol III compact (Shidian) | 9 | 8 | 6 | 0 |
| Vol III compact (Nanyang) | 9 | 8 | 6 | 0 |

The compact summaries also explicitly call Zi Wei central while labelling it a
joint North/South entity; preserve both attributes. A dual label does not
resolve whether the period is active in both halves, either half, or neither.
Under the compact Wikisource classification Zuo Fu and You Bi can be compared
to the North half, whereas the other three compact/detailed witnesses
give an indeterminate period match for them. This is source variation, not
evidence that one predicts better.

## Executable scope

[Ordinal comparison module](../../tools/timing_tests/ziwei_quanshu_dipper_periods.py)
requires an explicit classification passage and timing witness, star name,
source gender/polarity, optional 1–10 ordinal major-limit year and optional
first/second minor-limit half. It returns family, explicitly stated central
role, three independent comparisons (favorable family, major and minor timing),
and no score/outcome. Missing, central and joint labels produce unknown timing
matches; unknown is not false. Nothing automatically turns annual/civil dates,
lunar leap months, completed age, or a generic annual Tai Sui into the minor
half. A calendar-backed half-year boundary and the scope of auxiliary stars
remain separate unresolved candidates, as does the evidence-based predictive
test. All numerical examples use synthetic coordinate combinations only.
