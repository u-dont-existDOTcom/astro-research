# Firdaria: competing nodal placement and planetary association clocks

Historical source recovery and an exploratory calculation library, not evidence
of astrological validity.

## Sources and distinct interpretations

- Al-Biruni, *The Book of Instruction in the Elements of the Art of
  Astrology*, trans. R. Ramsay Wright (1934), [translation, §§395 and
  438–439](https://www.skyscript.co.uk/pdf/pubs/texts/albiruni/docs/albiruni.pdf).
  §395 gives the Persian period scheme, sect-specific start and equal
  sevenths, with the first seventh governed by the major lord alone.
  §§438–439 table supplies the planetary durations and the nodes without
  planetary associations. The available machine-extracted table reads
  north-node duration as one year, inconsistent with the footnote total
  of 75 and seven-planet total of 70 with the two-year south node. Some
  association-hour values also differ between repeated entries. The
  scan glyphs were not independently verified; these extraction residuals
  are NOT promoted to historical alternative clocks.
- Öner Döşer, *Astrological Prediction: A Handbook of Techniques*,
  [authorized publisher extract, pp37–41](https://bendykes.com/wp-content/uploads/2016/08/ap-extract.pdf)
  specifies the 3-year north node, 2-year south node, 75-year repeat,
  exact seventh divisions, placement at the end of either sect sequence
  versus after Mars, attributed to Schoener and Bonatti respectively.
  Those author attributions are secondary, not direct readings of their
  original texts. The machine-readable durations have been reconciled to
  this explicit witness, not to the inconsistent OCR hours. The handbook
  discusses natural planetary meanings, natal places and rulerships;
  full compound judgments and their event semantics are not recovered.

Ordered major periods (durations in years):

| Day (both witnesses) | Night, nodes last | Night, nodes after Mars |
|---|---|---|
| Sun 10 | Moon 9 | Moon 9 |
| Venus 8 | Saturn 11 | Saturn 11 |
| Mercury 13 | Jupiter 12 | Jupiter 12 |
| Moon 9 | Mars 7 | Mars 7 |
| Saturn 11 | Sun 10 | North node 3 |
| Jupiter 12 | Venus 8 | South node 2 |
| Mars 7 | Mercury 13 | Sun 10 |
| North node 3 | North node 3 | Venus 8 |
| South node 2 | South node 2 | Mercury 13 |

Each planetary major starts with its own one-seventh segment, followed
by six associations in descending sphere order (Saturn, Jupiter, Mars,
Sun, Venus, Mercury, Moon, cyclic). The nodes have no sublord. The two
nodal-placement readings coincide for day births; there is no claim
that the matching day arms are independent. Explicit repetition at 75
years follows the handbook.

## Executable variants and limits

[Implementation](../../tools/timing_tests/persian_firdaria.py) uses exact
rational elapsed days, no calendar rounding. Three computational year
lengths (365, 365.25, existing mean tropical constant 365.24219) are
sensitivity choices, not three historically distinct Firdaria doctrines.
Civil-anniversary/solar-return clock mapping has not been recovered or
implemented. The original `techniques.firdaria` function is unchanged;
the new nodes-last/tropical schedule reproduces its boundary sequence
over two full cycles within 1e-9 day. Note that the old function
represents a node period as self-association, while the new clock
distinguishes a node period from a planetary association.

Six clock/placement alternatives, each with 14 predeclared diagnostic
curves: major start, planetary segment start, all state starts (including
the nodes); fraction under a node; major and subordinate natural benefic
and malefic exposure; separately major/subordinate whole-sign angular
occupation, angular domicile rulership, natal domicile-or-exaltation.
The latter are deliberately simple chart-conditioned markers, not sourced
net favorable/adverse event predictions. No invented node class or
classification of neutral luminaries/Mercury. Birth is not counted as a
change; civil bins are half-open, integrated by actual elapsed duration,
and an unsupported prebirth horizon remains unavailable. Missing natal
geometry removes only the six natal geometry curves for each alternative.

[Tests](../../tests/test_persian_firdaria.py) cover both sects, both
placements, all three clocks, exact 75-year totals, no gaps, nodal and
repeat boundaries, legacy replay, geometry support, unequal bins and
duplicated day placements.

[Separate shared-shift runner](../../tools/timing_tests/run_firdaria_shift_rank.py)
does not modify any old roster. Invented ephemeris smoke:
`python -m tools.timing_tests.run_firdaria_shift_rank --smoke --output /tmp/firdaria-smoke-new.json`.
Three charts, 84 declared arms and 11 inherited controls, 285 ranked
cells, all arms complete, 41 distinct candidate rank vectors. All eight sky/calendar controls have invariant
ranks across charts. The 84 computational arms are not 84 different
historical timing systems. No private chronology or result in this file.

Next: freeze the separate retrospective comparison on the same
postbirth support with exact shared controls before joining with older
matrices; recover original Bonatti/Schoener/Persian witnesses, natal
judgment rules, calendrical conventions and independent outcomes.
