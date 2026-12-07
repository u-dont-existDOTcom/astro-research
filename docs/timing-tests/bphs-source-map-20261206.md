# BPHS source map — additional timing methods

**Task:** astro-research-timing-method-coverage-20261206
**Status:** source-defined candidate families identified; synthetic calculation layers are being implemented. No personal event has been scored.

## Source witnesses and textual caution

The working source is the 97-chapter Brihat Parashara Hora Shastra recension represented by:

- VedicPupil's Sanskrit transcription with verse-by-verse English rendering. The site describes a manuscript-based text but does not identify a critical edition or manuscript stemma.
- A separate Santhanam English rendering in the Vedic-Astro PDF. It includes Dasha, Ashtakavarga, Sudarshana Chakra and age/longevity material, but has internal prose/table discrepancies.

The traditional attribution is retained as the title's attribution; this source review makes no claim about the historical authorship or date of every chapter. Sanskrit, translation prose, translation tables and software conventions are kept distinct. No interpretation is selected because it fits a personal chronology.

## 1. Alternative Dasha systems — BPHS chapter 46

The chapter treats Vimshottari as the general system, but describes other Dasha systems for specified birth configurations. The existing 90-method registry includes Vimshottari variants but none of these additional BPHS systems.

| System | Source-stated eligibility | Current implementation status |
|---|---|---|
| Ashtottari, v.17 | Rahu in a Kendra/Trikona from the Lagna lord, but not in Lagna itself | Implemented; Sanskrit and independent translations agree on this polarity |
| Ashtottari, v.23 | Day birth in Krishna Paksha or night birth in Shukla Paksha | Implemented as a separate eligibility clause; relation to v.17 is not explicit |
| Shodshottari, v.24 | Lagna in Moon Hora with Krishna Paksha, or Lagna in Sun Hora with Shukla Paksha | Implemented separately; verse 24 does not repeat a day/night condition |
| Dwadashottari | Lagna Navamsha is ruled by Venus | Synthetic eligibility screener |
| Panchottari | Cancer Lagna and Cancer Dvadashamsha | Synthetic eligibility screener |
| Shatabdika | Lagna Vargottama | Synthetic eligibility screener |
| Chaturashiti-sama | Tenth lord in the tenth house | Synthetic eligibility screener |
| Dwisaptati-sama | Lagna lord in Lagna or the seventh house | Synthetic eligibility screener |
| Shasthayani | Sun in Lagna | Synthetic eligibility screener |
| Shattrimshat-sama | Day birth with Lagna in Sun Hora, or night birth with Lagna in Moon Hora | Synthetic eligibility screener |
| Kaala Dasha | Birth's relation to sunrise/sunset Sandhya and elapsed Ghatikas | Pending exact civil/solar-time conversion |
| Chakra Dasha | Starting sign depends on day, night or Sandhya; each Rashi receives ten years | Pending exact starting-sign rule |
| Kala Chakra Dasha | Nakshatra-Pada Savya/Apsavya cycle, with Deha/Jiva and sign-period calculations | Pending full sequence and balance specification |

The same chapter names other systems attributed to other sages, including Chara, Sthira, Kendra, Karaka, Brahma, Manduka, Shula, Yogardha, Drig, Trikona, Rashi, Panchaswara, Yogini, Pinda, Naisargika, Ashtakavarga, Sandhya, Pachaka and Tara Dashas. This chapter does not fully specify all of them; each needs its own primary source and exact rule before admission.

**Eligibility rule:** determine applicability from the natal chart without consulting event dates. Run each eligible, source-specified Dasha as a separate candidate. Do not force ineligible systems onto a chart. Record each system's sequence, balance-at-birth calculation and year-length convention separately. The synthetic screener is in tools/timing_tests/bphs_dasha_eligibility.py; it returns unknown when required inputs are missing. It does not calculate Dasha sequences or score events.

## 2. Dasha-phase timing by Drekkana — BPHS chapter 47, verses 3–4

