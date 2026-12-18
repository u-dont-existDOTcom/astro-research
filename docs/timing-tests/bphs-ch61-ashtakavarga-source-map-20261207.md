# BPHS Chapter 61 — Ashtakavarga Daya source map

**Task:** astro-research-timing-method-coverage-20261206  
**Status:** source-bounded Ashtakavarga procedure and output modes registered; no lifespan calculation or personal scoring.
## Edition and verse-numbering boundary

The chapter/verse locators in this map follow the specific VedicReader witness linked below. They are not assumed to match the numbering in other translations, editions or recensions. A verse-by-verse concordance to the Iyer and Santhanam witnesses has not yet been established. Any comparison across editions must be anchored by the Sanskrit incipit and surrounding verse sequence, not chapter number alone.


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
5. Construct the raw Karana table from the eight complementary marks, then repeat the same Trikona purification, Gunakara multiplication, Bhinna/30 and Samudaya/27 procedure with Karana values. The complement formula applies only to raw marks before purification.

| Output mode | Data | Aggregation | Divisor |
|---|---|---|---:|
| Bhinna Rekha | Sthana/Rekha line counts | Each planetary BAV separately | 30 |
| Samudaya Rekha | Sthana/Rekha line counts | Combined AV | 27 |
| Bhinna Karana | Bindu/Karana dot counts | Each planetary BAV separately | 30 |
| Samudaya Karana | Bindu/Karana dot counts | Combined AV | 27 |

## Karana is defined by the Ashtakavarga mark key

BPHS Chapter 66 v.69 defines Karana as the Bindu (dot) and Sthana as the Rekha (line); in Parashara nomenclature the dot is adverse and the line favourable. Verses 70–72 describe construction and placement of the marks. This terminology is not interchangeable with later regional/software conventions: C. S. Patel and C. A. Aiyar explicitly note that some South Indian authors reverse the names. The code therefore preserves the Parashara convention: `REKHA_HOUSES` are the benefic Sthana/Rekha positions (337 across the seven planetary BAVs), and `karana_count = 8 - rekha_count` derives the complementary adverse Karana/Bindu count from eight mutually exclusive contributor marks. This complement is for the raw table only; do not complement values after Trikona Shodhana. Chapter 61 v.15 says to repeat the preceding Daya procedure with Karanas.

## Gunakara dependency

Chapter 61 v.13 says to multiply by the Gunas but does not print the factor tables in that verse. Iyer's 1885 commentary on the Ashtakavarga Daya supplies the Rasi and Graha Gunakara tables:

- **Rasi Gunakara, Aries to Pisces:** 7, 10, 8, 4, 10, 5, 7, 8, 9, 5, 11, 12.
- **Graha Gunakara, Sun to Saturn:** 5, 5, 8, 5, 10, 7, 5.

The factors are stored with explicit Iyer-1885 commentary provenance in the source registry. They match the existing Sanskrit-source factor set in the generic BAV helper, but that shared numeric content is not used to erase provenance.

## The 30 count in verse 15

Chapter 61 vv.3 and 20 state 32 for the full seven-family Ayurdaya taxonomy. Verse 15 states 30 within the Ashtakavarga Daya discussion. These are different scopes, not a reason to change the overall count. The earlier `7×4+2=30` reconstruction is inadequate: it counts seven planetary Bhinna series across four procedures plus two Samudaya modes, but does not account for the explicit instruction to repeat the procedure with Karana or establish whether thirty applies per mark table or across both. A `30 per mark table / 60 total` interpretation is also possible but unproven. The thirty-kind enumeration remains unresolved; neither candidate is used as an implementation count.

## Cross-witness boundary

A bounded whole-document search of the 97-chapter Santhanam PDF did not find the exact English terms “Bhinna Ashtakavarga,” “Karanas,” “32 kinds,” or “Ashtakavargayurdaya.” This is a negative result only for those searched English strings, not proof that every related idea is absent under different wording. Its Chapter 71 lifespan procedure remains a separate source method.

## Implementation status

- Full taxonomy: `tools/timing_tests/bphs_ch61_ayurdaya_taxonomy.py`; tests: `tests/test_bphs_ch61_ayurdaya_taxonomy.py`.
- Ashtakavarga output/procedure registry and Gunakara/mark definitions: `tools/timing_tests/bphs_ch61_ashtakavarga_lifespan.py`; tests: `tests/test_bphs_ch61_ashtakavarga_lifespan.py`.
- No lifespan calculator, transit date, personal lifespan estimate or personal event score is implemented.

## Sources

1. VedicReader, BPHS Chapter 61, *Uttara Ayurdayakathane*, verses 1–23: https://vedicreader.com/s/shl?s=45fb1a99283
2. VedicPupil, BPHS Chapter 66, v.69 (Karana/Bindu versus Sthana/Rekha) and vv.70–72 (grid construction): https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-66/verse-69
3. C. S. Patel and C. A. Aiyar, *Ashtakavarga*, printed p.18 (PDF p.58), discussion of Parashara versus South Indian mark nomenclature.
4. Varāhamihira, *Bṛhat Jātaka*, trans. N. Chidambaram Iyer (1885), Chapter IX, printed pp.110–112: https://www.wilbourhall.org/pdfs/the_brihat_jataka_of_varaha_mihira.pdf
