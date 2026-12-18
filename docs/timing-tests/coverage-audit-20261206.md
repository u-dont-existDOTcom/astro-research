# Coverage audit of the 90-method timing benchmark

**Date:** 6 December 2026
**Status:** source-level inventory completed; new timing candidates not yet admitted.

## Scope

This audit counts the executable registry, not broad names in a prose list. The registry is assembled from TECHS1 and TECHS in tools/timing_tests/techniques.py, then run_all.py appends eight sky-only or calendar-control columns.

- TECHS1: 34 methods.
- TECHS: 48 methods.
- Chart-dependent total: 82 methods in 20 code families.
- Sky-only/control additions: 8.
- Total tested columns: 90.
- Of the 82 chart-dependent methods, 49 carry the registry's birth-time-sensitive flag and 33 do not. That flag means sensitivity to the time-of-birth input; it does not mean the method is independent of the birth date.

The exact family counts are:

| Code family | Methods |
|---|---:|
| Transits | 16 |
| Cycles | 5 |
| Godbout-style curves | 6 |
| Eclipses | 2 |
| Stations | 1 |
| Lunations | 1 |
| Moon | 3 |
| Solar arcs | 4 |
| Secondary progressions | 7 |
| Tertiary and minor progressions | 4 |
| Primary directions | 4 |
| Profections | 3 |
| Zodiacal releasing | 4 |
| Firdaria | 1 |
| Vimshottari dasha | 3 |
| Human Design | 3 |
| BaZi | 6 |
| Numerology | 3 |
| Maya calendar | 3 |
| Controls | 3 |
| **Chart-dependent subtotal** | **82** |

The eight additional sky-only/control columns are: any New or Full Moon; any eclipse; any planet station; Mercury retrograde; Venus retrograde; Mars retrograde; waxing Moon; and weekend. Counted separately, that is one lunation, one eclipse, one station, three retrograde series, one waxing-Moon indicator and one weekend indicator: eight columns.

Some concepts occur in both chart-dependent and sky-only form. For example, a chart-dependent eclipse method asks whether an eclipse is close to a natal chart point; the sky-only eclipse column ignores the birth chart. They are different controls, not duplicate implementations.

## What the current registry already covers

### Western and Hellenistic timing

The existing code includes slow and fast transits to natal planets and angles; planetary return cycles; six Godbout-style geometry variants; stations, eclipses and New/Full Moons near natal points; lunar returns and phase returns; solar arcs; secondary, tertiary and minor progressions; primary directions using Naibod's and Ptolemy's keys, with zodiacal-aspect and converse variants; annual profections; zodiacal releasing; and Firdaria.

The three profection methods include the year's time-lord, the profected Ascendant and the profected Midheaven. Zodiacal releasing includes level changes from Spirit and Fortune. These are already represented and should not be reintroduced under renamed labels.

### Vedic astrology

Three Vimshottari candidates test changes of second- and third-level periods, including a 360-day-year variant. The registry does not currently contain a separately source-defined rule combining a dasha lord with specified transits.

### Human Design

Three candidates test the number of natal open channels completed by daily transits, whether the transiting Sun or Earth completes a natal channel, and whether the transiting Sun or Earth occupies a natal gate. These are transit-overlay tests, not Human Design life-cycle or nodal-return rules.

### BaZi

Six candidates cover officer-star days, spouse-palace branch interactions, clashes with chart branches, month and year officer/spouse-palace signals, and ten-year luck-pillar changes.

### Numerology and Maya day-count

Three numerology candidates test personal day, month and year values of 1, 5 or 9. Three Maya calendar candidates test the birth day-sign, birth number and return of the birth day.

### Controls and Mastro-related methods

Three chart-dependent controls cover biorhythm critical days, emotional-cycle extremes and the week around the birthday. The eight sky-only/calendar controls are described above.

The six Godbout-style curves are geometric variants built from transit aspects and natal midpoints. They are not the same method as the separate published 71-theme Mastro forecast-curve procedure, which has its own documentation and evaluation. Do not count that separate procedure as a seventh Godbout curve or as an already-tested 91st method.

## Material gaps worth a source review later

These are gaps in the current timing registry, not claims that the systems work:

1. **Zi Wei Dou Shu timing:** no annual or decadal timing rule is in this 90-method registry. The separate public behavioral comparison of BaZi and Zi Wei Dou Shu main-star families is not a timing test.
2. **Vedic dasha plus transit combinations:** the registry tests period-change boundaries, but no compound dasha/transit rule has been admitted from a specific traditional source.
3. **Western solar returns and annual charts:** annual profections and several other time-lord/direction methods are included; solar-return chart rules are not.
4. **Human Design lifecycle/nodal timing:** the current three methods are transit gate/channel tests, not a predeclared Saturn, Uranus, Chiron or nodal lifecycle rule.
5. **Gene Keys:** no reproducible, source-defined event-timing algorithm has been identified for this registry. Do not invent one merely to fill the gap.

Before any gap is admitted, record the primary source, exact calculation rule, target event domain, timing window, parameters and failure conditions without looking at the personal event results. A broad tradition label is not a specification.

## Controls and immediate decision

The existing benchmark already has:
- circularly shifted event windows, preserving the event set's clustering;
- a best-of-90 correction for selecting the strongest technique;
- fit-then-test across the earlier and later portions of the chronology;
- event-area label-shuffling tests;
- an exact-day decoy-chart script for the chart-dependent methods.

The exact-day decoy script is not sufficient for a chronology containing uncertain date ranges. The new range-aware decoy runner in range_decoys.py scores the inclusive ranges directly. It uses the 82 chart-dependent methods; the eight sky-only columns are excluded from chart-specificity because they do not change when the birth chart changes.

There was no validated false-alarm rate in the previous run. The new range_alerts.py reports alert burden for all 90 columns. It counts an alert as a false alarm only inside an explicitly owner-confirmed quiet interval. Unreported dates and unmatched alert episodes are not assumed to be quiet or false alarms.

**Decision:** the interval-aware decoy and alert-burden/quiet-window controls are complete and merged in PR #53. The next task is source review of the five gaps above. Admit a new method only when its primary source, exact rule, parameters and failure conditions are documented and frozen before scoring. Personal results and private inputs remain outside this public repository.