The text assigns a planet's Dasha results to the beginning, middle or end of the Dasha according to whether the planet occupies the first, middle or third Drekkana. For a retrograde planet, the sequence is reversed.

A Drekkana is one of three 10-degree divisions of a sign. The source does not give exact temporal boundaries for beginning, middle and end. Dividing a Dasha into three equal thirds is an executable operationalization, not a verbatim source rule. It must remain labelled as such and must not be tuned against personal events.

The phase rule can be tested as a modifier to each eligible Dasha system and separately from ordinary period-boundary indicators. Planet-specific event significations still need source mapping.

## 3. Sudarshana Chakra — BPHS chapter 74

This is a house-based timing system absent from the 90-method registry.

The source describes three twelve-house circles: one counted from Lagna, one from the Moon and one from the Sun. Signs occupying the same numbered house are judged together.

The applicability wording in verses 19–20 is more specific than the simplified rule sometimes used in software: verse 19 describes the Sun and Moon situated separately from Lagna; verse 20 says that when two or three occupy one house, judgement is made from Lagna. The common operational reading is to use the full three-circle comparison when Lagna, Sun and Moon are in distinct signs, but the verse-level wording must remain visible as the source rule.

Verses 21–23 describe Dashas of the twelve house lords in years and Antardashas beginning at the start of months. The available witnesses are not sufficiently clear about the exact subperiod arithmetic. In particular, the English rendering gives a 2.5-day duration in the lower layer; it should not be relabelled as a two-day Pratyantar or a twelve-Ghatika Vidasa without a Sanskrit/second-edition collation. The annual/monthly boundaries also need a frozen year and month convention.

**Status:** source candidate only. No Sudarshana period-index module has been implemented. The earlier handoff notes claiming that such a module existed were incorrect and are corrected in the private handoff.

## 4. Ashtakavarga-derived event timing — BPHS chapters 66–71

This is a family of source-defined calculations, not one universal Saturn rule. It includes natal BAV tables, two reductions, Pinda calculations, domain-specific target houses, and different transit or age-level consequences.

### 4.1 Natal BAV tables — chapter 66

Chapter 66 describes eight separate Ashtakavargas: seven planetary BAVs and a separate Lagna BAV. The standard Sarvashtakavarga total is the sum of the seven planetary BAVs, not the Lagna BAV.

The common seven-planet totals are Sun 48, Moon 49, Mars 39, Mercury 54, Jupiter 56, Venus 52 and Saturn 39, for 337. The separate Lagna BAV totals 49. There is one material table discrepancy: the Santhanam PDF's detailed Rekhaprada list for Jupiter omits Jupiter itself from the 1st and 4th houses, yielding a 54-point Jupiter BAV and a 335-point seven-planet total. The common 337 table includes those two entries. Both are retained as separate BAV-table variants; the source discrepancy is not silently resolved.

The synthetic implementation in tools/timing_tests/bphs_ashtakavarga.py calculates all eight rows from the chapter's contributor-house tables. It exposes the common_337 and santhanam_rekhaprad_54 Jupiter variants, calculates standard SAV from the seven planetary BAVs only, and keeps Lagna BAV separate. Tests use invented chart placements and verify the per-house Rekha vectors, per-BAV totals and each aggregate.

### 4.2 Trikona Shodhana — chapter 67

For each elemental trine:
- If any one of the three signs has zero Rekhas, no Trikona reduction is made.
- If all three nonzero counts are equal, all three are reduced to zero.
- Otherwise, subtract the smallest count from each of the three signs.

This matters for two-zero cases: the source says a zero in any member blocks reduction. One inspected MIT implementation instead zeroes a trine with two zero entries; that behavior is not used in the source-verse implementation here.

### 4.3 Ekadhipatya Shodhana — chapter 68

The reductions apply to the dual-lord sign pairs; Cancer and Leo are single-lord signs.

The source and modern software differ in a material case. When one sign is occupied and the empty sign has a larger count, the Sanskrit/translation verse reading says to subtract the smaller occupied-sign count from the empty sign. A common software implementation instead sets the empty sign equal to the occupied sign. Both are retained as separate variants.

