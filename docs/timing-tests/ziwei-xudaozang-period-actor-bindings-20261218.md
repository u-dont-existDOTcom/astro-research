# 1607 Xudaozang: period actor, reverse-anchor, and small-cry relations

## Direct witness

Reopened [NLC shelf volume 167, 1607 Xudaozang scan](https://commons.wikimedia.org/wiki/File:NLC892-411999007380-139580_續道藏_第167冊.pdf) (SHA-256 `ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760`), PDF pp29–31, 57 and 110–111. The pinned [Wikisource transcription](https://zh.wikisource.org/wiki/紫微斗數) has SHA-256 `223de663bfa45e5421a07f5af8b718d1c725e9ceda1f84e3480e100104e9cf78`; raw lines 209–243, 577, 1475–1479 locate the passages. Page numbers are one-based PDF positions. This extends the earlier [neighbor-coordinate diagnostics](ziwei-xudaozang-period-neighbors-20261218.md) without resolving their common orientation or duplicated month animal labels.

## Conditional actor binding is not the natal sequence

Within the unpunctuated period passage on p110, the scan shows the actor/branch clusters 杖異寅申, 毛巳, 刃亥, followed by 俱從午逆. The surrounding glyph before 杖 visually resembles 同; the raw transcript reads 伺. No syntax is inferred from that disagreement.

The adjacent actor/branch tokens admit a conditional branch-pair positional reading. In printed pair order the first pair is 杖=寅, 異=申; exchanging the first two assignments instead gives 杖=申, 異=寅. Both retain 毛=巳 and 刃=亥. These are competing diagnostic bindings, not a complete placement algorithm: the printed branches could be counting anchors rather than fixed actor positions.

Under either positional reading the first pair is opposite and the second pair also opposite (branch separation six). In the earlier explicit natal construction (pp29–30), the four stars instead follow the consecutive reverse sequence from 杖, whose initial count starts at 子 for month one. The source gives the month-one quartet at 子、亥、戌、酉. All twelve natal month rotations therefore have adjacent, not opposite, 杖/異 and 毛/刃 pairs. No natal month rotation matches either conditional period mapping.

This structural counterexample argues against reusing the natal construction silently if the later positional parse were selected. It does not establish that the later branch tokens are fixed positions or that one assignment is canonical.

## Reverse versus earlier forward anchors

P110 ends after 刑酉姚丑亦 and the next page starts 逆順; thus 亦逆 is visible across the page break. The immediately neighboring 順 might attach to this phrase or the following Tai Sui clause. The earlier natal verse on p29 places 刑 from 酉 and 姚 from 丑 with explicit forward movement and a birth-month count. P30–31 separately specifies the forward 刑 count.

| Actor or phrase | Primary collated anchors | Mathematical comparator only |
|---|---|---|
| 俱從午逆 | reverse count from 午 | `(6-step) % 12` |
| 刑酉 / 姚丑 / 亦逆 | conditional reverse anchors 酉 / 丑 | `(9-step) % 12`, `(1-step) % 12` |
| Earlier natal 刑酉 / 姚丑 | forward anchors 酉 / 丑 | `(9+step) % 12`, `(1+step) % 12` |

A supplied mathematical displacement count (0–11) exposes both direction hypotheses. For either 刑 or 姚, reverse and forward coordinates coincide only at displacements 0 and 6. The period passage does not state the counting index to use; the comparator is not a lunar-month, elapsed age or annual-period conversion. No actor association is supplied for the anonymous common 午 reverse coordinate. None of the direction/counting candidates overrides the independently attested natal calculation.

## Crying star relation remains period-local

The first column of p111 contains the contiguous phrase 太歲合者小哭位. It follows the ambiguous 逆順 sequence above. A natural conditional reading locates 小哭 at a branch having a 合 relation to Tai Sui. This does not determine which type of 合 or a clock/calendar assignment.

The earlier p31 natal 天哭 construction connects the crying star to the natal birth-year 合, with the printed 子/丑 example. The existing declared conventional 六合 mapping, using those two as a pair, is therefore a comparison candidate against Tai Sui, not a source-specified annual table. For a supplied synthetic Tai Sui 子, the candidate is 丑; for Tai Sui 寅 it is 亥 by the separate conventional mapping, not a printed annual example. The period actor 小哭 is not identified with natal 天哭, and no 大哭, 月哭 or absolute direction is computed. The subsequent 申前一宮 / 輔甫 and Body-back clauses retain all their previous binding alternatives.

## Three-day expression can be a location-like condition without a calendar rule

P111 again describes 三日 as bearing an auspicious star and gives a 遷移宮 qualification of its strongest expression. P57, in the fifth functional-house section under 男女, also visibly uses the expression 三日官 in a high/strong context. The latter glyph matches the pinned raw transcription (官); this is additional lexical/context evidence, not a correction to 宮 nor a derivation from the third lunar day. The two p111 conditions — an auspicious star in the supplied locus and its correspondence with the migration palace — are exposed separately and as a conjunction. That conjunction describes the co-presence of conditions only; no compulsory negative converse, prognosis, or temporal index is inferred.

## Execution boundary

The new [diagnostic module](../../tools/timing_tests/ziwei_xudaozang_period_actor_bindings.py) and [synthetic regression tests](../../tests/test_ziwei_xudaozang_period_actor_bindings.py) cover both branch-pair readings, all twelve displacement counts and all twelve Tai Sui candidates, unknown coordinates/conditions, and invalid inputs. They use the existing natal month construction and explicitly declared conventional pairing as comparators, without changing either. No source-based fixed interpretation, age conversion, event scoring, empirical validation, private birth data or proposed general timing engine is included.
