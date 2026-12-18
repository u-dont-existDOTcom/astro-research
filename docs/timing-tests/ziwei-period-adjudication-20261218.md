# Quanshu period adjudication and Jielan priority readings

## Scope and witnesses

These are historical source-condition diagnostics, not predictions or scores.
Three directly read electronic Quanshu witnesses give the independent-judgment
paragraph and annual Tai Sui paragraph:

| Digital witness | Exact loci | Judgment vocabulary |
|---|---|---|
| [Wikisource Vol III](https://zh.wikisource.org/wiki/紫微斗數全書/卷三) | 267 and 279 | 吉凶 |
| [Shidian Vol V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm) | 58 and 66–68 | 吉凶 |
| [Nanyang Vol V, section 51](https://www.chenshupaipan.com/books/1/3282.html) | 9 (both clauses) | 順逆 |

Nanyang retains the adverse clause 歲限俱凶 despite using 順逆 for the
solo and paired judgments. It aligns closely with Shidian in the sequence
and the wording 太限 for one major/year pair; Wikisource instead displays 大限.
The pair identity is a parallel-witness normalization, not a silent emendation
or proof of independent print lineage. Physical editions have not been
critically collated. The author does not establish a mapping from Nanyang's
individual 順/逆 judgments to 吉/凶, nor imply a geometric motion direction
from that wording alone.

## Six judgments and five distinct opposition atoms

The first paragraph explicitly asks for individual evaluations of major limit,
minor limit, and Tai Sui, then evaluations of major/minor, major/Tai Sui, and
minor/Tai Sui encounters. The three pair judgments are independently supplied:
they are not inferred from the three single-period labels or copied from those
labels. The source supplies neither a general encounter geometry for 逢
nor a complete actor classification. This diagnostic returns independent
same-place, trine, opposition and caller-declared encounter atoms for each pair.

The ambiguous adverse phrase could refer to all three periods adverse, or
Tai Sui adverse plus at least one of the limits adverse. Both conditional
scope candidates are preserved; neither is treated as the selected meaning
or an exhaustive set of interpretations. Independently supplied adverse
atoms remain separate from literal W/S judgment-label adversity. Contradictions
remain visible. For Nanyang, no adversity is inferred from the raw label.
Neither condition being false implies safety or favorable outcome.

The next sentence names exact opposition of Tai Sui to major limit, minor
limit, and the three actors Yang, Tuo, Qi Sha. Return all five opposition
atoms separately. The actor layer is explicitly supplied as a hypothesis,
not inferred as natal or mobile. None of these five exact opposition checks
is changed by the caller's pair geometry.

Across 1,728 synthetic independent major/minor/Tai Sui branch triples:

| Declared pair-contact geometry | 0 edges | 1 edge | 2 edges | 3 edges |
|---|---:|---:|---:|---:|
| Same palace | 1,320 | 396 | 0 | 12 |
| Same or trine | 648 | 972 | 0 | 108 |
| Same, trine or opposition | 432 | 1,008 | 144 | 144 |

These are coordinate combinations, not observed charts or event rates. Two
pair contacts need not imply the third in the broad geometry; e.g., major
Horse, minor Dragon, Tai Sui Rat make the annual pair contacts but not the
major/minor pair. Do not use a single equivalence grouping for all geometries.

The independent annual judgment paragraph instructs examining Tai Sui's
three-direction/opposition context and says its arrival at the natal Life
palace is especially consequential. The explicit example binds Gui birth
stem, Zi natal Life palace and Zi Tai Sui. Return that specific fixture
separately from the general Life coincidence, and retain the candidate
trines/opposition coordinates with and without the annual palace itself.
No star classification, numerical intensification or parity/calendar inference
is supplied here.

## Jielan edited priority contexts

Direct comparison of [Shixingji edited Jielan Vol II](https://shixingji.club/public/ziweidoushujielan)
and [Tianji chapter 74](https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/74)
corroborates the displayed paragraphs without establishing independent
historical lineage or original 1581 placement:

| Article | Shixingji / Tianji lines | Source-local conditional claim |
|---|---|---|
| 1 | 1036 / 39–43 | Major decade and minor year; rhetoric emphasizes a declining or not-fallen major limit. A firm limit may lessen annual affliction. |
| 6 | 1045 / 68–70 | Strong natal foundation may qualify an unfavorable limit. |
| 7 | 1047 / 72–76 | Natal lack of favorable stars plus adverse convergence, even with favorable decade: temporary prosperity and gradual decline thereafter. |
| 8 | 1048 / 78–85 | Minor considered before major in a distinct context; weak decade and favorable annual minor may coexist, with possible later reversal. The editor expressly questions the passage. |

Article 1 does not literally say "major first" and does not supply a complete
precedence algorithm; its rhetoric privileges the major limit's condition.
Article 8 explicitly lists minor then major but is context-specific and
editorially disputed. The source does not state that weakness, decline,
fallen status, or firmness must be complements/synonyms. Distinct supplied
inputs allow both article-1 and article-8 atoms to be true without forcing
one result. Articles 6/7 separately concern natal foundation, not merely
major/minor strength. No universal priority or exception override is applied.

[Implementation](../../tools/timing_tests/ziwei_period_adjudication.py) and
[focused tests](../../tests/test_ziwei_period_adjudication.py). Missing
coordinates and judgments remain unknown. No event assertion, clinical or
mortality forecast, grading, scoring, or empirical inference is produced.
