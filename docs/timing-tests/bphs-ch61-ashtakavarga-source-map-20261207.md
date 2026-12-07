# BPHS Chapter 61 — fourfold Ashtakavarga Daya source map

**Task:** astro-research-timing-method-coverage-20261206  
**Status:** fourfold taxonomy identified; rule registry and synthetic integrity tests added; no lifespan calculation or personal scoring.

## Recension and source boundary

This is a separate BPHS chapter-numbering/edition witness from the 97-chapter VedicPupil/Santhanam source map used for BPHS Chapters 66–71. The accessible VedicReader witness labels this passage Chapter 61, *Uttara Ayurdayakathane* (“Further discussion of longevity”), and supplies Sanskrit with an English rendering. Do not silently align its Chapter 61 numbering with the other witness's Chapter 71.

The source is not treated as a critical edition. Preserve its exact chapter/verse numbering, its own translation, and the possibility of recension differences. This is a source-family discovery, not proof that the two witnesses are identical.

## Wider 32-method Ayurdaya taxonomy

Verses 1–3 classify a wider set of lifespan methods. The translation describes Pinda as twelvefold; Dhruva/Rashmi as twofold; Amsa and Ashtakavarga as fourfold; Vishaya as twofold; and also names Nakshatra and Amsaka. Verse 3 states that there are 32 types in total.

The English syntax does not provide a sufficiently unambiguous complete enumeration of all 32 variants. The Chapter 61 source map therefore admits only the fourfold Ashtakavarga branch that verses 13–15 specify; it does not invent the remaining categories or force their counts to sum to 32. Cataloguing the other Ayurdaya families requires a separate passage-level audit.

## Fourfold Ashtakavarga Daya taxonomy

Chapter 61, verse 2, describes Ashtakavarga as fourfold. Verses 13–15 supply the visible structure:

1. Place the Ashtakavarga in the zodiacal circle.
2. Perform Trikona and Ekadhipatya Shodhana.
3. Multiply by the stated Gunas.
4. Verse 14 distinguishes:
   - **Bhinna** (individual/planetary) Ashtakavarga values divided by 30;
   - **Samudaya** (combined) Ashtakavarga values divided by 27.
5. Verse 15 adds the corresponding **Karana** calculations alongside the Rekha calculations.

This gives four explicit arms:

| Variant | Aggregation | Value type | Divisor | Current status |
|---|---|---|---:|---|
| Bhinna Rekha Daya | Individual planetary AV | Rekha | 30 | Source-defined |
| Samudaya Rekha Daya | Combined AV | Rekha | 27 | Source-defined |
| Bhinna Karana Daya | Individual planetary AV | Karana | 30 | Partial; Karana construction unresolved |
| Samudaya Karana Daya | Combined AV | Karana | 27 | Partial; Karana construction unresolved |

The source says to multiply by Gunas, but the exact factor table and whether it is identical to the Rashi/Graha Gunakara tables in other Ashtakavarga traditions still need collation from the same recension. Do not import factors from Varahamihira's Bṛhat Jātaka or BPHS Ch.69 without verifying the dependency.

## Internal numerical discrepancy

Chapter 61, verse 3, says there are 32 kinds of lifespan determination. Verse 15 says the Daya types arising separately are 30. The fourfold Ashtakavarga classification is clear, but the arithmetic relationship between the 32 total and the 30 count in v.15 is not resolved by this passage. Preserve both statements; do not invent the missing two methods or assume a typographical error.

The word **Karana** is also not defined in verses 13–15. It may not be silently equated with Bindu/dot counts or another familiar Ashtakavarga quantity. The two Karana arms remain partial until an independent source witness defines how those values are constructed.

## Cross-witness check

A whole-document text search of the 97-chapter Santhanam PDF did not locate the exact English terms “Bhinna Ashtakavarga,” “Karanas,” “32 kinds,” or “Ashtakavargayurdaya.” This is a bounded negative finding about those searched terms in that PDF, not proof that every related concept is absent under other wording. The 97-chapter witness instead has its own Chapter 71 lifespan procedure and should remain separate.

## Relationship to other longevity candidates

Keep these methods separate:

- **This Chapter 61 witness:** Bhinna/Samudaya × Rekha/Karana Daya; divisors 30/27.
- **97-chapter BPHS Chapter 71:** Rekha-to-duration lifespan table, with the seven-graha default and its own source/translation variants.
- **Varahamihira Bṛhat Jātaka IX:** one of four Parashara-attributed Ashtakavargayurdaya variants transmitted in the Iyer translation; weighted BAV and a Saturn-specific lifespan formula.
- **BPHS Chapter 70:** age-year and transit distress indicators, not an interchangeable lifespan estimator.

The methods may share terms such as Ashtakavarga, Rekha and Shodhana, but their aggregation, divisors, source layers and temporal outputs differ.

## Implementation status

The source registry is in `tools/timing_tests/bphs_ch61_ashtakavarga_lifespan.py`; invented-data-free integrity tests are in `tests/test_bphs_ch61_ashtakavarga_lifespan.py`. The registry records the four arms and their divisors, while leaving the Karana construction and Gunakara mapping unresolved. No calculator, personal lifespan estimate, transit date or personal event score is implemented.

## Source

VedicReader, BPHS Chapter 61, *Uttara Ayurdayakathane*, especially verses 1–3 and 13–15: https://vedicreader.com/s/shl?s=45fb1a99283
