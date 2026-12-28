# Jung Moon–Ascendant association: source-block robustness and earlier replication evidence

## Internal diagnosis, not an independent replication

The [frozen v1 protocol](jung-marriage-replication-protocol-v1.md) and [complete results](jung-marriage-replication-results.md) are unchanged. This follow-up was selected after seeing the positive primary result. It asks whether one archival collection block entirely accounts for the excess. It reuses the 10,128 exchangeable zero-zone pairs, exact birth years, 2° geographic cells, archive hash and inclusive eight-degree orb. In each source block, 9,999 uniform within-stratum permutations use a distinct random stream. Since permutations are independent between source blocks, the streams can be added to simulate the full cohort and subtracted for leave-one-group-out diagnostic estimates. Observed and exact expected counts for both directions reproduce those in the original run. The overall one-sided p for female Moon–male Ascendant was 0.0055 (different Monte Carlo stream); the original frozen p remains 0.0042, Holm 0.0168 across four primary outcomes.

Only source groups with at least 100 informative records are disclosed; smaller blocks are pooled. No person-level values or small-stratum counts are released. P values below are raw, conditional diagnostic values, with no multiple-comparison claim. Group-specific results and leave-one-group-out comparisons reuse the same outcome data; overlapping subsets are not independently replicated studies.

| Source group | N | Observed | Expected | Excess per 100 | Ratio omitting group | One-sided p omitting group |
|---|---:|---:|---:|---:|---:|---:|
| A | 116 | 6 | 4.46 | +1.324 | 1.106 | 0.0076 |
| G | 1243 | 75 | 58.72 | +1.310 | 1.082 | 0.0378 |
| H | 1055 | 44 | 45.35 | -0.128 | 1.124 | 0.0028 |
| I | 763 | 37 | 32.97 | +0.528 | 1.107 | 0.0078 |
| J | 1455 | 66 | 65.50 | +0.034 | 1.126 | 0.0032 |
| K | 1669 | 75 | 68.16 | +0.410 | 1.109 | 0.0087 |
| L | 1647 | 79 | 69.88 | +0.553 | 1.104 | 0.0110 |
| M | 1871 | 91 | 81.52 | +0.507 | 1.106 | 0.0131 |
| pooled_small | 309 | 13 | 12.08 | +0.297 | 1.109 | 0.0055 |

Eight of nine disclosed groups have positive excess. Omitting each group in turn leaves ratios from 1.082 to 1.126; omitting group G, which contributes the largest absolute excess (about 16.28 hits of the 47.35 full-cohort excess), gives raw one-sided p=0.0378. These data suggest the signal is not wholly attributable to one source group. They do not rule out a common source artifact, shared demographic confounding, cohort eligibility selection, chance, or selective inspection. The reverse direction is included in the aggregate, not privileged by the result.

[Runnable code](../tools/astrohd/jung_marriage_source_diagnostics.py) · [Complete aggregate](jung-marriage-source-diagnostics-aggregate.json).

## Published earlier studies

- Thomas Shanks, **Research on Astrological Factors Between Married Couples**, *Astro-Psychological Problems*, December 1983, pp. 12–16 ([original publication, printed pp. 12–16](https://newalchemypress.com/gauquelin/gauquelin_docs/18_APP_2_1_dec1983.pdf)). Shanks selected 960 couples from 2,730 eligible Gauquelin heredity couples; the larger parent pool was 2,819. The study used birth-time/location records, a 10-degree orb, separate sex directions for conjunction/opposition and 199 randomized samples. The only nominal finding among the three stated aspect families was the male Moon conjunct female Ascendant (p < 0.03); female Moon conjunct male Ascendant was not significant. The author concluded the collection of results did not establish synastry effects. The older source pool is Gauquelin heredity and thus potentially overlaps ours; no exact record linkage has been performed. It is not independent corroboration, nor an exact replication of our narrower null and orb.
- Arno Müller, **Eine statistische Untersuchung astrologischer Faktoren bei dauerhaften und geschiedenen Ehen**, *Zeitschrift für Parapsychologie und Grenzgebiete der Psychologie*, I(2/3), 1957/58, pp. 93–101. [IGPP issue index](https://igpp.de/information/zfp/) confirms bibliographic identity; the [March 1983 review, printed p. 17](https://newalchemypress.com/gauquelin/gauquelin_docs/18_APP_1_2_mar1983.pdf) reports 300 intact marriages and 300 divorced couples, without significant replication of Jung's findings. This is potentially separate registry-derived evidence. The original full text was not retrieved. A [secondary tabulation, Understanding Astrology, printed p. 562](https://astrology-and-science.com/UA-3.pdf#page=69) reports 10/300 wife-Moon/husband-Sun conjunctions in intact marriages versus 19/300 in divorced marriages, 20/300 versus 17/300 Moon–Moon conjunctions (8° orb); it also states the Jung-like female Ascendant/male Moon maximum was not observed, without giving those directional counts. These are separate secondary-source readings, not a primary-table extraction. The [digitized archive index](https://dl.ub.uni-freiburg.de/diglit/zs_parapsychologie_ga) lists volume [1957/58](https://dl.ub.uni-freiburg.de/diglit/zs_parapsychologie1958-01); the index was reachable from a second authorized route, but the volume served HTTP 503 and web-tool access failed. Recover the original pages before making a quantitative combined comparison.
- Helgertz & Scott (2020), [Genus 76:34](https://doi.org/10.1186/s41118-020-00103-5), tested large Swedish marriage register data on zodiac-sign compatibility and divorce, not timed Moon/Ascendant directions; it cannot settle the present hypothesis.

The Shanks and Müller findings qualify the earlier impression that no relevant marriage-aspect replication was available. The distinctive work of the current experiment is its large, transparent exact-year and geographic matching, not the novelty of testing Moon–Ascendant. Next, recover Müller's source and identify a truly non-Gauquelin, time-of-birth cohort; freeze both directional outcomes before analyzing new records. The present source-group check supports further independent evaluation but not adoption of the aspect as a verified predictor.
