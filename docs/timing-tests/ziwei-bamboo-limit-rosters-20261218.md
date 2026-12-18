# Zhu Luo San Xian: different explicit actor sets, unresolved reverse rule

## Directly read digital witnesses

The comparative clause concerns the historical "bamboo/net three limits"
(竹羅三限) label. Three accessible Quanshu witnesses and two edited Jielan
witnesses differ substantively. These are direct readings of accessible
electronic transcriptions, not verified physical facsimiles of the original
leaf or independent print lineage.

| Witness | Locator | Explicit principal actors |
|---|---|---|
| [Wikisource Vol II](https://zh.wikisource.org/wiki/紫微斗數全書/卷二) | 321–323 | Qi Sha, Po Jun |
| [Shidian Vol III](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzooy7dkbhh) | 172–174 | Qi Sha, Po Jun |
| [Nanyang Vol III §23](https://www.chenshupaipan.com/books/1/3238.html) | original l8 | Qi Sha, Po Jun |
| [Edited Jielan Vol I](https://shixingji.club/public/ziweidoushujielan) | 555–561 | Qi Sha, Po Jun, Tan Lang |
| [Tianji Jielan ch57](https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/57) | 34–38 | Qi Sha, Po Jun, Tan Lang |

Quanshu introduces an unexplained reversal referring to a preceding emperor
placement example (W 帝皇局, S/N 帝星局) and two numbers; no uniquely
reconstructible placement algorithm or start coordinate is supplied here.
The three readings name just Qi Sha and Po Jun in the three-directions/four-
correct-directions context. An additional 巨暗 clause and a major/minor
encounter follow separately. Jielan's verse names the three actors in compact
form; its prose names all three separately and includes a wider clause
involving both limits, 巨暗 and adverse annual Tai Sui actors. It does not
repeat the Quanshu reverse algorithm reference. Do not infer that either
book literally contains the other's roster. The historical outcome language
is not implemented or used to assess any person's health or life prospects.

Treat 巨暗 as a Ju Men alias candidate: W Vol II 355–356 and S Vol III 214
assign Ju Men the "dark" transformation, and edited Jielan 877/1040 does
likewise while explicitly qualifying when the darkness interpretation
applies. The named actor is thus separable from generic adversity, dignity
and any additional adverse contact. The larger Quanshu/Jielan rosters with
Ju Men are **candidate contact conjunctions**, not an automatic classification
or binding of all adverse actors. Jielan's annual adverse actor roster and
relative contact target are not uniquely specified by this clause.

## Contact geometry and split-versus-common scope

Retain four explicitly labeled coordinate candidates; no source-specific
geometrical convention is imposed:

- Same only (difference 0).
- Distinct trine only (4 or 8).
- Same or trine (0, 4, 8).
- Same, trine or opposition (0, 4, 6, 8).

This geometry is an operational hypothesis, not a universal translation
of 三方 or 四正. Distinguish the already documented absolute [Jielan named
groups](ziwei-jielan-competing-method-20261212.md) from rotation about a
limit anchor. The module accepts explicit four actor coordinates and an
explicit actor-layer hypothesis rather than assuming natal or mobile actors.
Both limits, an either-limit complete roster and a union of contacts
across the two limits are considered separately; the narrower any-actor
contacts are retained as sensitivities only. The major/minor encounter
is a separate raw same-place atom and caller-declared contact candidate.
The additional annual and adversity conditions are caller-supplied, not
generated from the principal roster. Missing data remain unknown.

## Important structural dependency under the existing natal kernel

The retained [principal-star placement kernel](../../tools/timing_tests/ziwei_natal_core.py)
gives 12 distinct layouts of these four actors across 150 bureau/lunar-day
coordinate combinations. Relative to Qi Sha, Po Jun is +4, Tan Lang +8,
Ju Men +9 modulo twelve. The first three always occupy one trine.
Exhaustively enumerating the deduplicated 12 layouts and independent 144
ordered major/minor locations gives 1,728 symbolic pairs per geometry.

Each table cell shows **either one limit contains the complete roster /
the union across both contains the complete roster / both limits each
contain the complete roster**, in that order.

| Geometry | Quanshu two | Jielan three | Two + Ju Men | Three + Ju Men |
|---|---:|---:|---:|---:|
| Same only | 0 / 24 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Distinct trine | 276 / 300 / 12 | 0 / 72 / 0 | 0 / 48 / 0 | 0 / 0 / 0 |
| Same or trine | 756 / 756 / 108 | 756 / 756 / 108 | 0 / 216 / 0 | 0 / 216 / 0 |
| Same, trine or opposition | 756 / 780 / 108 | 756 / 756 / 108 | 0 / 288 / 0 | 0 / 288 / 0 |

With a single anchor, the two- and three-actor rosters are equivalent
under same/trine or broader geometry for this natal kernel, although
literal wording differs. Across two anchors the broader union differs:
24 additional symbolic pairs for the two-actor form. The strict distinct
trine and same-only interpretations also distinguish the two literal
rosters. No tested geometry allows the same-layer expanded roster to
be contained in a single limit contact context. With an expanded
three-plus-Ju Men roster, the broadened union does allow 288 symbolic
pairs, compared to zero for either single limit. Consequently the
scope and layer question matters even when the two versus three named
actors collapse structurally. These are not empirical outcome frequencies
or a justified way to select one interpretation. Different star layers,
geometries, actor classification or star-placement methods can change
these comparisons.

[Diagnostic](../../tools/timing_tests/ziwei_bamboo_limit_atoms.py)
and [focused tests](../../tests/test_ziwei_bamboo_limit_atoms.py).
No selected contact, reverse placement, age, zodiac calendar, predictive
rule, score or human outcome is produced. Further recover the referenced
reverse placement example, original facsimile, source-bound yearly star
group, actor layers and scope before freezing candidates for empirical
testing.
