# Critodemus 28-year clock and Seuthos/Hermes nested timing

Directly inspected Mark T. Riley's translation of Valens, *Anthologies* IV.26–29,
[PDF pp91–92, printed pp91–92](https://talk.vonabisw.de/Valens/Valens2.pdf#page=91),
193–205K / 193–195P. Section-specific transcription, not an independent
Greek witness. Do not merge these clocks with the 129-month Valens family.

## IV.26: Critodemus

Seven actor years, ordered outward by spheres: Moon 1, Mercury 2, Venus 3,
Sun 4, Mars 5, Jupiter 6, Saturn 7, total 28 years. The starting actor is
the Moon's single-degree ruler, using the traditional ruler of its sign as
the initial actor and descending sphere order thereafter. This is distinct
from the order used for durations: the seven natal planets then follow
their zodiacal sequence, beginning with the qualifying degree ruler.
After 28 years, advance the initial ruler one position in natal order.

The exact source example is Libra ordinal degree 6: Venus/Mercury/Moon/
Saturn/Jupiter/Mars, therefore Mars first for five years. Ordinal 6 is not
silently equated with the precise modern longitude 186.000°. For modern
computed chart coordinates, use half-open zero-based degree bins plus one,
but abstain at exact integral longitude boundaries. Two explicit date
realizations (360 and 365.25 days per year) are computational alternatives;
IV.26 here does not specify which one, and the nearby marginal note on
129-month distribution is distinct. No subperiod is invented.

[Calculator](../../tools/timing_tests/valens_critodemus_seuthos.py);
[date-grid bridge](../../tools/timing_tests/valens_exposure.py).
Six additional curves: major-entry count and natural benefic/malefic
receiver fractions for each of the two year clocks. These are exploratory
signals, not recovered outcome judgments. New versioned experiment flag
`--include-critodemus` leaves the prior 59-column Valens roster unchanged.
Total 65 candidate curves and 11 pre-existing controls. The invented
17-chart Swiss-ephemeris smoke with 1,024 shifts reproduced all 1,190 prior
cells exactly; 1,292 total cells, 1,286 ranked and 6 constant; all 65
candidates complete, 59 distinct candidate rank vectors. Sky/calendar
controls unchanged. No personal input was scored.

## IV.27–29: Seuthos / Hermeios

These sections describe sign-based annual, monthly, daily and hourly
coordinates. The initial year anchor depends on sect and natal placement.
The first passage gives luminary, Ascendant and Fortune alternatives;
the next emphasizes Ascendant/Midheaven, especially waxing lunar
conditions, and contains a damaged Node clause (translator's daggers).
We expose broad-four-place, narrow-ASC/MC and strict-waxing sensitivities
with unknowns propagated. A separate damaged-clause sensitivity uses the
Node only on an externally supplied night, waning, lone-angular reading;
this is an explicit restricted interpretation, not a recovered universal
Node priority rule. No default angular definition or sect eligibility.

- Annual sign counts inclusive from the supplied anchor (completed years
  as zero-based offset). Traditional ruler roster retained.
- Monthly sign uses sect luminary's current/natal separation from the
  annual sign. Both directional readings and arc-count versus sign-count
  are separate coordinates. The adjacent natal new/full Moon offset
  timing clause remains unbound.
- Daily rule uses 5¼ × completed years + residual days plus a separately
  supplied intercalary amount (Alexandrian clause). Exact modulo-12
  remainder retained with named zero-offset and inclusive floor sensitivity;
  fractional day handling and actual historical calendar remain unresolved.
- Hour coordinate applies two elapsed hours per sign from explicitly
  supplied birth-hour-relative offset; no unequal temporal-hour default.
  The separately described hourly factors, rising-time progressions and
  Dog-Star year are not recovered by this coordinate bridge.

These are source-aware executable coordinate functions and tests; **not yet
a complete chart/time-series candidate or historical outcome judge**. Next:
bind historical calendar and angular/phase anchor alternatives, and recover
the original context-specific transmission judgment tables in IV.17–25.

The [subsequent grid extension](valens-seuthos-annual-grid-20261219.md) binds named geometry/calendar variants and phase markers and provides a separate sampled-rank runner. Earlier counts and exact scalar assumptions are retained.