A second boundary matters: verse 68.5 specifies that when both signs are unoccupied and their counts are equal, both are removed. It does not state what to do when both are unoccupied but unequal. The source-verse implementation therefore preserves that pair unchanged; the common-software variant separately applies the both-to-minimum convention. Do not silently attribute that convention to the Sanskrit verse.

When both signs are unoccupied and unequal, the common implementation sets both to the smaller count; the primary text is less explicit about this special case. That convention is labelled, not treated as a settled source fact. The definition of an occupied sign is also explicit input because lineages differ on whether nodes or other points count.

### 4.4 Pinda calculations — chapter 69

After the reductions, Rashi Pinda is calculated from reduced Rekhas multiplied by sign multipliers; Graha Pinda uses the reduced value in each occupied sign multiplied by the occupying planet's multiplier. Their sum is Yoga Pinda.

The multipliers have material source/translation variants:

| Variant | Sign multipliers | Planet multipliers |
|---|---|---|
| Sanskrit verse / VedicPupil | Aries 7, Taurus 10, Gemini 8, Cancer 4, Leo 10, Virgo 5, Libra 7, Scorpio 8, Sagittarius 9, Capricorn 5, Aquarius 11, Pisces 12 | Sun 5, Moon 5, Mars 8, Mercury 5, Jupiter 10, Venus 7, Saturn 5 |
| Santhanam English prose | Virgo and Capricorn 6; other sign values as in the text | Sun 6, Moon 6, Mars 3, Mercury 6, Jupiter 10, Venus 7, Saturn 6 |
| Santhanam parenthetical tables | Virgo 6, Capricorn 5; other sign values as in the table | Sun 5, Moon 5, Mars 8, Mercury 5, Jupiter 10, Venus 7, Saturn 5 |

The synthetic engine preserves all three arms. The Sanskrit verse is the primary candidate, not a claim that the translations have been definitively reconciled.

### 4.5 Event-domain mapping and transit rules — chapter 70

The chapter assigns natural domains to planets and then gives specific target houses:

| Planet | Target house from that planet | Main domain |
|---|---:|---|
| Sun | 9th | Father |
| Moon | 4th | Mother |
| Mars | 3rd | Siblings, courage and land |
| Mercury | 4th | Family, maternal uncles and friends |
| Jupiter | 5th | Learning, religion and children |
| Venus | 7th | Marriage, enjoyment, wealth and vehicles |
| Saturn | 8th | Longevity |

For several domains, the reduced Rekha count in the target house is multiplied by that planet's Yoga Pinda; division by 27 gives a Nakshatra and division by 12 gives a Rashi. Saturn's transit through the derived Nakshatra/Rashi or its trines is an adverse timing indicator in multiple clauses.

There are also distinct positive transit clauses. Mars, Mercury and Venus have rules involving their own BAV signs with more Rekhas; these must not be collapsed into the Saturn-transit rule. The chapter's domain clauses and Dasha conditions are separate gates and must be extracted verse by verse.

The father rule in verses 7–14 is the clearest example:
- Verses 7–9 use the Sun's BAV, the ninth sign from the Sun, its reduced Rekha count and the Sun's Yoga Pinda. The derived Nakshatra and its trines are linked to Saturn-transit distress.
- Verses 10–11 derive a Rashi target; Saturn's transit through that sign or its trines is linked to father-related distress. The text distinguishes severe outcomes in an inauspicious Dasha from lesser suffering in a favourable Dasha.
- Verses 13–14 add configurations involving Saturn in the ninth from Lagna or Moon with malefic association/aspect, and a Dasha condition involving the fourth lord from Lagna. The logical relationship among these clauses is not collapsed into an assumed conjunction.

Other domain rules must be implemented separately:
- Mother: fourth from Moon.
- Siblings: third from Mars; Mars's own transit through signs with more Rekhas is a separate positive clause.
- Family/maternal uncle/friends: fourth from Mercury.
- Children/learning/religion: fifth from Jupiter.
- Marriage/wealth/vehicles: seventh from Venus; Venus's own transit through signs with more Rekhas is a separate positive clause.
- Longevity: eighth from Saturn.

