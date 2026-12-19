# Vedic source period families: common-shift comparison adapter

This work binds *existing*, source-collated arithmetic to the same exploratory
daily sample grid and complete-support comparison used for earlier Western
and Persian research. It introduces no new historical outcome doctrine.

Sources and previously collated witness details:
[BPHS ch46 map](bphs-ch46-dasha-source-map-20261207.md),
[Kalachakra source map](bphs-kalachakra-source-map-20261207.md),
[BPHS ch46 verse 200](https://www.siva.sh/brihat-parashara-hora-shastra/46/200)
(Bhayat/Bhabhog birth balance of Yogini), and the Phaladeepika source comments
in [prior shifted-star implementation](../../tools/timing_tests/phaladeepika_nakshatra_nisarga.py).
Maintain source words and prior interpretation labels; no new textual
claim of a unique balance is made.

Fixed roster, sampled at existing local-noon daily instants:
- 256 Phaladeepika shifted-star arms: Janma, Kshema, Utpanna, Adhana ×
  fixed-60, measured-duration, angular or full-first-parent balance ×
  360-day or 365.25-day year × six major/sub/third natural-class indicators
  and two separate same-lord Nisarga coincidence indicators. Full prebirth
  parent and child intervals are retained, not restarted from birth.
- 40 Kalachakra arms: existing longitude, fixed-15 and quarter-duration
  alternatives with equal-time versus actual angular-quarter input ×
  two fixed year clocks × major/subperiod and two class indicators.
  Only nine source major occurrences admitted; do not invent a later
  continuation when a date exceeds this window.
- 8 Yogini arms: BPHS 46.195–200 seed plus angular and root-measured
  remaining birth-nakshatra fraction × 360 / 365.25 clocks and two natural
  class indicators. This is the major period only; no invented child rule.
- 12 Ashtottari arms: existing 28-unit group birth balance × two original
  year lengths (360 and 365.2425) × each separate v17 Rahu eligibility
  clause, v23 day/paksha clause and a clearly ungated sequence diagnostic
  × two natural class indicators. Gate false/unknown -> unavailable,
  never zero; record per-arm availability and exclude incomplete
  source support from joint rank maxima.

All non-Yogini periods call source engines without reimplementing their
sequence/rotation. Jyotisha-specific full benefic/malefic doctrine is
**not** represented: the simple shared-four comparison uses Mars/Saturn
and Venus/Jupiter only, matching the generalized earlier diagnostic.
No nodes/luminaries or mixed planet classifications, and no event polarity
or topic judgment. Sidereal positions follow the existing natal engine's
Lahiri tropical-minus-ayanamsa realization at birth and all lunar roots.
No outcome-driven ayanamsa search. Ashtottari true-node choice and sect
inherit the existing natal computation; other node, ayanamsa, solar
clock and eligibility readings remain candidate extensions.

[Adapter](../../tools/timing_tests/vedic_period_comparison.py) and
[runner](../../tools/timing_tests/run_vedic_period_shift_rank.py) preserve old
rosters. [Tests](../../tests/test_vedic_period_comparison.py) cover the
roster, source support, independent eligibility and known Yogini seed.
Invented ephemeris smoke 3 charts × 327 columns = 981 ranked cells, 308/316
candidate arms complete; eight eligibility-gated arms incomplete across
all three charts. All eleven controls complete and eight sky/calendar
controls invariant. Missing birth balance or horizon support remains
unavailable in private runs, not an adverse prediction.

Next frozen private comparison: same controls, same birth alternatives
and circular shifts, source availability and complete joint group maxima.
Recover further conditional BPHS systems, actual source-year mapping,
subject-specific topic rules, calibrated evidence and independent events.
