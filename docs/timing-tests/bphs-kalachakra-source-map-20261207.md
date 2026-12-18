# BPHS Kalachakra Dasha — source map and candidate specification

**Date:** 7 December 2026
**Status:** source-defined calculation candidate admitted for synthetic testing; personal event scoring not started.
**Scope:** BPHS Chapter 46 Kalachakra Dasha construction, Chapter 64 Antardasha construction and outcome testimony, and the separation of adjacent Dasha-result chapters.

## 1. Source identity and edition boundary

The principal Volume II witness used for the Chapter 64 tables is **Goud Subhakrishna**, not R. Santhanam. The PDFRoom catalogue title calls it a Santhanam translation, but the scan's own preface says R. Santhanam translated Volume I and was unavailable for Volume II; Goud Subhakrishna says he undertook the translation of the present volume. The inspected scan is 552 PDF pages, 11,872,488 bytes, SHA-256 `ad7172b615568eb812961c71cff352f354c5676b955bc34cfcfdcf431404cd45`. It contains both the Chapter 64 calculation/Amsa tables (printed pp. 799–823) and the 58-verse Chapter 64 outcome section (printed pp. 823–834). [Direct PDF scan](https://f.openpdfs.org/zk2AqYYy2PJ.pdf); [catalogue page, whose title is superseded by the scan's own preface](https://pdfroom.com/books/brihat-parashar-hora-shastram-translation-by-santhanam-vol-2/zk2AqYYy2PJ).

A separate Volume II scan attributed in its preface to Gouri Shankar Kapoor is also available. [Inspected catalogue/scan record](https://www.scribd.com/document/623154606/Jyotish-BPHS-Santhanam-Vol-2). It is retained as a separate English witness, not merged silently with the Goud Subhakrishna scan. The current Chapter 64 table crosswalk below is transcribed from the Goud scan itself.

Additional language witnesses:

- **ELS-64:** Sanskrit Devanagari, IAST, sandhi separation and English rendering for BPHS Chapter 64, verses 1–58. [Chapter 64](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-64/). This is a verse-by-verse language witness for the outcome statements.
- **VP-64:** VedicPupil's Sanskrit and English explanation for the 58-verse Kalachakra Antardasha family, labelled Chapter 64. Its own pages say the explanation is written from Sanskrit alone and may be wrong, so it is a secondary translation cross-check, not a decisive authority. [Chapter 64](https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-64/).
- **PR-65:** Pramāṇa's Sanskrit and machine-rendered English for the same 58-verse Kalachakra Antardasha family, but labelled Chapter 65. This is a chapter-numbering variant, not the same content as Goud Volume II Chapter 65. [Pramāṇa chapter 65](https://indike.org/pramana/in.astro.hora.yavana.brhatparasara.65).
- **VP-65:** VedicPupil's 32-verse/108-clause Kalachakra Navamsha Dasha presentation, also labelled Chapter 65, is a parallel witness for the Rasi-Dasha outcome layer. All twelve nine-sign runs align with the Goud Chapter 64 table cycles and Goud Chapter 65 groups when Amsa markers are parsed mid-verse. The v.65.6 marker is vṛṣasya (Taurus); the Mṛga/Capricorn marker is at v.65.26. The earlier heading discordance was a marker-transcription error. [VedicPupil Chapter 65](https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-65/).
  Notable translation-scope variants are retained for Ar-06 (women/wife), Ta-07 (wife's people/wife), Ge-07 (weapon assault/enemy assault), and Li-07 (woman/wife). The earlier Ge-02 eye-trouble discrepancy was a misassignment: the eye clause is Aquarius Amsa position 2 and agrees with Goud.

**Prior-work provenance caution:** the external Moira research packet labels a local file `BPHS-Santhanam-Vol-2.pdf`. Its source ledger reports extensive table/arithmetic checks, but its local file was not available for byte-for-byte comparison here. Do not inherit its translator label solely from that filename; if it refers to the 552-page scan above, the scan's own preface identifies Goud Subhakrishna.

## 2. Chapter 46: source-defined Dasha rows

BPHS 46.54–58 distinguishes Savya and Apsavya Kalachakras. The working source transcription partitions the 27 Nakshatras into four groups: S1/S2 (15 Savya Nakshatras in total) and A1/A2 (12 Apsavya Nakshatras in total). Each group has four pada-specific rows. The 16 rows below preserve ordered occurrences, including repeated signs.

| Row | Nine ordered sign occurrences | Total years |
|---|---|---:|
| S1/1 | Ar Ta Ge Cn Le Vi Li Sc Sg | 100 |
| S1/2 | Cp Aq Pi Sc Li Vi Cn Le Ge | 85 |
| S1/3 | Ta Ar Pi Aq Cp Sg Ar Ta Ge | 83 |
| S1/4 | Cn Le Vi Li Sc Sg Cp Aq Pi | 86 |
| S2/1 | Sc Li Vi Cn Le Ge Ta Ar Pi | 100 |
| S2/2 | Aq Cp Sg Ar Ta Ge Cn Le Vi | 85 |
| S2/3 | Li Sc Sg Cp Aq Pi Sc Li Vi | 83 |
| S2/4 | Cn Le Ge Ta Ar Pi Aq Cp Sg | 86 |
| A1/1 | Sg Cp Aq Pi Ar Ta Ge Le Cn | 86 |
| A1/2 | Vi Li Sc Pi Aq Cp Sg Sc Li | 83 |
| A1/3 | Vi Le Cn Ge Ta Ar Sg Cp Aq | 85 |
| A1/4 | Pi Ar Ta Ge Le Cn Vi Li Sc | 100 |
| A2/1 | Pi Aq Cp Sg Sc Li Vi Le Cn | 86 |
| A2/2 | Ge Ta Ar Sg Cp Aq Pi Ar Ta | 83 |
| A2/3 | Ge Le Cn Vi Li Sc Pi Aq Cp | 85 |
| A2/4 | Sg Sc Li Vi Le Cn Ge Ta Ar | 100 |

The sign-year weights are: Sun 5, Moon 21, Mars 7, Mercury 9, Jupiter 10, Venus 16 and Saturn 4. Applied by classical sign ruler, the sequence is Ar 7, Ta 16, Ge 9, Cn 21, Le 5, Vi 9, Li 16, Sc 7, Sg 10, Cp 4, Aq 4, Pi 10.

The group memberships and all row totals are encoded in `tools/timing_tests/bphs_kalachakra_source.py`. Four prose/table corrections are retained as source conflicts, not silently accepted: Rohini-1's last sign, Rohini-2's repeated/overlong prose, the Mrigashira-2 repeated prose segment, and the Krittika table's duplicated Capricorn/Aquarius cell. The source row is not deduplicated by sign or planetary ruler.
The 16 rows form eight exact reversal pairs in the transcription: S1/1↔A2/4, S1/2↔A2/3, S1/3↔A2/2, S1/4↔A2/1, S2/1↔A1/4, S2/2↔A1/3, S2/3↔A1/2 and S2/4↔A1/1. This is a structural check, not permission to merge the pairs: direction, Deha/Jeeva orientation and the Apasavya interpretation remain distinct.


## 3. Birth balance: three separate source methods

These are distinct candidates, not interchangeable numerical implementations:

1. **BPHS 46.90–91 — fixed 15-ghatika divisor.** The elapsed time in the birth pada is converted to a fraction of 15 ghatikas, then multiplied by the Amsa's total years.
2. **BPHS 46.92 — actual-quarter divisor.** The same elapsed time is divided by the actual duration of one quarter of the birth Nakshatra's Bhabhog, then multiplied by the Amsa total. The printed worked example gives a quarter of 14 ghatikas 52 palas 44 vipalas; dividing its stated Bhabhog (59 ghatikas 31 palas) by four gives 14:52:45. Preserve this one-vipala arithmetic discrepancy rather than changing the witness.
3. **BPHS 46.93 — longitude method.** The elapsed kalas within the occupied pada are multiplied by the Amsa total and divided by 200 kalas.

The 46.93 printed example uses Moon longitude 1 sign 4°50′ (34°50′), Krittika-3. There are 90 kalas elapsed within that pada; the relevant row total is 83 years; elapsed row time is 37.35 years. In the S1/3 row (Ta Ar Pi Aq Cp Sg Ar Ta Ge), 37 years are consumed by Ta+Ar+Pi+Aq and 0.35 years of Capricorn have elapsed. The birth balance is therefore 3.65 years in Capricorn. The source's rotated nine-MD window is Cp Sg Ar Ta Ge Ta Ar Pi Aq. This is a synthetic published example, not a participant record.

BPHS 46.87–89 supplies a separate **Navamsa-based Purna Ayu** output. Verse 46.87 computes the Navamsa sign from the count of past Nakshatras and the current pada; verse 46.89 assigns the age-level scales: Aries/Leo/Sagittarius 100, Taurus/Virgo/Capricorn 85, Gemini/Libra/Aquarius 83, and Cancer/Scorpio/Pisces 86 years. This is not the total of the nine-sign Dasha row.

The nine-sign row total is a different quantity: it is the sum of the nine ordered sign-period weights and is the multiplier used by 46.90–93 to calculate the birth balance. The Mrigasira-4 worked example makes the distinction explicit: the v.87 Navamsa is Scorpio, so the 46.89 Purna Ayu is 86 years; the birth is in Apsavya and its nine-sign row is A2/4 (Sagittarius, Scorpio, Libra, Virgo, Leo, Cancer, Gemini, Taurus, Aries), whose Dasha total is 100 years. The 46.90–91 example uses that 100-year Dasha total to calculate the balance. These two outputs coexist; they are not competing estimates of the same quantity. Krittika-3 yields Aquarius Purna Ayu 83 and an S1/3 Dasha-row total of 83, so the two values happen to coincide in that example.

The code keeps row elapsed time, current-MD elapsed time, current-MD remaining time and the nine-MD coverage as separate quantities. Exact-edge ownership is a half-open engineering convention; it is not claimed to be specified by the verse.

## 4. Deha, Jeeva and Gati

BPHS 46.94–95: in Savya, the first Amsa is Deha and the last is Jeeva; in Apsavya the order is reversed. The registry therefore records the row endpoints and the reference group. Do not infer Deha/Jeeva from a birth-clipped nine-period return list.

BPHS 46.96–100 names three movements: Mandooki (jump over one sign), Markati (backward to the previous sign) and Simhavlokan (movement to the fifth/ninth sign). The text gives named transition examples, including Virgo→Cancer, Leo→Gemini, Leo→Cancer, Pisces→Scorpio and Sagittarius→Aries. Do not classify every transition by a generic modular sign-distance rule; retain source/destination occurrence context and leave unlisted transitions unclassified.

Verses 101–111 attach different outcome statements to Savya and Apsavya Gati. They are a separate Dasha-transition layer, not Antardasha outcomes from Chapter 64. The [separate Gati calculator and witness registry](bphs-kalachakra-gati-20261209.md) now implements the named occurrence transitions and orientation-specific outcome clauses, with explicit birth/wrap sensitivities.

## 5. Chapter 64: Antardasha construction

The inspected Goud Subhakrishna Volume II Chapter 64 (printed pp. 799–823) supplies the Antardasha calculation example and twelve Savya Amsa tables. Comparing the first `Rasi` sequence in each table against the Chapter 46 rows gives the following complete table-template crosswalk:

| Chapter 64 Amsa table | Printed page | Chapter 46 Savya template | Nine ordered signs |
|---|---:|---|---|
| Aries | 799 | S1/1 | Ar Ta Ge Cn Le Vi Li Sc Sg |
| Taurus | 802 | S1/2 | Cp Aq Pi Sc Li Vi Cn Le Ge |
| Gemini | 804 | S1/3 | Ta Ar Pi Aq Cp Sg Ar Ta Ge |
| Cancer | 805 | S1/4 | Cn Le Vi Li Sc Sg Cp Aq Pi |
| Leo | 807 | S2/1 | Sc Li Vi Cn Le Ge Ta Ar Pi |
| Virgo | 809 | S2/2 | Aq Cp Sg Ar Ta Ge Cn Le Vi |
| Libra | 811 | S2/3 | Li Sc Sg Cp Aq Pi Sc Li Vi |
| Scorpio | 814 | S2/4 | Cn Le Ge Ta Ar Pi Aq Cp Sg |
| Sagittarius | 816 | S1/1 | Ar Ta Ge Cn Le Vi Li Sc Sg |
| Capricorn | 818 | S1/2 | Cp Aq Pi Sc Li Vi Cn Le Ge |
| Aquarius | 820 | S1/3 | Ta Ar Pi Aq Cp Sg Ar Ta Ge |
| Pisces | 822 | S1/4 | Cn Le Vi Li Sc Sg Cp Aq Pi |

Thus twelve Amsa headings reduce to eight distinct Savya nine-sign templates; Aries/Sagittarius, Taurus/Capricorn, Gemini/Aquarius and Cancer/Pisces repeat the same four templates. The prose note at printed p.825 (immediately before “Effects of Antardasas”) says the printed tables show the Savya Chakra and that the same manner applies to Apsavya; it is not Chapter 64 vv.56–58. Chapter 46 supplies the eight Apsavya rows, which are exact reversals of the eight Savya templates as recorded in ROW_REVERSAL_PAIRS. They remain separate orientations and are not silently merged.

The Amsa table label is not automatically interchangeable with the birth Navamsa used for Purna Ayu in 46.87–89. In particular, do not use the Scorpio Purna Ayu value of 86 to replace the 100-year A2/4 Dasha-row total in the Mrigasira-4 birth-balance example.

For a given parent Dasha, the nine AD sign occurrences follow the applicable nine-sign template beginning at the parent occurrence. The AD duration is proportional to the AD sign's source-year weight:

\[
AD_{i}=MD_{\mathrm{full}}	imesrac{w(AD_i)}{P_{\mathrm{Amsa}}}
\]

where `P_Amsa` is the unchanged total of that nine-sign Amsa row. It is not recomputed from a sign-deduplicated list. Examples checked against the tables include:

- Aries Amsa row: Aries MD / Aries AD = 7×7/100 = 49/100 years; Taurus MD / Taurus AD = 16×16/100 = 256/100 = 2.56 years.
- Taurus Amsa row: Capricorn MD / Capricorn AD = 4×4/85 = 16/85 years.

The full Antardasha axis must be constructed from the full parent MD start and then clipped at birth. Restarting the first AD at the birth instant changes the source schedule and is rejected. The synthetic implementation tests this explicitly.

The complete twelve-table to eight-Savya-template mapping is now transcribed from the Goud scan's page images and checked against the Chapter 46 row registry. The eight Apsavya birth rows map to the corresponding reversed Savya templates. This resolves the earlier sequence-template crosswalk task; the remaining source work is the full outcome-clause-to-exact-AD-occurrence mapping, not another table-sequence search.

**Printed table error:** the summary line at printed p.799 gives Scorpio's sign-year value as 17, although Chapter 46's sign-year rule gives Scorpio 7 and the same table states a 100-year total. Using 17 makes the row sum 110. The detailed Aries-Dasha table on printed p.800 and the Chapter 46 sign-year list support 7. The implementation therefore uses Scorpio 7 and records the p.799 `17` as a printed error, not as a separate method variant.

## 6. Chapter 64: outcome testimony — separate from period arithmetic

The Goud Subhakrishna Volume II witness itself contains the 58-verse Chapter 64 Antardasha family after its calculation tables. ELS-64, VP-64 and PR-65 provide Sanskrit/translation cross-checks. VedicPupil and EnjoyLearningSanskrit label this family Chapter 64; Pramāṇa labels the same 58-verse family Chapter 65. Do not confuse Pramāṇa Chapter 65 with Goud Volume II Chapter 65, which is a separate Rasi-Dasha-in-Amsa outcome layer. Verses 2–55 contain 54 numbered outcome verses; these yield 58 individual outcome clauses because verses 2, 3 and 6 contain multiple distinct lord/result clauses. Verses 56–58 are general interpretation instructions. These are source testimony, not validated predictions. The complete 58-clause occurrence map is in [the Chapter 64 Antardasha outcome map](bphs-ch64-antardasha-outcome-map-20261208.md).

| Verse | Amsa / subperiod lord | Source-stated theme | Coding caution |
|---|---|---|---|
| 6 | Taurus carry-forward / Gemini split (Sun / Venus) | Sun: ruler fear, father death, kin fear; Venus: wealth and clothing | Sun clause has no local Amsa marker; retain ELS Gemini alternative |
| 7 | Gemini / Mars | Fear of parents' death, fever, wounds, distant travel | **Fear of death**, not a claim that a parent dies |
| 8 | Gemini / Jupiter | Increase in intelligence and knowledge, prosperity, honor | Broad learning/recognition testimony |
| 9 | Gemini / Saturn | Foreign travel, disease, death, loss of wealth or relatives | Several alternatives are listed; do not treat all as certain outcomes |
| 28 | Libra / Mars | Distress to father, friend-enmity, head ailments, fever, poison/weapon/fire fear | Distress is not death |
| 30 | Libra / Saturn | Journeys, severe illness, loss of fields/property, enemy hindrance | Travel is not necessarily migration |
| 33 | Scorpio / Sun | Enemy disturbance, illness, wealth loss, fear concerning father, wild-animal fear | Fear concerning father, not father's death |
| 39 | Sagittarius / Sun | Loss of spouse's wealth, quarrels, ruler fear, long journeys | Journey is a stated theme; no destination or duration specified |
| 41 | Capricorn / Saturn | Anger from Brahmins/deities/rulers, loss of relatives, abandonment of native land | Preserve separately from verse 44 |
| 44 | Capricorn / Saturn | Loss of paternal relatives, fever/disease, fear from rulers/enemies | Second Saturn verse; do not collapse with v.41 |
| 55 | Pisces / Saturn | Wealth loss, mental distress, association with prostitutes, possible country abandonment | The source uses a possibility, not a certainty |

Verse 6 crosses the Taurus/Gemini boundary: the Sun result precedes the explicit Gemini marker for Venus. Pramana's translation and Goud's Gemini grouping support carrying the Sun clause forward from Taurus; EnjoyLearningSanskrit assigns both clauses to Gemini. The registry preserves the carry-forward as the primary table-aligned reading and the ELS assignment as an alternative.

The verse groupings are Aries v.2; Taurus vv.3–5 plus the Sun clause of v.6; Gemini the Venus clause of v.6 plus vv.7–10; Cancer vv.11–16; Leo vv.17–21; Virgo vv.22–26; Libra vv.27–31; Scorpio vv.32–36; Sagittarius vv.37–40; Capricorn vv.41–44; Aquarius vv.45–49; Pisces vv.50–55. Verse 6 therefore crosses an Amsa boundary; do not assign the whole verse to one group. The exact Sanskrit term and its grammatical relation must be retained in a structured clause record; do not flatten multiple Antardasha-lord/result clauses in one verse into one planet-only tag or one Amsa assignment.

**Translation conflicts requiring preservation:**

- Verse 25: ELS and VedicPupil preserve `bandhu` (kin/relative) in the Sanskrit reading; VedicPupil explicitly notes that `budha` (Mercury) is expected. Pramāṇa's chapter-numbering-variant witness reads `budha`, and Goud's English translation groups Mercury, Venus and Moon. Preserve both readings; do not silently emend.
- Verse 38: the Sanskrit form `bhārgavenducandrāṇām` is explained by VedicPupil as Venus and Moon, with the expected `induja` (Mercury) reading noted. Goud's English translation and Pramāṇa's rendering include Mercury. Preserve the literal and Mercury-inclusive readings as separate variants.
- Verses 41 and 44 both name Saturn in Capricorn's Amsa. The corresponding nine-sign sequence contains two Saturn-owned AD occurrences (Capricorn and Aquarius), but the verses do not identify which outcome belongs to which occurrence. Keep both candidate signs for both verses; do not assign them by order or event fit.
- Chapter 46 defines the Apsavya row orientation; the outcome instructions are Chapter 64 vv.56–58 (Pramana vv.65.56–65.58). Verse 56 applies the same outcome framework to reverse-sign cases; use the Apsavya row already defined by Chapter 46 and do not reverse it twice. Verse 57 is explanatory, not a computable chart input. Verse 58 states that a friend's Antardasha is favourable even if naturally malefic, while an enemy's is unfavourable even if naturally benefic. Goud explains friend/enemy relative to the parent Dasha lord; the friendship taxonomy and natural benefic/malefic classification remain unspecified. ELS's English translation fails to preserve the Sanskrit exception accurately; VedicPupil and Pramana preserve it.

### Separate Goud Chapter 65 layer: Rasi-Dasha outcomes in Amsa

Goud Subhakrishna Volume II Chapter 65 (printed pp. 835–841) gives the results of the Rasi-Dasha periods in twelve Amsa categories: nine ordered Rasi outcomes per Amsa, 108 slots in total. These are distinct from Chapter 64's 54 Antardasha outcome verses. The full source-located transcription and neutral domain coding are in [the Goud Chapter 65 Rasi-Dasha outcome map](bphs-ch65-rasi-dasha-outcomes-source-map-20261208.md). The chapter-numbering variant in Pramāṇa must not be confused with this Goud Chapter 65 layer.

Chapters 49 and other Dasha-result chapters remain separate. Do not combine them with Chapter 64 Antardasha outcomes or Goud Chapter 65 Rasi-Dasha-in-Amsa outcomes.

## 6A. Clause-level outcome registry and Apsavya rule provenance

The 54 numbered Antardasha outcome verses yield 58 outcome clauses: verse 2 has three distinct lord/result groups, verse 3 has two, and verse 6 has two. Each clause is separately linked to its Amsa, source-lord set, candidate AD sign occurrences and neutral outcome domains. Multiple planets grouped under one shared result remain one clause. See bphs-ch64-antardasha-outcome-map-20261208.md and tools/timing_tests/bphs_kalachakra_outcomes.json.

The VedicPupil Chapter 65 Navamsha Dasha witness has 32 numbered verses and 108 sign-specific outcome clauses. Its Amsa markers close nine-clause runs and may occur mid-verse. The marker coordinates and all 108 clause positions are stored separately; no whole verse is assigned mechanically to a single Amsa.

Apsavya source boundary: Chapter 46 supplies the Apsavya row orientation. The outcome instructions are Chapter 64 vv.56–58 in Goud, VedicPupil and ELS; Pramana numbers this same Antardasha family Chapter 65 vv.56–58. Verse 56 applies the same outcome framework to reverse-sign cases; use the Apsavya row already defined by Chapter 46 and do not reverse it twice. Verse 57 is explanatory, not a computable chart input. Verse 58 supplies two friendship/nature overrides. Goud’s separate English prose note on printed p.834 advises considering the benefic/malefic nature of Rasi lords; this is translator explanatory prose, not a Sanskrit verse. Its classification procedure and interaction with the two v.58 exceptions remain unspecified and are not computed.

## 7. Candidate status and validation boundary

The synthetic module implements the 16 row sequences, the 12 Chapter 64 Savya Amsa-table templates, their eight Savya/Apsavya reversal pairs, sign-year weights, the separate Navamsa-based Purna Ayu scale, longitude balance, the two time-fraction formulae, nine-MD windows and proportional Chapter 64 AD partitioning. The focused BPHS suite tests all 144 parent-MD/AD rotations across the 16 rows. Tests use only invented/published source examples. No personal birth record, event history, event coding, individual score or forecast output is present in this repository.

This establishes source-rule transcription and arithmetic integrity only. It does not establish predictive accuracy. The 58 Chapter 64 outcome clauses (from 54 numbered verses), 108 Goud Chapter 65 Rasi-Dasha clauses and 108 VedicPupil Chapter 65 Navamsha-Dasha clauses are indexed in separate source maps and a machine-readable registry. Before personal validation, the following must be frozen:

1. The Chapter 64 v.6 Sun Amsa alternative and the Capricorn-Amsa Sun result not stated in vv.41–44; do not infer missing or extra outcomes.
2. The exact Capricorn/Aquarius assignment, if any, for the two Saturn verses 41 and 44; the current source wording does not disambiguate them.
3. The v.25 `bandhu`/`budha` and v.38 `indu`/`induja` variants; preserve all witnesses rather than choosing by event fit.
4. The Chapter 64 v.56 same-result application to Apsavya and the two v.58 friendship/nature overrides; do not apply a second reversal or invent the undefined friendship/nature classifications.
5. The choice among the three birth-balance methods as separate candidates, not a post-hoc winner.
6. The exact ayanamsa, astronomical ephemeris and time-scale convention for any chart-derived Moon longitude; these are separate parameter choices, not part of the source Dasha rule.
7. The exact temporal resolution and event definitions before any outcome is examined.

## 8. Reusable implementation and tests

- `tools/timing_tests/bphs_kalachakra_source.py`
- `tests/test_bphs_kalachakra_source.py`
- `tools/timing_tests/bphs_kalachakra_outcomes.json`
- `tests/test_bphs_kalachakra_outcomes.py`
- [Chapter 64 Antardasha outcome map](bphs-ch64-antardasha-outcome-map-20261208.md)
- [Goud Chapter 65 Rasi-Dasha outcome map](bphs-ch65-rasi-dasha-outcomes-source-map-20261208.md)

The calculation tests verify all 27 Nakshatra memberships, 16 nine-sign rows, all 12 Chapter 64 Amsa-table templates, eight exact Savya/Apsavya reversal pairs, the separate 46.89 Purna Ayu scale, row totals, the published Krittika-3 and Mrigasira-4 examples, distinct fixed-15/actual-quarter balance formulas, all 144 parent-MD/AD rotations, proportional Chapter 64 AD durations and full-parent clipping before birth. The outcome-registry tests verify all 58 Chapter 64 outcome clauses across 54 numbered verses, all 108 Goud Chapter 65 Rasi-Dasha slots, all 108 VedicPupil Chapter 65 clause coordinates, twelve Amsa markers including five mid-verse boundaries, candidate sign occurrences, translation variants and unresolved table/outcome coverage differences.
