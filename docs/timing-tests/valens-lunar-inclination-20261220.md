# What the Moon adds to Valens’s daily count

The [daily count](valens-operative-day-20261220.md) assigns one zodiac sign to a date. Valens then compares that sign with the Moon and with a second sign he assigns to the Moon. The [lookup](../../tools/timing_tests/valens_lunar_inclination.py) reconstructs those comparisons. The second sign, called the inclination, has nothing to do with measuring the angle of the Moon’s orbit.

## Reading the text

In [V.7, pp. 97–98 of Mark Riley’s translation](https://talk.vonabisw.de/Valens/Valens2.pdf#page=97), Valens distinguishes how the Moon relates to its inclination from whether the inclination equals the day’s sign. He also considers the day’s ruler, other planets, the standing of the signs and the yearly indications. His worked example links a day’s place to a topic. A single topic or aspect cannot reproduce all these steps.

[V.8, pp. 98–101](https://talk.vonabisw.de/Valens/Valens2.pdf#page=98) gives a prose example for a conjunction in Cancer and a table for the other eleven conjunction signs. With Aries numbered zero, let N be the sign of the last new moon and M the current Moon sign. Use the waxing or waning phase determined separately from the Sun and Moon.

1. Set d to (M − N) modulo 12.
2. The waxing entries have d from 1 through 5. The waning entries have d from 6 through 11. On this reading the table leaves a gap if the phase and sign disagree, at exact conjunction or opposition, and whenever the Moon is back in the conjunction sign. Return an unknown value there.
3. Each supported inclination is (N − 1 − d) modulo 12. This is a compact reconstruction of the entries. The text presents sign pairs.

For example, take a new moon in Aries and a waxing Moon in Gemini. The inclination is Capricorn. Gemini and Capricorn are five signs apart, so the Moon makes no traditional whole-sign aspect to its inclination. If the day’s sign happens to be Capricorn, its match with the inclination is still true. The two checks answer different questions.

## What was verified

The printed pages give 121 table entries and 11 positions in the Cancer example. The prose contains editorial supplements. In particular, Riley supplies several of the early waxing destinations and restores a waning sign. The [other English rendering](https://zodiac.stream/library/valens/120-8-on-the-inclinations-of-the-moon-in-the-new-moons-from-leo-and-the/) differs for the Cancer example. The [annotated typesetting of Riley, table 5.1](https://raw.githubusercontent.com/janegca/latex-valens/main/Valens-Anthologies-Annotated.pdf#page=424), also shows a same-sign waxing entry for Leo that the plain edition’s table omits. That typesetting is a derivative of the translation. The lookup follows the plain Riley pages throughout. Establishing a critical Greek text remains outside this reconstruction.

The [tests](../../tests/test_valens_lunar_inclination.py) check all 132 positions against a separate sign register, reject invalid signs, and distinguish unlisted combinations from absence of an aspect. The implementation uses the existing [whole-sign geometry](valens-chart-context-20261219.md). Since M minus its inclination is 2d + 1 modulo 12, the only possible traditional aspect between the two is a square, at offsets 1, 4, 7 and 10. This yields 48 squares and 84 pairs without a major aspect. Those counts describe table cells. They say nothing about rates of events or time spent in each sign.

## Limits on interpretation

The geometry can persist for more than a day. It supplies no independent confirmation of a particular date. V.7 distinguishes different conditions even when the Moon makes no aspect. It would take additional assumptions to map an unresolved condition to a favorable or unfavorable result in a specific part of life.

For a separate limit, see [IV.22, p. 88](https://talk.vonabisw.de/Valens/Valens2.pdf#page=88). In one Mars-to-Venus passage, Valens includes hostility, separation, family disruption, bereavement, intimacy, sexual activity, unstable friendships and accusations. Additional qualifications concern inactivity and work or physical troubles. The [selected clauses](valens-planetary-transmission-outcomes-20261219.md) encode only some of these possibilities. Counting the adverse labels cannot tell whether a couple grew closer or further apart. No existing rule, output, selection or direction score changes here.