### 4.6 Electional and age-level rules — chapter 70

Verses 19–21 concern deliberately scheduled auspicious acts, not spontaneous life-turning points. They contrast signs with more Bindus/dots in the Sun or Moon Ashtakavarga (avoidance testimony) with signs having more Rekhas (favourable testimony). The earlier summary that described this as a zero-point rule was too narrow and is corrected here.

Verse 70.37 identifies the eighth sign from Saturn as the death/longevity sign. Verses 70.38–39 separately sum the *phala* from Lagna through Saturn and from Saturn through Lagna, assigning each total to an age-year for illness, enmity or health distress. Verse 70.40 uses the sum of both totals and adds a Dasha-arishta coincidence as a further gate for the strongest death statement. The Sanskrit says *phala*, but these verses do not identify a specific BAV (Saturn BAV, SAV, or another layer) or explicitly state raw versus reduced input. Keep the arithmetic and input layer unresolved rather than assuming a generic Saturn-BAV count.

### 4.7 Ashtakavarga lifespan estimate — chapter 71

Chapter 71 is especially relevant to lifespan research, but it is an age-level estimator, not an exact death-date or transit-window predictor. Verse 71.4 uses *sarva-kheta* (all grahas); it does not explicitly name Lagna. The source-default is therefore seven planetary BAVs. Although chapter 66 constructs a separate Lagna BAV, including it in the chapter 71 sum is a distinct sensitivity arm, not the default reading.

The Sanskrit-based VedicPupil rendering gives:
- 0 Rekhas: 2 days
- 1: 1.5 days
- 2: 1 day
- 3: half a day
- 4: 7.5 days
- 5: 2 years
- 6: 4 years
- 7: 6 years
- 8: 8 years

The Santhanam translation gives 1 Rekha as 1 day and 4 Rekhas as 7 days. These are separate frozen arms. The year-length convention for converting days into years is also explicit and must not be tuned. The chapter does not clearly state whether raw or reduced Ashtakavargas are intended; the synthetic engine therefore labels raw_bav and shodhita_bav inputs separately. It does not perform Shodhana itself. Lagna inclusion is an explicit optional sensitivity and is off by default.

### 4.8 Existing implementation scan

A bounded GitHub scan found two usable references:
- adarshj322/dashaflow, MIT-licensed, version 1.5.3, file src/dashaflow/ashtakavarga.py (retrieved commit f7be0f04e820b73230c6ca38b36271fa8ba7ff0c). It implements seven BAV tables, SAV, reductions and Pinda. Its BAV totals match the standard 337 aggregate, but its Trikona handling of two zero values and its one-occupied Ekadhipatya branch differ from the source-verse reading. Its tests check aggregate totals but do not settle the source variants.
- arunmax1-oss/Ashtakavarga-timeline, file vedic/ashtakavarga.py. Its BAV table matches the first implementation. No repository licence was found, so it is a reference only; no code was copied.

The new implementation is independently authored from the BPHS source tables and keeps the material variants explicit. It is in tools/timing_tests/bphs_ashtakavarga.py with invented-data tests in tests/test_bphs_ashtakavarga.py. It implements the common 337-point and Santhanam detailed Rekhaprada BAV variants, SAV, separate Lagna BAV, Trikona and Ekadhipatya variants, Pinda multiplier variants, target derivation and the Ch.71 lifespan conversion. The source-verse Ekadhipatya arm preserves unequal both-empty pairs; only the common-software arm applies both-to-minimum. The Ch.71 default sums seven grahas, with Lagna inclusion available only as an explicit sensitivity. It does not calculate planetary ephemerides, transit windows, qualitative house strength or personal event scores.

## 5. Fixed-age natal event rules — BPHS chapter 20

