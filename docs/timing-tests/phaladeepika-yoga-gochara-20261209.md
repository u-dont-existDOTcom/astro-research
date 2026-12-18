# Phaladeepika: relationship, strength, yoga and Gochara rule layers

Date: 2026-12-09. Status: executable, source-indexed diagnostic layers on generic coordinates; **not** a completed historical corpus, personal forecast, or validated predictive model.

## Witnesses

- V. Subrahmanya Sastri (1950), Phaladeepika text and translation: [15.30](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621587.html), [Chapter 4](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621576.html), [Chapter 26](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621598.html). The web transcription warns of uncorrected OCR; do not resolve ambiguous cells by fitting outcomes.
- [Sanskrit Chapter 20](https://kundalivigyan.com/phaladeepika/20-dashapahar-phal) and [Chapter 26](https://kundalivigyan.com/phaladeepika/26-gochar-phal).
- [G. S. Kapoor printed edition](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf), printed pp. 12, 27, 49–50, 191–193, 246–251, 255–256. Page images inspected; distinguish commentary from verse. Kapoor's 20.45 cross-reference to chapter 25 verse 30 is a locator error; the five relations are at 15.30.

## Relationship and strength inputs

[Implementation](../../tools/timing_tests/phaladeepika_yoga.py).

- 15.30: exchange, co-occupation, mutual aspect, mutual angular placement, mutual trinal placement; preserve individual predicates and tri-state OR, not a weighted sum. Whole-sign angle policy versus nonconjunctive angle sensitivity. Under the declared classical seven-owner scheme a node cannot exchange ownership. No claim that other traditions reject node ownership.
- 4.9: seventh-only versus special full classical sign-aspect arm (Mars 4/8, Jupiter 5/9, Saturn 3/10); supplied mutual aspect facts also supported. Node outgoing aspects unresolved. Fractional and degree-orb aspects not implemented here.
- 4.22–23: minimum total strength in rupas: Sun 6.5, Moon 6, Mars 5, Mercury 7, Venus 5.5, Saturn 5. Jupiter 6.5 (Sastri/Sanskrit comparison, Jupiter like Sun) versus 8.5 (Kapoor printed); Sastri online OCR loses half-unit characters, so keep the documented source distinction, not a silent correction. Caller must specify rupa or virupa (60 per rupa). Meeting the threshold maps to the existing full-strength predicate; this is a modeling classification, not probability. The numerical 4.24 house-strength formula is lord strength + 1 rupa + directional and aspect strengths, not an invented strong/weak house cutoff.
- Kapoor note after 2.36: combustion longitudinal separation thresholds Moon 12°, Mars 17°, Mercury 14° direct/12° retrograde, Jupiter 11°, Venus 10° direct/8° retrograde, Saturn 15°. Inclusive equality is an explicit operational convention. Missing motion is unknown where the two thresholds disagree.
- 20.56–57: forward zodiac dignity arc from the deep exaltation and opposite deep debilitation degrees; actual direction of motion is not the arc. Exact extrema retained separately. D9 sign computed from the 108 equal sectors. Rasi (Sastri) versus D9 (Kapoor commentary) middling reading; worst and mixed-condition flags separate; late half of full period, not a rescaled postbirth remainder.

## Yoga and node conditions

- 20.39: same-sign versus supplied broader Rahu association, mixed flag; no fabricated terminal portion duration.
- 20.45–49: angular/trinal owner roles, relationship, strong angular lord, co-occupation versus any-relation reading, distinct additional trinal owner conditions, and separately labeled Kapoor dual-owner commentary. Verse 48 receives the explicit yogakaraka and related malefic AD facts. Verse 49 preserves Kapoor favourable even without relation versus Sastri favourable when related and neutral/no-harm otherwise.
- 20.50–51: separate natural benefic/malefic angular-lord flags, no forced ordering by benefic intensity. 20.52: node house and relevant lord relationship.
- 20.53: connected Sastri versus unconnected Kapoor. Unconnected requires absence of relationships throughout the chosen universe, not just one chosen partner. Seven classical versus all nine universe: with opposite nodes and angular relationships, the all-nine unconnected arm is structurally inactive. Kapoor additional auspicious-house note is eligibility only, not an automatic favourable node/AD forecast.
- 20.54: sequential diagnostic on the actual full-parent children, including earlier prebirth children: first qualifying Karaka AD, then later malefic AD. The Ojha qualification is recorded as unresolved, not a fully implemented alternative. Do not synthesize a fixed point or infer a total yoga strength.

## Chapter 26 Moon-relative sign transits

[Implementation](../../tools/timing_tests/phaladeepika_gochara.py).

- 26.2: all nine planets by 12 relative signs. Nodes use the same favourable houses as Sun. 26.3–8: 36 complete favourable-house-to-Vedha-house mappings for seven classical planets, with reciprocal Sun/Saturn and Moon/Mercury exceptions. All mappings tested against the complete Sastri table. Kapoor Mercury and Venus printed lists are incomplete; literal printed arm remains unresolved for those tables, rather than pairing unequal lists. Corrected complete arm has independent textual support. Seven classical versus all-nine blocker universe; node Vedha unmapped versus explicit Sun analogy. Missing non-exempt blocker positions stay unresolved. Blocking a favourable flag does not imply an adverse event.
- 26.9–24: 96 source-indexed topic positions for seven planets and Rahu. Selective, non-medical thematic tags, not full outcome transcriptions. Empty row is no admitted topic, not a claim of nothing occurring. Ketu detailed outcomes unmapped versus explicit Kapoor commentary analogy. Do not translate child-related statements into specific birth/death predictions.
- 26.25 (Kapoor misprinted number before 26): phase within the spatial sign, first third Sun/Mars, second Jupiter/Venus, third Moon/Saturn, full sign Mercury/Rahu; Ketu separate unmapped/analogy policy. Not reversed for retrograde motion. Whole-sign comparator retained.
- 26.30–32: keep cancellation, full favourable and aggravated adverse dignity/aspect flags independent. No imposed precedence or probability.
- 26.42–44: 27-star Latta coordinate mapping for eight named planets, inclusive directed counting; Sun/Mula to Krittika and Venus/Shravana to Jyeshtha worked examples. Rahu reverse ninth (Sastri/Sanskrit) versus eighth (Kapoor printed); Ketu not supplied. Retain coordinate hit count only, not individual risk.
- 26.2 table also supplies the missing base Moon-relative favourable-transit fact for the existing Sripati 20.60 diagnostic. This is an explicit cross-chapter composition; do not invert a Vedha-blocked or phase-gated favourable state into an adverse event. 20.36/61 remain correlated repeated predicates.

## Verification and scope

17 new focused invented-coordinate tests, including all classical Vedha pairs and blockers, exemptions, missing input, all sign-pair and D9-boundary checks, explicit witness/policy selection, and source example coordinates. Real-astronomy integration smoke used only artificial J2000 epoch 2000-01-01 12:00 UTC at 0° latitude/longitude, Moira 7.0.0 release, Lahiri/Raman, mean nodes. 90 daily point samples per frame, seven classical planets, Janma/full-first-period 360-day-year convention for the Sripati bridge. Natural friendship, unknown motion/strength where unavailable; not a historical fit experiment.

| Frame | Planet-day points | Base favourable | After Vedha | After Vedha and thirds | Sripati 20.60 bridge assertions |
|---|---:|---:|---:|---:|---:|
| Lahiri | 630 | 312 | 211 | 77 | 90 |
| Raman | 630 | 314 | 214 | 85 | 90 |
| Total | 1260 | 626 | 425 | 162 | 180 |

These are point-sample counts of a traditional condition, not continuous exposure, empirical probabilities, or accuracy. Both Latta witnesses had 22 coordinate hits in Lahiri and 21 in Raman over these samples; equality here does not establish equivalent rules.

Live Moira Shadbala computation on the artificial chart failed with OrbitalGravityModelError: backend VSOP87+DE441 is not an admitted DE440/DE441 orbital-gravity identity. No compatible planetary BSP found in the inspected Moira checkout or release package. Do not relabel the backend. Source strength classifier and supplied-fact path tested; full astronomical strength calculation not verified. House strength categorical policy, additional aspects, motion and exact crossing reconstruction remain separate open dependencies.

Next: implement the remaining 26.26–28 Saptashalaka geometry and 35–40 Anga Graha coordinates from verified diagrams/tables, then 26.41 Ashtakavarga thresholds and 26.48 Sarvatobhadra coordinate dependencies; keep unresolved source and exact crossing choices explicit. Freeze a bounded integrated candidate before any event comparison. This pass neither retries earlier blocked operations nor performs personal event scoring.
