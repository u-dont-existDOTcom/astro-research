# BPHS Kalachakra Dasha — source map and candidate specification

**Date:** 7 December 2026
**Status:** source-defined calculation candidate admitted for synthetic testing; personal event scoring not started.
**Scope:** BPHS Chapter 46 Kalachakra Dasha construction, Chapter 64 Antardasha construction and outcome testimony, and the separation of adjacent Dasha-result chapters.

## 1. Source identity and edition boundary

The online source labelled *Jyotish BPHS Santhanam Vol. 2* is not safely attributable to R. Santhanam by its filename. The Volume II preface in the inspected Scribd scan identifies Gouri Shankar Kapoor as the translator of that volume and says Santhanam translated Volume I. A separate scan of a similarly named Volume II identifies Goud Subhakrishna as its translator. These are separate English witnesses until their text and edition lineages are collated; neither should be relabelled Santhanam merely from a filename.

The source witnesses used here are:

- **GK-V2:** Gouri Shankar Kapoor, Volume II scan, BPHS Chapter 46 (printed pp. 505–544 in this scan) and Chapter 64 (printed pp. 799 onward). Its Chapter 64 presentation contains the Antardasha calculation method and Amsa tables. [Inspected scan](https://www.scribd.com/document/623154606/Jyotish-BPHS-Santhanam-Vol-2); its preface identifies the Volume II translator. This is the current table/sequence witness.
- **GS-V2:** a separate Volume II scan whose preface identifies Goud Subhakrishna. Its Chapter 64 presentation contains the 58 outcome verses. [Direct PDF scan](https://vedic-astro.s3.amazonaws.com/brihat_parasara_hora_shastra.pdf); [catalogue/preface record](https://pdfroom.com/books/brihat-parashar-hora-shastram-translation-by-santhanam-vol-2/zk2AqYYy2PJ). The scan title/filename is not accepted as translator evidence. This is a separate outcome witness, not silently merged with GK-V2's tables.
- **ELS-64:** Sanskrit Devanagari, IAST, sandhi separation and English rendering for BPHS Chapter 64, verses 1–58. [Chapter 64](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-64/). This is the main working verse-by-verse language witness for the outcome statements.
- **VP-64:** VedicPupil's Sanskrit and English explanation for BPHS Chapter 64. Its own pages say the explanation is written from Sanskrit alone and may be wrong, so it is a secondary translation cross-check, not a decisive authority. [Chapter 64](https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-64/).

The same Chapter 64 label therefore points to different presentations in the two Volume II scans: GK-V2 supplies the Antardasha calculation/tables, while GS-V2 supplies the outcome verses. ELS-64 and VP-64 corroborate the latter verse family. Treat this as an edition/recension concordance problem; do not assume the tables and outcome verses have already been proven to belong to one identical textual witness.

**Provenance correction:** the external Moira research packet calls a local file `BPHS-Santhanam-Vol-2.pdf`. Its exact local title page/preface was not available in this worktree, so that filename is not enough to establish its translator. We do not import its attribution as fact. The row arithmetic below is independently tested against the published BPHS examples and the inspected Volume II tables.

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

BPHS 46.87 separately gives a Navamsa calculation: divide the number of past Nakshatras by three, multiply the remainder by four, then add the current pada. This gives Scorpio for Mrigasira-4 and Aquarius for Krittika-3. Do not silently use this result to select the row total. In the 46.90–91 worked Mrigasira-4 example the text uses a 100-year Apsavya row (Deha Aries/Jeeva Sagittarius), while 46.89's 86-year total is assigned to Cancer/Scorpio/Pisces Amsa signs. Krittika-3's Aquarius Navamsa and 83-year row happen to agree with the Gemini/Libra/Aquarius 83-year trine group. The relation among the v.87 Navamsa, the v.89 Amsa-year group and the row selected by v.60–81 needs explicit source collation; the implementation records both the v.87 Navamsa sign and the row total without deriving one from the other.

The code keeps row elapsed time, current-MD elapsed time, current-MD remaining time and the nine-MD coverage as separate quantities. Exact-edge ownership is a half-open engineering convention; it is not claimed to be specified by the verse.

## 4. Deha, Jeeva and Gati

BPHS 46.94–95: in Savya, the first Amsa is Deha and the last is Jeeva; in Apsavya the order is reversed. The registry therefore records the row endpoints and the reference group. Do not infer Deha/Jeeva from a birth-clipped nine-period return list.

BPHS 46.96–100 names three movements: Mandooki (jump over one sign), Markati (backward to the previous sign) and Simhavlokan (movement to the fifth/ninth sign). The text gives named transition examples, including Virgo→Cancer, Leo→Gemini, Leo→Cancer, Pisces→Scorpio and Sagittarius→Aries. Do not classify every transition by a generic modular sign-distance rule; retain source/destination occurrence context and leave unlisted transitions unclassified.

Verses 101–111 attach different outcome statements to Savya and Apsavya Gati. They are a separate Dasha-transition layer, not Antardasha outcomes from Chapter 64.

## 5. Chapter 64: Antardasha construction

The inspected Volume II Chapter 64 supplies an example and Amsa tables for Antardashas in Kalachakra Dasha. For a given parent Dasha, the nine AD sign occurrences follow the applicable source Amsa row beginning at the parent occurrence. The AD duration is proportional to the AD sign's source-year weight:

\[
AD_{i}=MD_{\mathrm{full}}	imesrac{w(AD_i)}{P_{\mathrm{Amsa}}}
\]

where `P_Amsa` is the unchanged total of that nine-sign Amsa row. It is not recomputed from a sign-deduplicated list. Examples checked against the tables include:

- Aries Amsa row: Aries MD / Aries AD = 7×7/100 = 49/100 years; Taurus MD / Taurus AD = 16×16/100 = 256/100 = 2.56 years.
- Taurus Amsa row: Capricorn MD / Capricorn AD = 4×4/85 = 16/85 years.

The full Antardasha axis must be constructed from the full parent MD start and then clipped at birth. Restarting the first AD at the birth instant changes the source schedule and is rejected. The synthetic implementation tests this explicitly.

The first four Chapter 64 Amsa-table sequences checked against the Chapter 46 row transcription are Aries (100), Taurus (85), Gemini (83) and Cancer (86). The full crosswalk of all 12 Amsa tables against all 16 Chapter 46 group/pada rows has not been completed. Some later table OCR and prose readings need page-image/source-variant collation. No claim is made that the entire 12-to-16 mapping is settled.

## 6. Chapter 64: outcome testimony — separate from period arithmetic

GS-V2, ELS-64 and VP-64 preserve a 58-verse Chapter 64 outcome family. Verses 2–55 give Amsa-specific Antardasha outcome statements; 56–58 give general instructions. GK-V2's Chapter 64 table presentation is treated separately until the edition/recension concordance is established. These are source testimony, not validated predictions. The following event-relevant examples preserve the Sanskrit's level of certainty:

| Verse | Amsa / subperiod lord | Source-stated theme | Coding caution |
|---|---|---|---|
| 6 | Gemini / Sun | Fear from ruler, father's death, fear from relatives | Explicit death wording; keep separate from later fear/distress clauses |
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

The verse groupings are Aries 2; Taurus 3–5; Gemini 6–10; Cancer 11–16; Leo 17–21; Virgo 22–26; Libra 27–31; Scorpio 32–36; Sagittarius 37–40; Capricorn 41–44; Aquarius 45–49; Pisces 50–55. The exact Sanskrit term and its grammatical relation must be retained in a structured rule record; do not flatten every statement to a planet-only tag if the source distinguishes repeated sign occurrences.

**Translation conflicts requiring preservation:**

- Verse 25 uses `bandhu` in the Sanskrit witness; ELS renders relatives, while other English explanations have treated it as Mercury (`budha`). Do not silently replace the Sanskrit word.
- Verse 38's `bhārgavenducandrāṇām` is rendered by ELS as Venus and Moon; other explanations may split the compound differently. Keep the translation alternatives until the compound is resolved.
- Verses 41 and 44 both name Saturn in Capricorn but give different outcomes. They may correspond to separate Saturn-owned AD sign occurrences; their exact occurrence mapping must be checked against the relevant Amsa table.
- Verse 56 extends the results to reverse-order (Apsavya) signs. Verse 58 is a separate friendship/enmity modifier. The Sanskrit supports a friend's Antardasha being favorable even for a malefic, and an enemy's being unfavorable even for a benefic. ELS's English rendering does not clearly preserve both exceptions; VP-64 does. The Sanskrit, not the weaker paraphrase, governs the unresolved translation comparison.

Chapters 49 and 65 provide separate Rasi/Amsha Dasha-result material in the inspected Volume II witness. They are not the Chapter 64 Antardasha outcome layer and must not be mixed into it.

## 7. Candidate status and validation boundary

The new synthetic module implements the 16 row sequences, sign-year weights, longitude balance, the two time-fraction formulae, nine-MD windows and Chapter 64 proportional AD partitioning. Tests use only invented/published source examples. No personal birth record, event history, event coding, individual score or forecast output is present in this repository.

This establishes source-rule transcription and arithmetic integrity only. It does not establish predictive accuracy. Before personal validation, the following must be frozen:

1. The exact edition/translation identity of each Volume II witness; filenames are insufficient.
2. The full 12 Amsa-table to 16 row crosswalk and all table/prose conflicts.
3. The complete 54-verse outcome registry, including the AD sign occurrence associated with each verse and the Sanskrit/translation alternatives.
4. The choice among the three birth-balance methods as separate candidates, not a post-hoc winner.
5. The exact ayanamsa, astronomical ephemeris and time-scale convention for any chart-derived Moon longitude; these are separate parameter choices, not part of the source Dasha rule.
6. The exact temporal resolution and event definitions before any outcome is examined.

## 8. Reusable implementation and tests

- `tools/timing_tests/bphs_kalachakra_source.py`
- `tests/test_bphs_kalachakra_source.py`

The tests verify all 27 Nakshatra memberships, 16 nine-sign rows, row totals, the BPHS 46.93 Krittika-3 example, distinct fixed-15/actual-quarter balance formulas, proportional Chapter 64 AD durations and full-parent clipping before birth.
