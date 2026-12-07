# BPHS Chapter 61 — Ashtakavarga Daya source map

**Task:** astro-research-timing-method-coverage-20261206  
**Status:** source-bounded Ashtakavarga procedure and output modes registered; no lifespan calculation or personal scoring.

## Recension and source boundary

This is the VedicReader Chapter 61 witness, *Uttara Ayurdayakathane*, verses 1–23. It is a separate chapter-numbering/edition witness from the 97-chapter VedicPupil/Santhanam source map, where the lifespan section is Chapter 71. Preserve the exact chapter and verse numbering of each witness.

The complete seven-family 32-method taxonomy is documented separately in [BPHS Chapter 61 — 32-method Ayurdaya taxonomy](bphs-ch61-ayurdaya-taxonomy-source-map-20261207.md). This document covers the Ashtakavarga branch only.

## Fourfold Ashtakavargayurdaya procedure

The fourfold family identified by Iyer's 1885 commentary is:
1. Standard process + Kritavriddhi;
2. Standard process + Akritavriddhi;
3. Prakramanugata process + Kritavriddhi;
4. Prakramanugata process + Akritavriddhi.

These four procedural variants are **not** the same as the four output/data modes below. Chapter 61 v.13–15 gives the latter; the commentary supplies the fourfold procedural classification.

## Chapter 61 vv.13–15: four output/data modes

The source sequence is:
1. Place the Ashtakavarga in the zodiacal circle.
2. Perform the stated Trikona purification.
3. Multiply by the Gunas.
4. For Rekha/Sthana values, calculate Bhinna (individual planetary AV) ÷30 and Samudaya (combined AV) ÷27.
5. Repeat the Daya procedure with Karana values.

| Output mode | Data | Aggregation | Divisor |
|---|---|---|---:|
| Bhinna Rekha | Sthana/Rekha line counts | Each planetary BAV separately | 30 |
| Samudaya Rekha | Sthana/Rekha line counts | Combined AV | 27 |
| Bhinna Karana | Bindu/Karana dot counts | Each planetary BAV separately | 30 |
| Samudaya Karana | Bindu/Karana dot counts | Combined AV | 27 |

## Karana is defined by the Ashtakavarga mark key

BPHS Chapter 66 v.72 defines Karana as the Bindu (dot/point) and Sthana as the Rekha (line); the dot is adverse and the line favourable. Each of the eight contributors places one of these two marks in a sign's Ashtakavarga. Therefore `karana_count = 8 - rekha_count` is a mechanical inference from the eight mutually exclusive marks, not a separate equation printed in v.72. Chapter 61 v.15 says to repeat the preceding Daya procedure with Karanas.

## Gunakara dependency

Chapter 61 v.13 says to multiply by the Gunas but does not print the factor tables in that verse. Iyer's 1885 commentary on the Ashtakavarga Daya supplies the Rasi and Graha Gunakara tables:

- **Rasi Gunakara, Aries to Pisces:** 7, 10, 8, 4, 10, 5, 7, 8, 9, 5, 11, 12.
- **Graha Gunakara, Sun to Saturn:** 5, 5, 8, 5, 10, 7, 5.

The factors are stored with explicit Iyer-1885 commentary provenance in the source registry. They match the existing Sanskrit-source factor set in the generic BAV helper, but that shared numeric content is not used to erase provenance.

## The 30 count in verse 15

Chapter 61 vv.3 and 20 state 32 for the full seven-family Ayurdaya taxonomy. Verse 15 states 30 within the Ashtakavarga Daya discussion. These are different scopes, not a reason to change the overall count. A plausible reconstruction is seven planetary Bhinna series × four procedures =28, plus two combined Samudaya output modes (Rekha and Karana) =30. This is explicitly provisional: v.15 does not write out this multiplication. See the full taxonomy document for the seven-family count and unresolved textual detail.

## Cross-witness boundary

A bounded whole-document search of the 97-chapter Santhanam PDF did not find the exact English terms “Bhinna Ashtakavarga,” “Karanas,” “32 kinds,” or “Ashtakavargayurdaya.” This is a negative result only for those searched English strings, not proof that every related idea is absent under different wording. Its Chapter 71 lifespan procedure remains a separate source method.

## Implementation status

- Full taxonomy: `tools/timing_tests/bphs_ch61_ayurdaya_taxonomy.py`; tests: `tests/test_bphs_ch61_ayurdaya_taxonomy.py`.
- Ashtakavarga output/procedure registry and Gunakara/mark definitions: `tools/timing_tests/bphs_ch61_ashtakavarga_lifespan.py`; tests: `tests/test_bphs_ch61_ashtakavarga_lifespan.py`.
- No lifespan calculator, transit date, personal lifespan estimate or personal event score is implemented.

## Sources

1. VedicReader, BPHS Chapter 61, *Uttara Ayurdayakathane*, verses 1–23: https://vedicreader.com/s/shl?s=45fb1a99283
2. VedicPupil, BPHS Chapter 66, verses 69–72, especially v.72 (Karana/Bindu versus Sthana/Rekha): https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-66/verse-72
3. Varāhamihira, *Bṛhat Jātaka*, trans. N. Chidambaram Iyer (1885), Chapter IX, printed pp.110–112: https://www.wilbourhall.org/pdfs/the_brihat_jataka_of_varaha_mihira.pdf
