# Xudaozang: provisional conditional limit-clause bindings

**Status:** 93 selected candidate clauses across all 18 located sections; ten selected clause anchors checked directly against the primary scan; two limited coordinate predicates executable. **Not** a complete 1607 predictive engine or an empirical test.

## Evidence and scope

The underlying witness is the [NLC Volume III scan, shelf 169](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139582_續道藏_第169冊.pdf), PDF pp.52–67. The [earlier system reconstruction](ziwei-xudaozang-18-flying-stars-20261212.md) separates historical 18-Flying-Stars calculations from modern Zi Wei. This increment works from the same pinned 3,111-line raw [Wikisource transcription](https://zh.wikisource.org/zh-hans/紫微斗数) and its scan-located sections. All 93 short raw anchors were mechanically checked at the exact pinned line; section spans come from the prior visual inventory. This does not mean every character or conjunction has now been collated.

Files: `tools/timing_tests/ziwei_xudaozang_limit_clauses.json` (source locators, lexical propositions, tentative conditions and editorial domain summaries); `tools/timing_tests/ziwei_xudaozang_limit_clauses.py` (contact diagnostic); `tests/test_ziwei_xudaozang_limit_clauses.py` (invented coordinates only). This composes the existing project approach of separate chart-variable bindings and unresolved source predicates, rather than importing modern transit geometry.

The clause partitions deliberately preserve separate prose and verse claims, conditional adverse/favorable/mitigating branches, role-dependent claims, and annual plus longer-limit dependencies. The condition lists are **proposed conjunctions**, including inherited prose context. The source does not settle the logical grouping of compact star-name lists, which limit is intended by generic 限, or whether every inherited parent condition is necessary. Preserve these as research hypotheses instead of frozen predictive rules. The selected set is not exhaustive: omitted or unclear historical health/longevity claims are not translated into personal diagnoses or lifespan predictions.

## Targeted primary-scan checks

| PDF page | Evidence | Consequence |
|---|---|---|
| 58 | 文昌 is called 天福 in prose; the limit is explicitly in 亥, 卯 or 未; the preceding second 貫索 verse prints 貫祿 | Preserve distinct textual identities; only the explicit branch set becomes arithmetic |
| 59 | 天福 begins a separate section; its trigger prints 拱, not the raw transcription 供 | Raw witness remains preserved; use corrected lexical atom for this section |
| 60 | The property verse ends in 田莊 rather than transcription 田注 | Correct property wording without adding a predictive rule |
| 61 | Annual 紅鸞照 is followed by a ten-year qualifier; 天杖 is printed, not transcription 天仗 | Preserve annual-with-decade condition and the normalized star identity, not a guessed annual placement |
| 63 | Qualified 毛頭 passage prints 富貴 rather than 當貴; repeated 歲 is actually visible | Favorable status/wealth claim stays separate; ambiguous year-limit phrase not normalized |
| 64 | 天刑 explicitly says a good star in the same palace may reverse the adverse claim | Same-palace equality can be tested for an explicitly supplied candidate layer and complete benefic set |

Earlier scan-based trigger anchors for 天福 and 天杖 already used the corrected characters. This clause registry attaches both the raw line and selected scan reading, so downstream use does not treat a transcription error as a distinct contact family.

## What is executable now

For each selected clause, the adapter returns `candidate_matched`, `candidate_not_matched` or `candidate_unknown` for a proposed conjunction. A false atom defeats that conjunction; absent evidence is unknown, not automatically false or proof of absence. It produces no event, probability, lifespan, ranking, net score, or asserted prediction.

Only two coordinate predicates are currently implemented:

1. 文昌's explicit limit-branch set: 子=0, allowed 卯=3, 未=7, 亥=11. A matching branch alone is insufficient; the separate lexical contact must also be supplied. The source does not decide whether the input should be an annual, major or other limit coordinate.
2. 天刑's same-palace modifier: equality of the supplied Tian Xing branch with any branch in an expressly complete caller-selected favorable-star set. The input names its candidate layer. No taxonomy or natal/current layer is inferred. Missing completeness or missing coordinates yield unknown.

The synthetic tests enumerate all 12 branch positions for the first predicate and all 144 ordered pairs for same-palace equality. They also demonstrate that adverse and mitigating propositions can both match; no override or additive score is invented. Annual 紅鸞照 plus the decade context requires two explicit pieces of evidence. Generic 拱限, 照限, 拱照, 入限, 三合, 正照, 傍照 and similar expressions are not equated automatically.

## Remaining work

- Collate every selected clause and remaining clauses against the primary images; current section page ranges are deliberately not asserted to be exact clause pages except for the directly checked anchors.
- Recover the source's contact geometry from its definitions and worked examples, especially the distinctions among 拱, 照, 對, 傍 and 入. An earlier passage in the same transcription (line 279) gives a Leo/Aquarius opposition example and a same-branch 人馬寅 example; its exact printed wording and cross-system zodiac-to-branch mapping are still to be checked before use as a general definition. No mortality interpretation is needed to recover geometry.
- Resolve the annual anchor and alternate small-fortune arm. Recover dignity lookup and star-layer/taxonomy identity before evaluating any further geometries; role and group conditions need explicit agreed semantics.
- Freeze independent variants before any human-outcome testing; distinguish observed performance from historical claims and adjust for method selection.

**Privacy:** public source-derived notes, code and invented fixtures only; no natal records, interviews, turning-point dates, personal scores or individual forecasts.

## 17 December — targeted natal/limit context cross-check

Selected original 1607 National Library of China images rechecked: Vol II (shelf 168) PDF p61/raw transcription l2303 natal Tian Ku includes positive Tian Xing financial and Xing/Zhang authority language; Vol III (shelf 169) p56/l2985 limit Tian Ku qualifies favorable wealth with Xing absence (XDL-034), and the scan reads 奮發 rather than raw 舊發. This supports a context distinction, not an automatic opposite prediction. Vol III pp17–18/l2573 Tian Lu natal prose confirms 天庫天寶, 東北列六星, 刑沖破祿元, and 加刑減福 (distinct raw variants retained), mixed skill and resource-loss wording, and an alias 三台 that must remain distinct from the separately computed month/day auxiliary. Vol III pp54–55/l2959 Tian Yin outside-configuration/weak-palace clause explicitly allows favorable wealth/contact language; not all weak dignity is adverse. Relevant limit-clause anchors XDL-020..025, 032..036, 054..058 reviewed in pp54–57 and 60–61. This limited primary-image collation is stored in [the registry](../../tools/timing_tests/ziwei_xudaozang_18_flying_stars.json), not a complete literal transcription or resolved event-layer binding.