Chapter 20 contains natal combinations associated with particular ages for father-related events, including ages 1, 2, 3, 6, 7, 12, 16, 18, 19, 25, 26, 33, 35, 41, 44 and 50 across verses 13–25. The ages are tied to different natal configurations, and some verses continue the configuration from the preceding verse.

This is a separate candidate family from Dasha/transit timing: it predicts an age-year directly from natal conditions. It is potentially testable as separate source rules, not as one broad age list. Numeral and translation variants, including the corrupted age-44 reading and disagreement over verse 24, must be collated before admission.


### 1.2 Moon BAV contributor correction — 7 December 2026

The first pull-request CI run exposed a pre-existing Moon-BAV transcription error: the row totals did not match the detailed contributor list in Santhanam, Ch.66, verses 46–48 (PDF p.136). The source lists Jupiter and Mars in the 2nd; Moon and Venus in the 9th; all eight contributors in the 11th; and none in the 12th. The synthetic table had omitted Jupiter from the 2nd, substituted Mars for Moon in the 9th, and placed Jupiter in the 12th. The contributor table and an exact-set regression test now match the printed source. This is a source-table correction, not a change to any personal score.

### 1.1 Re-audit correction — 7 December 2026

The initial source map and screener had the Rahu polarity in BPHS 46.17 reversed and had assigned verse 46.23 to Shodshottari. The Sanskrit clause is *lagneśāt kendrakoṇasthe rāhau lagnaṃ vinā sthite*: Rahu is in a Kendra/Trikona from the Lagna lord, excluding the Lagna itself. VedicPupil's Sanskrit plus translation and the separate Santhanam English rendering agree. Verse 46.23 is a second Ashtottari clause (day birth in Krishna Paksha or night birth in Shukla Paksha); verse 46.24 is the Shodshottari Hora/Paksha clause. The source does not make explicit whether 46.17 and 46.23 are cumulative or alternative, so the screener reports them independently and does not combine them.

The same re-audit corrected two Ashtakavarga assumptions: unequal both-empty Ekadhipatya pairs are not reduced in the source-verse arm, and chapter 71's *sarva-kheta* wording does not explicitly include Lagna. The code and invented-data tests now reflect these source limits.

## 6. Source-review decision

The source-defined BPHS candidate library should include, subject to source freeze:
- eligible alternative Dasha systems;
- Drekkana phase timing;
- Sudarshana Chakra annual/monthly periods, with its subperiod arithmetic still unresolved;
- BAV/SAV and the separate Lagna BAV;
- Trikona and Ekadhipatya Shodhana variants;
- Pinda multiplier variants;
- domain-specific transit rules from chapter 70;
- electional rules;
- age-year distress rules and the chapter 71 lifespan estimator;
- chapter 20 fixed-age natal rules.

No new candidate has been scored against a personal chronology. The exact source, applicability, calculation conventions, event-domain mapping and timing windows must be frozen first. Broad discovery is permitted; a selection-adjusted p-value describes the full search under a null and does not disqualify a discovered method. For death-date research, keep the temporal resolution honest: chapter 71 estimates lifespan/age, chapters 20 and 70 give age-year indicators, and the chapter 70 transit rules give sign/Nakshatra windows. None of those is, by itself, an exact-day death-date predictor.

## Sources

- VedicPupil, BPHS chapter 20: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-20
- VedicPupil, BPHS chapter 46: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-46
- VedicPupil, BPHS chapter 47: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-47
- VedicPupil, BPHS chapter 66: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-66
- VedicPupil, BPHS chapter 67: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-67
- VedicPupil, BPHS chapter 68: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-68
- VedicPupil, BPHS chapter 69: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-69
- VedicPupil, BPHS chapter 70: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-70
- VedicPupil, BPHS chapter 71: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-71
- VedicPupil, BPHS chapter 74: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-74
- Separate English rendering: https://vedic-astro.s3.amazonaws.com/books/bhrihat_parasara_hora_shastra.pdf

These web transcriptions and translations are source witnesses, not a critical edition. A final implementation should retain the exact source witness and reading used for every variant.
