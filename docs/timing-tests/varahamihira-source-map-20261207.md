# Varahamihira Bṛhat Jātaka, Chapter IX — Ashtakavarga timing source map

**Task:** astro-research-timing-method-coverage-20261206  
**Status:** source family identified and rule registry added; no personal scoring  
**Primary witness:** Varahamihira, *Bṛhat Jātaka*, Chapter IX, N. Chidambaram Iyer English translation (1885), printed pp.92–107.

## Source and interpretation boundary

The source is the 1885 English translation of *Bṛhat Jātaka*. Chapter IX is headed “On Ashtakavargas” and contains the seven planetary BAV contributor lists (verses 1–8), reduction notes, event/transit uses, Sarvashtakavarga uses, and an Ashtakavarga lifespan procedure.

This is a primary-text translation witness, not a fresh Sanskrit collation. Preserve the translator's terminology and distinguish it from any later software convention. In particular, the source's footnote says that “A.V. of a planet” means that planet's Ashtakavarga **before reduction**. Where the rule also refers to a total “after reductions,” those are separate inputs, not a contradiction to be erased.

The source defines the Parashara/Varahamihira table differences directly in the primary text:
- Varahamihira's Bṛhat Jātaka IX.1–7 gives the contributor lists;
- its total is 337 across the seven planetary BAVs;
- the Parashara table in BPHS chapter 66 is a distinct 337-point table with four differing contributor rows/six cells.

One secondary page labels the Varahamihira source as Chapter XIII; the 1885 primary translation is clearly headed Chapter IX. Do not propagate the secondary chapter number.

## BAV tables and reductions

The code uses three explicit BAV-table labels:
- `parashara_337`: BPHS chapter 66 Sanskrit-source table;
- `varahamihira_337`: Bṛhat Jātaka IX.1–7;
- `santhanam_english_omission_54_diagnostic`: a diagnostic reproducing the omission of Jupiter from its own 1st/4th BAV contributors in the Santhanam English rendering. It is not an admitted separate Parashara table.

The Parashara and Varahamihira tables differ in four contributor rows/six cells:
- Moon BAV, Moon's own contribution: 9th house included in Parashara, not Varahamihira;
- Moon BAV, Mars contribution: 9th house in Varahamihira, not Parashara;
- Moon BAV, Jupiter contribution: 2nd house in Parashara, 12th in Varahamihira;
- Venus BAV, Mars contribution: 4th house in Parashara, 5th in Varahamihira.

The reduction procedures also differ.

### Trikona

**Parashara, BPHS 67.4–5:** if any one of the three signs has zero Rekhas, no reduction is made; if all three values are equal, remove all; otherwise subtract the minimum from each.

**Varahamihira, Bṛhat Jātaka IX, reduction notes:** if one sign is empty, no reduction; if two signs are empty, remove the remaining value; equal triples are removed, otherwise subtract the minimum from each.

The two-zero case is therefore a source-defined difference. The code exposes `parashara_ch67` and `varahamihara_ch9` as separate Trikona variants.

### Ekadhipatya

**Parashara, BPHS 68.1–6:** if both signs are occupied, do not reduce. For one occupied/one empty pair, apply the source's subtract-or-remove rules to the empty sign. If both are empty and equal, remove both. The Sanskrit witness does not state what to do when both are empty and unequal; the source-verse implementation preserves that pair.

**Varahamihira, Bṛhat Jātaka IX, reduction notes:** both occupied, no reduction; one occupied/one empty, reduce the empty value to the occupied value if the latter is smaller, otherwise remove the empty value; both empty unequal, set both to the smaller value; both empty equal, remove both; if either sign has zero Rekhas, do not reduce. Cancer and Leo are exempt.

The code exposes `source_verse_68_3_5`, `varahamihara_ch9`, and `common_software` separately. The software comparator is retained even where its arithmetic matches Varahamihira, because the provenance is different.

## Event and timing rules

The full source-bounded inventory is in `tools/timing_tests/varahamihira_ch9_timing.py`. It deliberately separates the BAV source, the table layer, the multiplier, the transit trigger, the temporal resolution and Dasha conditions.

