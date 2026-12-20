# BPHS Chapter 46 — Dasha eligibility and timing-method source map

**Task:** astro-research-timing-method-coverage-20261206  
**Status:** source-bounded eligibility and sequence engines added for the explicit Ch.46 families; no personal chart or event scoring.

## Source boundary

Primary witness used here: VedicPupil, *Bṛhat Parāśara Horā Śāstra*, Chapter 46, verse-specific Sanskrit/translation pages. The parallel Divyachadhava English rendering is retained as a translation variant where it differs from the Sanskrit witness. These are not silently harmonized.

The Chapter 46 Dasha engines are separate from the Chapter 61 32-method Ayurdaya taxonomy. In particular, **Chakra Dasha** at vv.50–51 (ten years per sign) is not the same system as **Kalachakra Dasha** (the latter is treated in a separate chapter and is also one of the two Nakshatramsaka methods in the Chapter 61 taxonomy).

## Conditional eligibility rules

| Dasha | Source condition | Implementation status |
|---|---|---|
| Ashtottari | v.17: Rahu in a Kendra/Trikona from Lagna lord, excluding the Lagna itself; v.23 separately says day birth in Krishna Paksha or night birth in Shukla Paksha | Both are independent eligibility clauses; no silent conjunction |
| Shodashottari | v.24: Lagna in Moon's Hora in Krishna Paksha or Sun's Hora in Shukla Paksha | Source-defined |
| Dwadashottari | v.27: Lagna in Venus's Navamsa | Source-defined |
| Panchottari | v.29 Sanskrit: Cancer Lagna in Sun's Navamsa | Primary reading; alternative English rendering is preserved below |
| Shatabdika | v.32: Lagna is Vargottama | Source-defined |
| Chaturashiti-sama | vv.35–36: 10th lord in the 10th | Source-defined |
| Dwisaptati-sama | v.38 Sanskrit: Lagna lord in the 7th **or** 7th lord in Lagna | Separate from the alternate English rendering |
| Shasthihayani | v.40: Sun in Lagna | Source-defined |
| Shattrimshat-sama | vv.42–43: day birth in Sun Hora or night birth in Moon Hora | Source-defined |

### Translation and textual variants

- **Ashtottari v.23:** the VedicPupil Sanskrit explicitly names Ashtottari. Divyachadhava's English page places the verse under its Shodashottari heading/label. The registry preserves that as a translation-label sensitivity only; it does not replace the Sanskrit assignment or combine v.23 with Shodashottari v.24.
- **Panchottari v.29:** the Sanskrit witness says Cancer Lagna in the Sun's Navamsa. Divyachadhava's English rendering gives Cancer Dwadashamsa. Both are kept as separate arms.
- **Dwisaptati v.38:** the Sanskrit witness distinguishes the lords: Lagna lord in the 7th, or 7th lord in Lagna. Divyachadhava's English rendering instead says Lagna lord in Lagna or the 7th. These are not logically equivalent; both are retained separately.
- **Shatabdika v.33–34:** the two checked witnesses give 5, 5, 10, 10, 20, 20 and 30 years, totaling 100. No 103-year variant is admitted in this registry.
- **Shasthihayani vv.40–41:** the Sanskrit count pattern is 3,4,3,4,3,4,3,4 across 28 Nakshatra units, with lords Jupiter, Sun, Mars, Moon, Mercury, Venus, Saturn and Rahu. A parallel English table gives a different 27-star allocation. The code preserves both mappings separately; the 28-star Sanskrit sequence is primary.
- **Dwisaptati balance:** v.39 refers to a balance procedure analogous to Vimshottari, but the exact fractional balance arithmetic remains pending source collation.

## Sequence and arithmetic engines

| Module | Source procedure | What is implemented | Remaining limit |
|---|---|---|---|
| `bphs_ashtottari_dasha.py` | Ashtottari's 28 Nakshatra units beginning at Ardra, including Abhijit; 8 lords and 108 total years | Unit boundaries, lord/year groups, lunar-longitude lookup and birth balance | Validate the full 28-unit table against a second Sanskrit witness |
| `bphs_nakshatra_dasha.py` | Shodashottari, Dwadashottari, Panchottari, Chaturashiti, Dwisaptati, Shatabdika and Shattrimshat sequences | Inclusive Nakshatra counts, starting lord and ordered Mahadasha years | Dwisaptati fractional balance and any unspoken inclusive/exclusive conventions |
| `bphs_shasthihayani_dasha.py` | 60-year Shasthihayani cycle, 28-star Sanskrit grouping | Sanskrit 28-star mapping and alternate 27-star English table | Resolve table lineage and the missing/shifted star in the English table |
| `bphs_kaala_dasha.py` | Purna/Mugdha/Khanda/Sudha birth phases and Ghatika calculation, vv.45–49 | 20/10 Ghatika phase limits, 2/15 or 4/15 factors, nine-planet order | Convert actual birth time to local sunrise/sunset and elapsed Ghatikas |
| `bphs_chakra_dasha.py` | Day/night/Sandhya starting-sign rule and ten years per sign, vv.50–51 | Source start-sign alternatives and ten-year sequence | Direction is not explicit in these verses; forward/reverse are kept as separate sensitivity arms |
| `bphs_yogini_dasha.py` | Eight Yoginis, 36-year cycle, birth Nakshatra offset and balance, vv.195–200 | Sequence, starting Yogini, nominal years and remaining birth balance | Year-length convention is not fixed by the cited verses |

**Do not confuse the similarly named systems:**
- Chapter 46 **Chakra Dasha** (vv.50–51) is a 10-year-per-sign sequence.
- **Kalachakra Dasha** is a different system, not implemented in the above Chakra Dasha module.
- Chapter 46 **Shattrimshat-sama** is a 36-year Nakshatra Dasha with 1–8 year periods.
- Chapter 46 **Shasthihayani** is a separate 60-year Dasha with an eight-lord, 28-star mapping.
- **Yogini Dasha** (vv.195–200) is a separate eight-Yogini cycle; it is not counted as one of the Chapter 61 seven-family 32 Ayurdaya methods.

## Validation

The eligibility registry returns unknown when required chart inputs are missing; it does not turn missing data into ineligibility. Sanskrit and translation variants are separately named. Sequence tests use synthetic birth-star indexes and synthetic longitudes only; no personal birth data or event scores are included.

## Sources

- VedicPupil, BPHS Chapter 46, vv.17, 23–24, 27, 29, 32–43, 45–51, 195–200: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-46
- VedicPupil, BPHS Chapter 46, verse 23 (Ashtottari explicitly named in Sanskrit): https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-46/verse-23
- VedicPupil, BPHS Chapter 46, verse 29 (Panchottari Sanskrit reading): https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-46/verse-29
- VedicPupil, BPHS Chapter 46, verse 38 (Dwisaptati Sanskrit reading): https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-46/verse-38
- Parallel English rendering consulted for the v.23, v.29, v.38 and Shasthihayani table variants (Divyachadhava); canonical URL not yet verified for archival citation.

The [conditional comparison](conditional-periods-20261220.md) now binds the time balance of 46.39 through 46.16 and retains the alternate eligibility reading.

The [mansion balance follow-up](bphs-mansion-balances-20261220.md) documents the worked 28-mansion interpretation, missing Chitra in the competing list, and separate Hora tests.
