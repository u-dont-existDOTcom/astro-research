# Quanshu and Jielan: natal/annual recurrence comparison

## Source-local witnesses and boundaries

These historical symbolic descriptions are not validated predictions. The two
Quanshu electronic witnesses are [Wikisource Vol III](https://zh.wikisource.org/wiki/紫微斗數全書/卷三),
lines 286–296, and [Shidian Vol V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm),
lines 74–81. The edited Jielan witnesses are [Shixingji](https://shixingji.club/public/ziweidoushujielan),
Vol II lines 1918–1937, and the parallel [Tianji chapter 104](https://tianjihq.com/en/learn/books/ziwei-jielan/104),
lines 33–47. Their physical lineage, independence and original 1581 text remain
unverified; distinguish the editor's footnote from the worked example. All
conditions below are authored paraphrases. No individual outcome or score is
inferred.

### Yang/Tuo overlap

Rat=0 and Jia=0; all example pairs below are symbolic coordinates.

| Source and locator | Natal conditions | Annual conditions |
|---|---|---|
| Quanshu W 290 / S 76 | Geng stem, Life Rabbit, Migration Rooster with natal Yang opposite Life | Geng stem: Flow Lu Monkey, Flow Yang Rooster, Flow Tuo Goat |
| Jielan 1920 | Jia: Lu Tiger, Yang Rabbit, Tuo Ox | Gui: Flow Lu Rat, Flow Yang Ox, same palace as natal Tuo |
| Jielan 1920 | Same Jia natal positions | Jia: annual Yang/Tuo occupy their respective natal Yang/Tuo palaces |
| Jielan 1922 | Alternate Geng example, Life Rabbit, ambiguous Yang/Tuo phrase around Migration and Career | Ding or Ji: Flow Lu Horse, Flow Yang Goat; or Geng: Flow Lu Monkey, annual Yang/Tuo relation to Rabbit |

The current Lu-position kernel reproduces the Quanshu exact Geng example and
both Jielan Jia examples. The edited Jielan Geng note (1924; Tianji 45–47) proposes
natal Yang in Goat and Tuo in Rooster, rather than Rooster and Goat. This
contradicts the general plus/minus placement explanation in the same edited
Jielan's Vol I (line 336, explicit Jia and Yi examples). It also contrasts with
Quanshu's Geng example. Preserve the conventional Geng parse and the editor's
Geng-only proposal separately; do not establish a new annual placement formula
from that natal correction. The Jielan Geng annual arms are distinct from a
resolved complete condition.

The overlap module gives four independent natal-to-annual same-palace atoms
(Yang to Yang, Yang to Tuo, Tuo to Yang, Tuo to Tuo). The general pair-overlap
and cross-role candidate are explicit generalizations of the examples, not a
frozen outcome model. Across the 100 synthetic independent stem pairs:

| Natal placement policy (annual kernel unchanged) | Same-role pair | Any cross-role | Either candidate |
|---|---:|---:|---:|
| General plus/minus verse | 14 | 12 | 26 |
| Editor's Geng-only reversal, sensitivity | 13 | 11 | 24 |

These are coordinate counts, not rates or tests on people. A natal and annual
stem need not be identical for same-role overlap because some stems share Lu
(e.g., Bing/Wu).

### Different recurrence actors

- Quanshu W 296 / S 79 refers to natal Qi Sha in the natal three-harmony context
  and **annual Flow Yang and Flow Tuo** adverse contact; the text retains
  temple status and favorable rescue exceptions. It does not simply describe
  a repeat of annual Qi Sha. The diagnostic compares natal same/trine,
  Flow targeting natal Life versus natal Qi Sha, and any versus both contacts.
  The supplied geometric hypothesis is returned, not selected.
- Jielan 1920 refers instead to contact of natal Qi Sha with annual Qi Sha.
  The current-year group independently comes from Jielan lines 1928–1930.
  The three-member consecutive group is not a uniquely identified branch or
  necessarily three simultaneous active actors. The any/all group arms expose
  uncertainty about this binding. Across 144 supplied target/year-branch
  pairs, same-palace geometry has 36 any-location contacts, same/trine 108,
  and same/trine/opposition 120. No geometry has all three members in contact
  with a single target in this finite grid. These high broad-geometry counts
  illustrate sensitivity, not predictive accuracy.
- Jielan 1922's alternate Geng example separately mentions annual Qi Sha and
  annual Yang reaching Life, with the limit arriving there. The in-palace
  group-membership and Yang atoms are reported separately, along with major
  and minor at-Life coordinates. The returned possible-pair atom is not the
  entire Geng condition; neither the period layer nor the group member is
  assigned automatically. Dignity and favorable-rescue inputs never act as
  automatic cancellation/override.

Implementation [diagnostic](../../tools/timing_tests/ziwei_quanshu_jielan_recurrence.py)
and [focused tests](../../tests/test_ziwei_quanshu_jielan_recurrence.py).
The independently supplied annual stem and branch labels are not a validated
calendar conversion. Actual age, clock, month/day, actor and contact bindings
remain distinct. Unknown inputs remain unknown rather than false. No
deterministic mortality, clinical prediction or empirical inference is made.
