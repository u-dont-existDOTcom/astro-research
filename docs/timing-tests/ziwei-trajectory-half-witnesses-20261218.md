# Source-separated trajectory reversals and major-limit halves

Source-condition diagnostics for research only. The passages offer distinct
conditional narratives about changing prosperity and adversity rather than a
single unchanging natal judgment. They do not establish empirical validity,
an exact age cutoff, a star classification system, or a score.

## Quanshu: modest beginnings versus subsequent reversal

Three accessible digital witnesses:

| Witness | Locus |
|---|---|
| [Wikisource Vol III](https://zh.wikisource.org/wiki/紫微斗數全書/卷三) | 256, 258 |
| [Shidian Vol V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm) | 49, 51 |
| [Nanyang Vol V §49](https://www.chenshupaipan.com/books/1/3276.html) | Original l9 |

The two paragraphs describe distinct scenarios. Someone prosperous early is
described as later adversely affected when the major/minor limits and Tai Sui
are in conflicting contact and adverse stars are present. Shidian and Nanyang
add wording explicitly about encountering an adverse limit (逢凶), compared
with Wikisource's shorter wording. This may simply gloss the contact, or could
be an additional condition; the code preserves the shared conjunction and the
augmented interpretation separately. The earlier prosperity is scenario
context, not something these paragraphs compute. No geometry for the
three-period combined contact, nor classification of adverse stars, is
supplied by this paragraph. The second describes a person of modest
beginnings, a middling natal configuration (中庸), later supportive limits,
and favorable stars with dignity. Its qualitative stage is middle-to-late
life; no exact age is given.

The later stage's dignity predicate is caller-supplied and is not derived
from the natal principal-star roster. The diagnostic separates the chart
condition atoms from the two contextual earlier-life scenario flags; context
can be left unknown and must not be used as a predictor or retrospective
optimization input. No clinical or mortality claim is implemented.

## Edited Jielan Vol II: separate antecedents

[Shixingji Vol II](https://shixingji.club/public/ziweidoushujielan), section 10,
ll1145–1151, has two distinct headings; [Tianji chapter
99](https://tianjihq.com/zh-TW/learn/books/ziwei-jielan/99), ll34–38, and
[chapter 100](https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/100), ll33–37,
corroborate the displayed readings. This is edited electronic-text evidence,
not independent proof of print lineage or directly checked original leaves.

- The rise context includes a principal favorable luminary in the Life/Body
  configuration, an unfavorable opening limit (or a fallen placement or
  encountering adverse stars), and a later good limit in midlife. The passage
  attributes the reversal to strong natal roots. This is not Quanshu's
  explicit middling natal class. The code returns the individual early
  alternatives and their at-least-one candidate, not a unique grammatical
  resolution or a computed strength.
- The decline context describes absence of a principal favorable luminary,
  or its presence without temple dignity; early favorable limits or favorable
  star transformation; later waning limits. The passage invokes weak roots,
  not a requirement that all three time layers are in conflicting contact.
  Its prose and verse describe earlier gain and later difficulty;
  no exact age boundary is established.

The conjunctions are condition diagnostics, not forecasts. The rise's
principal favorable luminary does not require temple dignity in that clause;
therefore the rise and decline conjunctions can coexist under different
temporal predicates. Principal star existence, temple placement, adverse
contacts and root-strength interpretation remain distinct, even if the
caller supplies contradictory flags.

## A separate abundance-based half-decade witness

The same edited Shixingji text includes [composite
Vol V](https://shixingji.club/public/ziweidoushujielan) at l4367. Its
editorial note at l4019 declares the whole added fifth volume absent from
the original Jielan and compiled from two other Quanshu/Quanji editions.
The preface at ll43,63 corroborates four original volumes plus additions.
Therefore this is a **comparative supplement witness, not an original
1581 Jielan rule**; the precise original attribution is not verified.
The pertinent distinct half rule is not present in the three directly
compared Quanshu decade paragraphs (W l262, S ll54–55, Nanyang section
50 [l8](https://www.chenshupaipan.com/books/1/3281.html)).

The supplement describes a decade limit split by the abundance of favorable
or adverse actors, not their Dipper family:

| Source-described configuration | Major-limit ordinal 1–5 | Ordinal 6–10 |
|---|---|---|
| Abundant favorable | Favorable clause | Peaceful clause |
| Abundant adverse | Adverse clause | Relatively favorable clause |

These are paraphrases of historical wording, not model outputs. The note
explains the sequence with relatively rapid adverse and delayed favorable
effects, which does not itself establish an observed latency distribution.
Compare the distinct [Quanshu Dipper
halves](ziwei-quanshu-dipper-periods-20261217.md), where North stars are
associated with the first half and South stars with the second, independent
of the abundance distinction. A South-Dipper favorable classification can
therefore participate in the supplemental abundance rule's first half;
these concepts must not be silently equated.

The diagnostic uses two independent supplied abundance atoms, allowing
both or neither to match. A separate strict *relative* comparison (more
of one count than the other, ties activate neither) is an explicit
hypothesis for research, not a majority of all stars nor a canonical
threshold. Missing values propagate independently. Count comparison
does not set abundance flags. The source does not define the actor roster,
qualification, counting unit or a calendar mapping for year ordinals.

## Implementation and next evidence

[Implementation](../../tools/timing_tests/ziwei_life_trajectory_atoms.py)
and [focused tests](../../tests/test_ziwei_life_trajectory_atoms.py).
The tests include independent witness-specific clause markers, uncertain
conditions, hypothetical coexisting abundance, the 5/6 ordinal boundary
and all 64 relative count pairs for counts 0–7, not human charts.
No grade, event outcome, magnitude, score or natal/time calculation has
been added. For further study, obtain the original Quanshu/Quanji pages
underlying the supplementary rule and independently collate the 1581
Jielan Vol II leaves; recover the historical contact geometry and star
qualification/abundance rule, then freeze competing interpretations before
any independent validation with real outcomes.
