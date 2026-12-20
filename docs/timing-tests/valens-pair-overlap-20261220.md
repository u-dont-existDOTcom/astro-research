# Comparing two calendars based on Valens

Do two independently calculated calendars mark the same days for social ties? How often does either calendar also suggest friction? The [comparison code](../../tools/timing_tests/valens_pair_overlap.py) keeps these questions separate. This is a modern experiment. Vettius Valens does not supply a percentage scale for compassion, a model of the behavior of two partners or this method for combining charts.

## Reading the source

In the Riley translation of the *Anthologies*, [Book IV, pp. 84–90](https://talk.vonabisw.de/Valens/Valens2.pdf#page=84) discusses planetary periods and the order of two rulers. The [luminary](valens-luminary-transmission-outcomes-20261219.md) and [planetary](valens-planetary-transmission-outcomes-20261219.md) notes document selected clauses. The short period used for this experiment comes from a separate [reconstruction of Book VI](valens-chronocrator-clocks-20261219.md), [pp. 117–119](https://talk.vonabisw.de/Valens/Valens2.pdf#page=117). Choosing that period and applying IV to it are interpretive steps. Valens considers the suitability of the luminaries before using the planet following the Ascendant. Starting there unconditionally is one experimental variant.

Use the cycle ruler as transmitter and the short subperiod ruler as receiver. In the existing registry, select only clauses with no additional local condition. The full natal, sect and transit context remains unresolved. The conditions for conclusions about marriage, in particular, can be missing. Preserve all four possible outcomes for each calendar.

- A favorable clause for marriage, alliance, support from friends or successful associations gives a social flag.
- An adverse clause for interpersonal, relationship or family conflict, a break or instability in friendship, or separation gives a friction flag.
- Both flags can occur together. Keep both.
- A period with neither flag supplies no evidence in this comparison. Missing input is a separate error.

The following table lists receivers for each transmitter under this filter. It can be checked against the [selected clauses](../../tools/timing_tests/valens_transmission_outcomes.py). A dash means no receiver selected.

| Transmitter | Social | Friction |
| --- | --- | --- |
| Sun | Moon, Venus | — |
| Moon | Mercury, Venus, Jupiter | Moon, Venus, Mars, Saturn |
| Mercury | Moon, Venus, Jupiter | Mars, Jupiter |
| Venus | Sun, Jupiter | Moon, Mars, Saturn |
| Mars | — | Sun, Moon, Venus |
| Jupiter | Jupiter, Venus | Saturn |
| Saturn | — | Sun, Moon, Venus, Mars |

The filter admits 12 social pairs and 17 friction pairs among the 49 possible ordered pairs. Two pairs meet both criteria. Mars to Venus illustrates a limitation. Its description includes attraction alongside adverse possibilities. The selected registry does not encode every passage about intimacy as a favorable alliance. A missing social flag should never be read as lack of attraction.

## Counting time

At the same instant in both calendars, count social flags in both, friction in either, social flags in both with no friction, and days without any flag. The first two counts can overlap. The third sits inside the first. One social flag alone is outside both the joint count and the no-flag count. Divide each count by the number of sampled days, including uneventful days. These rates describe calendar coverage. They cannot identify whom a social indication concerned or what occurred on days when people actually met.

With a missing time, evaluate a complete local birth day on a fixed grid. Keep scenarios separate through the comparison. Report ranges along with any equal-minute averages. Grid shares describe sensitivity to a modeling choice. They supply no prior probability for a particular birth time. An interval can have the largest average while never leading in an individual scenario. If tenth place is tied at zero, a rank including ties is especially uninformative. Retain raw counts, single calendars and ranks. Check a finer grid.

The [Book V.7 count](../../tools/timing_tests/valens_operative_day.py) poses a different question. When the target is a fixed place relative to the Ascendant, changing the rising sign rotates both the count and the target equally. At each date, two people can reach the same relative place only if the difference of their integer counts is zero modulo twelve. This necessary condition can fail for long stretches independently of any interactions. Keep the dates separate from the period comparison.

## Test limits

The [synthetic checks](../../tests/test_valens_pair_overlap.py) exercise all 2,401 ordered combinations of two periods. Swapping the two people preserves overlap. Reversing the two rulers within one chart can change it. The tests check the implementation only. Before testing a relationship claim, define the outcome, dates, missing-data treatment and alternative explanations. Compare independent observations including no contact and apparent misses. Separate participants' accounts from any reconstruction. A measure of caring behavior needs its own definition and a denominator of observed interactions.