| Source passage | Domain | Rule and temporal resolution | Important limit |
|---|---|---|---|
| Sun BAV, p.100–101 | Father/paternal uncle | Total of reduced Sun BAV × raw Sun-BAV value in 9th from Sun; divide by 27; Saturn through remainder Nakshatra or trines | Malefic Dasha is required for the strongest stated result |
| Sun BAV, p.101 | Starting work | Avoid commencing work when Sun transits a zero-Rekha sign in Sun BAV | Sign transit, not a date forecast |
| Sun BAV, p.101 | Month of death | Reduced Sun-BAV total × raw 8th-from-Sun value; divide by 12; remainder is a sign/month; Sun through it or trine | Month **within an already identified death year**, not the year itself |
| Moon BAV, p.101 | Mother | Reduced Moon-BAV total × raw 4th-from-Moon value; divide by 27; Saturn through remainder Nakshatra/trines | Malefic Dasha gates the strongest outcome |
| Moon BAV, p.101 | Quarrel, anger, grief | Reduced Moon-BAV total × raw 8th-from-Moon value; divide by 27; Moon through remainder Nakshatra/trines | Separate from the maternal Saturn rule |
| Moon BAV, p.101 | Starting work | Avoid work when Moon transits a zero-Rekha sign in Moon BAV | Sign transit |
| Mars BAV, p.102 | Disease/death risk | Saturn through zero-Rekha signs in Mars BAV | Disease if Mars strong; death if weak and not Ascendant lord; strength threshold unresolved |
| Mercury BAV, p.102 | Son/friends | Saturn through zero-Rekha signs in Mercury BAV | No additional Dasha gate stated |
| Jupiter BAV, p.102 | Sons | Raw 5th-from-Jupiter BAV figure gives number of sons; inimical/debilitated planets count early deaths | Non-temporal count, not a date predictor |
| Venus BAV, p.102 | Wife, land, wealth | Venus through sign(s) with the largest reduced Venus-BAV value | Preserve ties for the maximum |
| Saturn BAV, p.102 | Disease, grief, danger | Sum figures Ascendant→Saturn and Saturn→Ascendant; the two sums are age-years, their sum is the danger year | Endpoint inclusion convention unresolved; similar rule stated for Mars BAV |
| Saturn BAV, p.103 | Death-year transit | Sun or Moon through the least-Rekha signs in Saturn BAV | Applies in the person's death year, not as a standalone death-year predictor |
| SAV, pp.103–104 | Transit quality | >30 favourable; 25–30 neutral; <25 adverse | Explicit threshold from this source |
| SAV, pp.103–104 | Electional | Use the rising sign with the largest SAV for good works and marriage/relations | Keep tied maxima |
| SAV, p.104 | Three life sections | Sum SAV in Pisces–Gemini, Cancer–Libra and Scorpio–Aquarius; largest section is prosperous | Age boundaries of the three life sections are not supplied |
| SAV, p.104 | Disease/misery year | Sum SAV in signs occupied by Saturn, Lagna and Mars | Age-year rule |
| SAV, p.104 | Poison/wounds year | Sum SAV in signs occupied by Rahu, Mars and Saturn | Separate age-year rule |
| SAV, p.104 | Son/wealth year | Sum SAV in signs occupied by benefics | Benefic set should be an explicit input |
| SAV, p.105 | Month of death | Raw BAV total of the 8th lord × 8th-from-Lagna SAV; divide by 12; remainder gives month from Aries; use 9th/4th for father/mother | Month within the already identified death year; the source does not explicitly state whether the 8th-lord BAV total is reduced |

These rules are not interchangeable with BPHS chapter 70. In particular:
- Varahamihira's father and mother formulas multiply the **total of the reduced BAV** by a house value from the **unreduced BAV**, then derive a Nakshatra.
- The Moon has a second, separate 8th-house Nakshatra rule with Moon as transit trigger.
- The Mars and Mercury rules use zero-Rekha signs and Saturn transit rather than the BPHS chapter 70 Pinda-derived windows.
- The Saturn/Mars path-sum method produces age-years directly.
- The SAV year-sum rules are age-year markers, not exact-day forecasts.

