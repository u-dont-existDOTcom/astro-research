# Valens: seven competing planetary period clocks

Source recovery, not a claim of astrological effectiveness. This family was
absent from the existing 90-column roster and the 150-column crossed geometry
experiment. It must not be confused with Firdaria or zodiacal releasing.

## Recovered source witnesses

Primary text in translation: Vettius Valens, *Anthologies*, Mark T. Riley,
[complete 172-page translation mirror](https://talk.vonabisw.de/Valens/Valens2.pdf).
Read Book IV 1–3 (printed p71 / PDF p71; 158–159K, 150–151P), Book VI
5K/6P and 6K and following daily calculation (printed pp117–120 /
PDF pp117–120; 252–257K, 241–246P), and the separately titled fifth-century
addition, Book X, 10.3 (printed pp168–170 / PDF pp168–170; 367–370K,
359–363P). Compare the [annotated Riley typesetting](https://raw.githubusercontent.com/janegca/latex-valens/main/Valens-Anthologies-Annotated.pdf#page=493)
(Book VI 6.6–6.7 and following; printed pp469–476) and
[Book X](https://raw.githubusercontent.com/janegca/latex-valens/main/Valens-Anthologies-Annotated.pdf#page=675).
The latter is the same translation, not an independently translated Greek witness;
some planetary glyphs in its text extraction are misread. The plain-name
Riley mirror controls numerical/actor transcription. No Greek edition collation
or authorship inference beyond the translator's section label was attempted.

## Exact clocks, kept distinct

Seven minor periods: Saturn 30, Jupiter 12, Mars 15, Sun 19, Venus 8,
Mercury 20, Moon 25. Sum 129. The source uses each nativity's own ascending
zodiacal order, not a universal sphere order (VI 6.6, conclusion of daily
calculation). The source describes sect-qualified luminary preference and
the first planet following the Ascendant if both luminaries are unsuitable.
Our helper accepts three-valued suitability externally, refuses unresolved
exact ties, and does not implement or choose a comprehensive suitability
rule. Explicit seed and exact zodiacal order are required for all clocks.

| Identifier | Rule | Source/interpretation boundary |
|---|---|---|
| vi6_rotating | Each major = 129 × 30 elapsed days. Within it, weighted 30-day months starting from major ruler. Within a monthly period, 129-day cycles advance their first ruler in natal order; days are weighted numeric lengths, clipped at the monthly boundary. | VI 5K/6P worked example. Formula on nominal 360-day year; use elapsed day count (source converts completed natal years at 365¼ plus residual days into nominal periods). |
| vi7_proportional | Same major/month clocks; monthly period divided into seven fractions by minor-period weights /129, from monthly ruler in natal order. | VI 6K numerical subdivision, exact proportional reconstruction; natal order extended to this level as explicit candidate. Printed numerical rows are separate witnesses, not assumed exactly normalized. |
| x3_reset_nominal | Same major/month clocks but each 129-day cycle within a month restarts at monthly ruler. | Later fifth-century addition 10.3 gives this alternative with intercalary days. Nominal 30-day month realization only; external month-length helper can replay explicit intercalary example. Not a full historical-calendar reconstruction. |
| vi7_global | Independent 129-day cycle from birth; cycle ruler advances one position; its internal day allocation begins with itself. | Following VI 6K, daily rule, 256K/245P. |
| vi7_global_49 | Same 129-day cycle units but the start ruler of each block of 49 cycles advances; then sequential cycle rulers within the block. | The accompanying alternative uses a 49-cycle grouping in its worked numerical count; not 49 actual elapsed days. |
| iv_quarters_literal | Major durations = minor years /4 × 365.5 days; proportionally subdivide major from its ruler. Shift the first ruler one position after each seven-planet cycle. | IV.1–3 literal coefficient 2 + 1/2 + 1/3 = 17/6 multiplied by minor periods; total 365.5. The source does not resolve the resulting half-day excess in a civil year here. |
| iv_quarters_julian | Same quarter roster with 365.25-day year, normalized subperiods. | Explicit computational sensitivity, not a literal source table. |

All return half-open exact rational intervals. No date rounding, smoothing,
post-hoc significance thresholds or automatic life-event predictions.
The date/clock realization and natal suitability remain separately declared.
The Book IV phase-anchor note starts after a prenatal new/full moon;
that phase search is not yet bound to a chart. Book X intercalary-day placement,
the literal VI 6K schedule, and full planetary transmission judgments
remain open.

## Numerical verification

- VI worked example: 52 × 365.25 + 124 = 19,117 elapsed days; source
  month-offset 667, cycle offset 22, subperiod offset 2; Mars/Saturn/Venus/Saturn.
  The separately printed global example uses 123 (not 124) residual days;
  19,116 = 148 × 129 + 24, the *149th* cycle. The global variants reproduce
  Venus/Saturn and Mars/Sun, respectively. The two printed day counts are
  not forcibly reconciled.
- X.3 worked example for monthly Saturn: 910-day period with 420 elapsed
  days; 3 full 129-day cycles + 33; Saturn first 30 then Sun 3. This is
  checked with the externally supplied 910-day span and the reset method.
- [Numerical cells](../../tools/timing_tests/valens_vi7_printed.py):
  all 49 cells compared against exact 30 × parent weight × child weight /129.
  45 within one hour, 46 within two hours. Larger residuals (printed minus
  reconstructed hours): Jupiter→Sun +19.9419; Sun→Jupiter +7.9419;
  Mercury→Mercury +8.9419. Source rows do not all sum to exact nominal
  duration; no repaired literal table substituted. Direct text extraction of
  plain-name p119–120 used; original Greek or earlier manuscript not checked.
- IV Saturn's literal first self-portion is 85 × 7.5 = 637.5 days.
- All seven methods tested for contiguous intervals and exact boundary
  transitions across all seven initial rulers on a 4,000-day invented horizon.

[Clock implementation](../../tools/timing_tests/valens_time_lords.py).
[Tests](../../tests/test_valens_time_lords.py). Source's generic favorable
and adverse reception distinction in VI 6.6 is conditional on natal
configuration, sect and the transmitter/receiver relation. Natural receiver
classes alone are a diagnostic, not a historical outcome judge.

Next: attach date-grid and interval-exposure adapters, then add a declared
candidate roster to the shared-shift/decoy experiment without modifying
its historical baseline or selecting seeds on observed events.

## Executable comparison adapter

[Date-grid adapter](../../tools/timing_tests/valens_exposure.py) and
[shared-shift runner](../../tools/timing_tests/run_valens_shift_rank.py).
The seven clocks now generate **59 declared curves**, comprising 25 period-entry
candidate curves and 34 natural benefic/malefic receiver-duration exposures.
This is not 59 independent historical methods.

- The five VI/X clocks are evaluated separately under three explicit
  unqualified seed assumptions (sect luminary, other luminary, and Ascendant
  successor), because complete suitability rules are not recovered. No seed
  is selected using observed events. Shared major/month clocks each appear
  only once per seed; removing systematic duplicates does not imply that
  remaining curves are all independent.
- IV.2–3 uses a named source interpretation: the tropical lunar longitude
  at the immediately preceding geocentric new/full Moon, then the first
  natal planet strictly following that longitude. The root is bracketed
  on actual ephemeris phase and bisected. This is not a claim that the
  original source uniquely defines a prenatal-phase algorithm. It resolves
  the computational bridge and leaves the interpretation explicit.
- Civil days are bins bounded by local midnight and converted to actual
  elapsed days. Each period boundary is assigned to exactly one half-open
  bin; receiver duration is divided by actual bin length, including 23/25h
  days. Excluding birth as a period-change event, period-entry counts and
  natural receiver classes are analytic diagnostics; they do not implement
  the original compound outcome judgment.
- Fixed candidate roster includes both favorable and adverse natural classes
  without using event polarity. Its two groups report separately from the
  three existing birth-date and eight sky/calendar controls. Unresolved
  source or prebirth horizon is unavailable, not zero. Existing 150-column
  runner is unchanged. Common-window shift ranks and complete-source
  group maxima reuse the prior diagnostic (not calibrated p-values).

Run an invented smoke fixture (external new output):
```bash
python -m tools.timing_tests.run_valens_shift_rank --smoke --output /tmp/new-valens-smoke.json
```
Authorized private experiments use an external person file and output;
never add a personal result to this repository.

Verification: actual Swiss ephemeris run of the existing invented fixture
and 16 birth alternatives; 5,433 daily bins, 1,024 shifts, 17 × 70 = 1,190
ranked cells, all 59 candidate curves and all 11 controls complete, no
unavailable phase. Eight sky/calendar control ranks were invariant across
the alternative charts. 55 distinct candidate rank vectors among 59
(the remaining coincident vectors are not treated as independent evidence).
No empirical person was scored. Synthetic diagnostics establish
implementation readiness only.
