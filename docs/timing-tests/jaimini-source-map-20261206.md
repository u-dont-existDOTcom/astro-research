# Jaimini sign-Dasha source map

**Task:** astro-research-timing-method-coverage-20261206
**Status:** source-defined candidate family identified; variants require freezing before any personal scoring.

## Why this is a new candidate family

The existing 90-method registry contains Vimshottari Dasha variants but no Jaimini sign-based Dasha system. The BPHS chapter 46 list also names Chara, Sthira and Shula among the other Dasha systems. Jaimini's Upadesa Sutras provide a separate primary source for sign-period systems, with additional commentarial variants.

Do not treat “Chara Dasha” as one unambiguous formula. The source has distinct rules for:
- the order in which the twelve sign periods run;
- the duration assigned to each sign;
- the direction used to count from a sign to its lord;
- Scorpio/Aquarius dual lordship;
- exaltation/debilitation adjustments;
- Antardasha order and duration.

Each source interpretation must be frozen as a separate arm.

## 1. Chara Dasha — Jaimini Upadesa Sutras

### Sequence order

Jaimini Upadesa Sutras, Adhyaya 2, Pada 3, Sutra 28 (numbering varies across editions), gives the sequence direction. The 1949 B. Suryanarain Rao translation reads the rule as:
- if the ninth sign from Lagna is odd, run the sign Dashas in zodiacal order;
- if the ninth sign from Lagna is even, run them in reverse order;
- the sequence starts from Lagna.

The Venkatesha commentary and modern technical implementations explain the relevant sign class as Vishama-pada (odd-footed) versus Sama-pada (even-footed), not simply a naive odd/even sign number. The word “panchame” and the sutra's numbering have competing readings. The 1949 translation, Venkatesha commentary and later critical-edition readings should remain separately documented; do not resolve the cipher/numbering debate by looking at the event results.

### Sign-period duration

Jaimini Upadesa Sutras 1.1.28, “nathantah samah prayena”, gives the years generally up to the sign occupied by the sign's lord. The Venkatesha commentary explicitly presents two readings. Its preferred first reading counts from the sign being timed to the sign occupied by its lord, excluding the destination sign; the own-sign case receives a special twelve-year period rather than zero. The commentary then preserves an inclusive-count alternative, counting the lord's sign as well, but says the first explanation is more appropriate. Keep both as frozen duration variants; do not choose between them by fit.

BPHS chapter 46, verses 155–166, also gives a sign-to-lord count for the Chara/Narayana-type Dasha. The two sources should be implemented as separate arms if their direction or lord-selection details differ.

### Direction of the duration count

Do not confuse:
- the global direction of the twelve-sign sequence, determined from the ninth sign from Lagna; and
- the per-sign direction used to count from each sign to its lord.

The technical commentary and modern implementations treat these as separate decisions. The exact per-sign direction rule must be frozen from the selected commentary/edition before scoring.

### Dual lordship and sign strength

Scorpio and Aquarius have dual-lordship variants:
- Scorpio: Mars and Ketu.
- Aquarius: Saturn and Rahu.

The source and commentaries give a hierarchy for choosing between co-lords based on occupation, conjunctions, sign nature/strength, exaltation and the duration produced. The placement of the exaltation test relative to the other strength tests is disputed. The vedaksha-vedic reference implementation exposes two separate readings for this ordering. Keep them separate rather than choosing one by fit.

A further rule adds one year for an exalted sign lord and subtracts one for a debilitated lord. Some modern lineages omit this because it can produce zero- or thirteen-year periods, outside the stated one-to-twelve range. This is a genuine method variant and should be tested separately if the selected source edition supports it.

### Antardashas

The 1949 Jaimini Sutras translation gives an additional subperiod rule at Adhyaya 1, Pada 1, Sutra 34. It reads the Rasi Dasha as divided into twelve subperiods, distributed among the twelve signs in proportion to their Rasi-Dasha durations; the translation also gives an order convention tied to whether Lagna is odd or even. This is not the same as assigning every Antardasha an equal one-twelfth. Preserve it as a Jaimini-specific source arm, with the translation's wording and numbering attached.

Separately, BPHS chapter 51, verses 5–9, gives a length and order rule:
- each Antardasha is one-twelfth of its Mahadasha;
- the starting sign is the stronger of the Mahadasha sign or its seventh;
- the progression pattern depends on whether the Mahadasha sign is movable, fixed or dual;
- the direction depends on the sign's odd/even classification.

The BPHS length rule and Jaimini sign-order rules are separate source layers. Preserve the source combination used by each candidate. Do not silently relabel BPHS Chara Dasha, Jaimini Chara Dasha and Narayana/Padakrama Dasha as the same system.

## 2. Other Jaimini sign-Dasha systems