## Varahamihira Ashtakavargayurdaya — separate lifespan method

The notes to Bṛhat Jātaka IX describe a distinct Ashtakavarga lifespan calculation:
1. For each planet, multiply its BAV values by the Rashi Gunakara factors and sum.
2. Multiply the values in signs occupied by the planets by the Graha Gunakara factors and sum.
3. Add both totals, multiply by 7 and divide by 27. The quotient gives years; successive remainders yield months, days and smaller units.
4. Apply the listed planetary reductions (conjunction, debilitation, combustion, inimical sign, visible hemisphere, defeat in conjunction, and special Sun/Moon appearance). Where multiple reductions apply, the text says to apply only the largest.
5. Sum the adjusted planetary years, multiply by 3/4 and divide by 365 for the lifespan result.

The notes explicitly say that Ashtakavargayurdaya is one of four variants attributed to Parashara; the Iyer translation presents one variant and refers readers to Parashara Hora for the other Prakramanugata/Kritavriddhi/Akritavriddhi branches. Do not describe the printed formula as Varahamihira's unique invention.

The planetary formula weights the **raw** BAV rows (the source footnote defines a planet's A.V. as the table before reduction), converts the weighted total through the 7/27 quotient/remainder sequence, and then applies the largest applicable planetary reduction. The reduced BAV totals are not substituted into the weighted raw-table step.

The notes then give a Saturn-specific variant: compute the weighted raw Saturn-BAV total, add the sum of the Trikona/Ekadhipatya-reduced Saturn BAV, multiply by the raw Saturn-BAV value in the **8th from Lagna**, and divide by 27. The quotient is used directly for ages 34–66, reduced by 27 for ages 1–33, and increased by 27 for ages 67–100; a malefic Dasha is a death condition.

This is distinct from BPHS chapter 71's Rekha-to-duration table and from BPHS chapter 70's 8th-from-Saturn transit remainder. Do not merge them because they share the name Ashtakavarga.

## Cross-witness corroboration

A separate VedicReader BPHS Chapter 61 witness (different chapter numbering/edition from the 97-chapter VedicPupil/Santhanam map) explicitly describes Ashtakavarga as fourfold and gives Bhinna/Samudaya Rekha and Karana Daya arms with divisors 30/27 in verses 13–15. This corroborates the Bṛhat Jātaka note that the printed Ashtakavargayurdaya procedure is one of four Parashara-attributed variants. It does **not** define the Karana values or prove that the two witnesses share an identical recension; those remain separate open questions. See [the Chapter 61 source map](bphs-ch61-ashtakavarga-source-map-20261207.md).

## Implementation and validation status

- BAV contributor tables: Parashara and Varahamihira variants implemented in `bphs_ashtakavarga.py`.
- Trikona and Ekadhipatya: separate Parashara and Varahamihara variants implemented and edge-tested.
- Timing rules: source registry in `varahamihira_ch9_timing.py`; tests in `test_varahamihira_ch9_timing.py`.
- Lifespan arithmetic: synthetic helpers implement the raw-BAV Rasi/Graha weighted total, the 7/27 → 12/27 → 30/27 year/month/day conversion, and the Saturn-specific weighted-plus-reduced quotient with explicit age-band input. They do not yet apply the planetary half/third reductions or aggregate all seven planets into the final 3/4 ÷ 365 lifespan.
- No ephemerides, transit dates, personal lifespan values, or personal event scores are calculated.
- Remaining work: collation against a Sanskrit witness/commentary; exact sign-endpoint conventions for Saturn/Mars path sums; the full planetary reduction/aggregation order and smaller time-unit conversion; explicit source variant for the benefic set; and independent review of the age-class adjustment.

## Primary source

Varahamihira, *Bṛhat Jātaka*, trans. N. Chidambaram Iyer (1885), Chapter IX, printed pp.92–107: https://upload.wikimedia.org/wikipedia/commons/a/a9/The_Brihat_jataka_of_Varaha_Mihira_%28IA_b2488442x%29.pdf
