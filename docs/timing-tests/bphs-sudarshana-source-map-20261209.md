# BPHS Sudarshana Chakra timing — calculation variants

**Status:** synthetic period engine and explicit entry-chart placement flags. Not a validated event predictor.

## Source witnesses

- [BPHS 74, Sanskrit and ELS rendering](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-74/), vv.4–7, 19–28. V.23 uses the compound *tad-ādi-antardaśāḥ*; ELS understands it as subperiods beginning from the main period. V.22 mentions the year/month and two-and-a-half-day timing, but its text has an awkward compound and does not settle the shortest unit in the same explicit way as the English rendering.
- [BPHS English rendering, PDF page 227 (zero-based 226)](https://starlore.info/pdf/Brihat_Parashara_Hora_Sastra.pdf#page=227), vv.21–23, directly inspected page image. It allocates one year, one month, 2.5 days and 12.5 ghatikas to the four levels, with twelve repeating sign periods. Its reference to the first house for the first monthly period is ambiguous as to natal versus year's house; the same method is prescribed for the lower periods.
- [Lumin's documented implementation and source rationale](https://docs.lumin.guru/build/reference/tools/get-sudarshana-dasha) uses the year's own sign as monthly origin; the old natal-first monthly count is retained there as an expressly unsourced legacy comparator. It uses 365.25 days and equal-twelfth months; its documentation mentions but does not implement solar returns and solar-ingress months.
- [Parasara Jyotish's modern P.V.R. teaching notes](https://www.parasara.net/learn/sudarshan-chakra-intro-l54), Antardaśā section, describe a separate rule: start from the natal sign occupied by the major-period sign's lord. This is a modern interpretation, not a verbatim Sanskrit prescription; the notes identify disagreement with parent-sign starts. The worked example places the solar ring's first monthly period in Virgo when the major sign is Leo and the natal Sun is in Virgo. The modern teaching-note account is secondary, not an independently authenticated transcript.

## Calculation

For zero-based completed running years `y`, annual house = `1 + y % 12`. In each admitted ring, annual sign = natal anchor plus that zero-based house index, modulo twelve. The three ring anchors are Lagna, Moon and Sun signs. BPHS 74.19–20 instructs using Lagna alone when any two of these occupy one sign; otherwise all three rings are computed. They share the annual house index, not necessarily the sign.

The four timing levels are Dasha, Antardasha, Pratyantardasha and Vidasha. Under the fixed 360-day cycle:

| Period | Duration | Partition |
|---|---:|---|
| Dasha | 360 days | one running year |
| Antardasha | 30 days | 1/12 year |
| Pratyantardasha | 2.5 days | 1/12 month |
| Vidasha | 12.5 ghatikas = 5 hours | 1/12 of 2.5 days |

The arithmetic is internally coherent (60 ghatikas/day); no remainder month or shortened lower-period adjustment is needed. A normalized 365.25-day clock divides the supplied fixed year into twelve equal children at each level. It is a separate computational sensitivity, not a claim that all four literal source durations are preserved, nor an astronomical solar return.

Three explicitly selectable recursive start policies:
- `parent_sign`: begin each subcycle at its parent's active sign; consistent with the v.23 translation and modern documented implementation.
- `natal_ring`: restart from the same natal ring anchor, a legacy diagnostic of the ambiguous English first-house wording; not independently established as an authoritative historical rule.
- `natal_lord_placement`: begin from the natal sign occupied by the parent sign's classical lord, following the modern teaching-note monthly interpretation; recursively extending this to shorter levels is a declared experiment.

These are coherent candidate families, not a source claim that every recursive extension is explicitly specified. Each ring is calculated independently. Half-open exact rational elapsed-day intervals, zero-based path indices and one-based natal ring house numbers make every boundary deterministic. Solar-return/ingress dates and independently sourced lower-level start alternatives remain open.

## Outcome inputs and disagreements

BPHS 74.24–26 applies placement judgement from each active sign, at the relevant period's beginning in the English rendering; the modern teaching notes likewise specify entry charts rather than repeating static natal assessment. The generic engine accepts supplied entry-planet signs and explicit benefic/malefic classifications, not a default taxonomy. It returns separate flags, not a numerical fortune score.

The English witness and ELS translation agree on beneficial placements for benefics in angular/trinal/eighth houses and malefics in the third, sixth and eleventh. They disagree on the treatment of benefics in the sixth and twelfth: the English witness makes them adverse; ELS renders them auspicious in v.25. The English witness also specifies harmful node-only houses, while ELS v.24 refers to Rahu's presence. Keep these as translation-reading arms, not two independently attested Sanskrit lineages. The number of malefics is recorded; a strict numerical majority flag is a diagnostic, not a resolved translation of the source's unspecified "many".

The broader rules in vv.7–17 include aspects, lordship, dignity, mixed influences, strength and varga modulation; vv.27–28 cross-check Sudarshana with Ashtakavarga. These are not collapsed into an ungrounded composite. Event-specific interpretation, entry-epoch ephemeris binding, solar-return timing, and the Ashtakavarga comparison remain unimplemented.

## Implementation and tests

- [Generic calculator](../../tools/timing_tests/bphs_sudarshana.py)
- [Synthetic tests](../../tests/test_bphs_sudarshana.py)

The tests cover three-ring coordinates, Lagna-only gate, both clock partitions, all 1,728 shortest-period boundaries in a year under each clock, recursive sequence alternatives, source witness differences and explicit missing-input errors. No personal chart or event record is used.

Update: [the period-entry astronomy and house-topic bridge](bphs-sudarshana-entry-bridge-20261209.md) is now executable and smoke-tested. The strict event mapping, ring aggregation, full chart judgment and Ashtakavarga corroboration remain open.