The 1949 Jaimini Sutras translation and Sanjay Rath's Jaimini Upadesa Sutra book describe additional sign-Dasha systems, including:
- Navamsa Dasha (Adhyaya 2, Pada 3, Sutras 1–2), with separate starting-sign rules for odd and even/Abhimukha signs;
- Sthira Dasha (2.3.3–4), with seven/eight/nine-year periods for movable/fixed/dual signs and a starting point based on Brahma;
- Shoola Dasha (2.3.18–20 and 2.3.38–43 in the 1949 translation), used for event and longevity/death-related timing;
- Narayana/Padakrama Dasha;
- Brahma, Varnada, Mandooka, Paryaya/Gochara, Kendradi and other named systems.

These are not interchangeable labels for Chara Dasha. Each requires its own source extraction and exact sequence, duration, eligibility and event-domain rules. Shoola Dasha in particular should be kept as its own source-defined candidate, not merged into Chara.


### 1.1 Source collation update — 7 December 2026

The 1949 translation gives the global sequence rule at Adhyaya 2, Pada 3, Sutra 28: start from Lagna; the ninth sign from Lagna determines regular versus reverse order. Its translation describes the condition as odd/even sign. The Venkatesha commentary and later technical readings use the odd-footed/even-footed (Vishama-pada/Sama-pada) classification. These are not guaranteed to be identical groupings, so retain them as separate sequence variants until a critical-edition reading settles the terminology.

The Venkatesha commentary on 1.1.28 preserves both exclusive and inclusive sign-to-lord counts, while preferring the exclusive reading. It also contains special Scorpio/Aquarius dual-lord rules; the complete hierarchy and its interaction with exaltation/debilitation still require a line-by-line source transcription before implementation. The 1949 translation's 1.1.34 supplies a Jaimini subperiod rule that was previously missing from this map: twelve sign subperiods are distributed proportionally to their Rasi-Dasha lengths, with an odd/even-Lagna order convention. Do not collapse this into the separate BPHS 51 equal-twelfth rule.

## 3. Reference implementation and licensing

The Rust crate vedaksha-vedic, version 10.2.0, contains a detailed Chara Dasha implementation with source citations, separate sequence/duration rules, explicit dual-lord variants and a documented correction history. Its current source comments state that an earlier implementation incorrectly used a fixed sign-to-lord table independent of the actual natal chart. This is a useful independent implementation audit: a correct Chara Dasha duration must depend on the actual natal placement of the sign lord.

The crate source declares BUSL-1.1. It is not a permissively licensed code source for copying into this repository. Use it as a documented external reference only, and implement from the primary texts and chosen commentaries.

## Candidate admission protocol

Before any personal scoring:
1. Select the Sanskrit/translation/commentary witness for each candidate and record exact sutra/chapter numbering.
2. Freeze the global sign sequence direction.
3. Freeze the per-sign duration-count direction.
4. Freeze own-sign, dual-lord, exaltation/debilitation and year-length variants.
5. Freeze Antardasha length/order source and whether it is part of the candidate.
6. Build synthetic charts that exercise every branch, especially dual-lord cases and odd/even direction cases.
7. Keep Chara, Sthira, Shoola, Navamsa and Narayana as distinct model families.

No candidate in this source map has been scored against a personal event record.

## Sources

- B. Suryanarain Rao, Jaimini Sutras, 1949 edition: https://www.ebharatisampat.in/pdfs/ebharati-pdf-1619416068Jaimini-Sutras-Suryanarain-Rao-1949.pdf
- Jaimini Upadesa Sutras, Venkatesha commentary, Sutra 1.1.28: https://jaiminicommentary.wordpress.com/2010/02/01/sutra-1-1-28/
- Sanjay Rath, Jaimini Maharishi's Upadesa Sutra (1997 edition description): https://srath.com/misc/jaimini-maharishis-upadesa-sutra/
- External technical reference, Chara Dasha source and variant notes: https://docs.rs/vedaksha-vedic/latest/src/vedaksha_vedic/dasha/chara.rs.html
- External technical reference, Chara Dasha module: https://docs.rs/vedaksha-vedic/latest/vedaksha_vedic/dasha/chara/index.html

The external crate is a secondary implementation reference, not the primary authority for the rules.

## 9 December implementation update

See [bounded sign-period calculation and source corrections](jaimini-sign-periods-20261209.md): executable Chara, supplied-seed Sthira/Yogardha/Trikona, modern Narayana sequence and subperiod arms. Venkatesha and P. V. R. Narasimha Rao both rank dual > fixed > movable in the inspected passages; reverse modality is a sensitivity, not attributed to Rao. 1.1.34 has a twelvefold nested-division reading as well as the older proportional translation. Full strength, seed selection and outcome semantics remain open.
