# Phaladeepika star-grid and contributor-specific Ashtakavarga transit diagnostics

Status: bounded generic implementation, not full predictive doctrine. No person-level data, risk estimates or fit results. This pass extends the prior [Gochara layer](phaladeepika-yoga-gochara-20261209.md) without changing its rules.

## Source and implementation boundary

Sources inspected:
- V. Subrahmanya Sastri (1950), [Chapter 26](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621598.html), especially 26–28, 35–41 and 48 plus separately attributed supplement. Printed pp. 296–304; Horaratna supplement pp. 306–317 and the [actual diagram on printed p.310, scan page 345](https://www.wisdomlib.org/uploads/ocr/essays/phaladeepika/phaladeepika-2nd-ed-1950-by-v-subrahmanya-sastri-text/345.jpg). Sanskrit comparison: [26](https://kundalivigyan.com/phaladeepika/26-gochar-phal).
- G. S. Kapoor edition, [Phaladeepika PDF](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf): inspected printed p.252 diagram and pp.254–255 body partitions; pp.256–261 supplementary SBC discussion; pp.220–229 Ashtakavarga. The English printed table is not silently corrected from other witnesses.
- Sastri [Chapter 23](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621595.html), vv.3–12, 16–20, and [Chapter 24](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621596.html), v.37. [Printed p.262 scan](https://www.wisdomlib.org/uploads/ocr/essays/phaladeepika/phaladeepika-2nd-ed-1950-by-v-subrahmanya-sastri-text/299.jpg) establishes the repeated fear entry in Sastri 23.11, rather than relying on OCR.
- P. V. R. Narasimha Rao, [Vedic Astrology: An Integrated Approach](https://lakshminarayanlenasia.com/articles/vedic-astrology-an-integrated-approach2.pdf), pp.316–317 (PDF pp.323–324): supplementary 9x9 geometry and worked Punarvasu example. Not a second primary Phaladeepika witness.

### Saptashalaka and Anga Graha

[Star-grid code](../../tools/timing_tests/phaladeepika_star_grids.py) transcribes all 14 paired endpoints of the printed Saptashalaka diagram. Both 27-star and 28-star inclusive counting of the seven natal-relative target ordinals (1/3/5/7/10/19/23) are kept as explicit alternatives because the chart includes Abhijit but the exact count convention needs further lineage verification. Direct occupancy, paired-line contact and their union are separately declared. Longitude-to-Abhijit membership is not fixed by the diagram: retain Rao's last-quarter-of-Uttara-Ashadha convention (276°40′ to 280°) and the existing Ashtottari convention (through 280°53′20″). No inclusive/half-open ambiguity at the endpoints is silently hidden: implemented cells are half-open.

The coordinate layer admits only limited selected themes: Sun's tenth and nineteenth star line contact (wealth loss and fear/distress, 26.26), and business failure when a supplied benefic occupies/obstructs the seven target coordinates under the selected policy (26.28). No realized event follows automatically from a fear statement. Unresolved nature is not benefic. Health and individual mortality assertions are not coded in this layer.

Anga Graha uses the distinct inclusive 27-star cycle, not the Abhijit grid. Five segment templates:
- Sun: 1/4/4/4/6/4/2/2.
- Moon: 2/4/2/2/5/3/6/3.
- Mars: 2/6/3/4/2/4/4/2.
- Mercury/Jupiter/Venus: 3/3/6/5/2/8.
- Saturn/Rahu/Ketu: 1/4/3/3/4/5/3/2/2.

All templates have 27 positions. Both Mars face segments are preserved; their different ordinals must not collapse into one lookup. 26.38's hand segment (ordinals 7–12) maps to success in Kapoor, but an adverse outcome in the Sastri/Sanskrit reading. Retain separate topic arms (the Sastri arm is a local spot comparison, not a complete independent translation of the entire work). Sun hand laterality follows the printed English diagram with uncertainty noted. Empty topic rows still preserve their coordinates; no invented outcome.

### Sarvatobhadra

26.48 points to SBC rather than defining its full construction. The Horaratna supplement and the separate Rao comparator provide a bounded 81-cell grid: 28 stars, 20 consonant slots, 16 vowels, 12 signs, five tithi/weekday cells. Three plain geometric inward rays per star, distinct from Saptashalaka's single paired line. All front ray endpoints reproduce the 14 pair map. Rao's Punarvasu example verifies Mula, Purva Bhadrapada and Uttara Phalguni as the three star endpoints. The supplement has a prose exclusion of side-ray tithi targets but gives examples with these cells included; both geometry and exclusion arms retained. Nine natal-relative named target stars from the supplement use the 28-star count.

Motion-selective Horaratna versus Rao-style all-three-ray variants are explicit. Left/right is relative to looking inward; a declared geometric interpretation. Unknown speed category leaves affected motion-selected contacts unresolved. The grid uses positional IDs for consonants until the script/equivalence table is fully checked. Name-letter mappings, expanded paired vowels/consonants, corner-specific overrides, exact speed thresholds, other targets' semantic predicates, full beneficial/adverse interpretation, and exact transit ingress timing remain incomplete. No claim of complete SBC.

## Raw Ashtakavarga and Kaksha

[Raw contributor engine](../../tools/timing_tests/phaladeepika_ashtakavarga.py). Reuse the prior classical BAV tables and preserve eight contributor identities per target sign, not just a count. For these witnesses favourable Bindu and BPHS-engine Rekha denote the same computational polarity.

Three complete 337-point tables:
- Parashara: unchanged prior complete table.
- Varahamihira: unchanged prior complete table.
- Phaladeepika 23.3–9 Sastri: versus Parashara, Moon-from-Moon omits 9; Moon-from-Mars includes 9; Venus-from-Mars has 5 instead of 4. Versus Varahamihira, Moon-from-Jupiter is the distinguishing row (Sastri explicitly notes the Varahamihira alternative).

A fourth explicitly hybrid *Kapoor spot sensitivity* changes only four same-cardinality rows from the Sastri baseline: Mars-from-Jupiter has 8 in place of 10; Mercury-from-Mercury has 7 in place of 9; Jupiter-from-Jupiter has (1,2,4,5,6,9,10,11) instead of (1,2,3,4,7,8,10,11); Venus-from-Mars has 4 instead of 5. These are recorded printed differences, not a complete independently supported fourth classical table. Other Kapoor lists are incomplete or internally inconsistent (e.g. Sun-from-Mercury, Moon-from-Mercury and Venus-from-Lagna). Do not manufacture missing positions. The spot hybrid keeps the remaining rows from Sastri and is sensitivity-only.

Seven planet totals (Sun through Saturn in classical weekday order) 48/49/39/54/56/52/39, aggregate 337 for each arm. No independent Lagna target or node BAV in this family. Exact contributor parity tested against the two prior BPHS-derived count engines over 12 rotations of an invented asymmetric chart.

23.16–19: each sign divided into eight spatial 3°45′ sections, in Saturn/Jupiter/Mars/Sun/Venus/Mercury/Moon/Lagna order. The point-specific flag checks whether the current section's ruler contributed a favourable point to the raw target's sign. At most eight such contributors; across a complete sign all eight section flags sum to the count. Use exact rational degree boundaries; no claim of exact time boundaries from daily samples. Do not use reduced BAVs for this contributor lookup.

Threshold readings:
- 23.10 preponderance: BAV >4 favourable, <4 adverse, equal unresolved as a majority threshold.
- 23.11 Sastri printed sequence: 1–4 adverse, 5–8 favourable in coarse topic direction; Kapoor printed 1–3 adverse, 4–7 favourable, 8 omitted. Both explicitly coded; zero is uncoded in the point-level reading, not a medical or lifespan estimate. These broad directional interpretations are not the full point-specific event table.
- 23.20 SAV >28/<28, equality unresolved. 24.37 Sastri English inclusive >=30 and 25–29 middle, versus a strict Sanskrit reading >30 and >25 middle, leaving equality at 25 unresolved.
- 26.41 says that more favourable points can yield favourable results even in ordinarily adverse signs. Own raw BAV versus combined raw SAV and numerical threshold policies are declared separate arms; the verse alone does not settle all those choices. Report this independently; an absent favourable flag is not automatically an actual harm. Do not force net outcome polarity across layers.

## Executed diagnostics

14 focused synthetic tests include 28 grid endpoint checks, exact Abhijit and all 27 regular boundaries, all 9x27x27 Anga rotations, source topic disagreement, ray examples, motion/unknown handling, source thresholds, raw-point identity and 96 exact Kaksha boundaries per target/table. All invented inputs.

Live smoke: Moira 7.0.0, artificial J2000 UTC and 0°/0° reference coordinates, Lahiri and Raman, mean nodes, 90 daily points per frame for seven classical planets (630 per frame; 1,260 total per table). All four table arms used identical coordinates. Not continuous time exposure, and no event labels.

| Raw table arm | BAV >4 | Favourable Kaksha | Both (explicit intersection sensitivity) | SAV >28 |
|---|---:|---:|---:|---:|
| Phaladeepika Sastri | 701 | 669 | 398 | 467 |
| Parashara | 696 | 669 | 394 | 467 |
| Varahamihira | 715 | 667 | 406 | 596 |
| Kapoor spot sensitivity | 701 | 669 | 398 | 467 |

SAV numeric counts differed from Phaladeepika Sastri at 29 Parashara, 141 Varahamihira and 336 Kapoor-spot observations. Identical threshold totals in this finite sample do not imply identical schedules. Own BAV=4 at 246 Sastri observations, where the 23.11 witnesses disagree on direction. The independent grid diagnostic found 327 line contacts with any seven target stars under the 28-star count; 447 observations had a different vector of seven target matches under the 27-count alternative. Plain all-three-ray SBC Janma target contact 156, any nine named star contact 1,041. The two Abhijit longitude conventions differed at six observations. The Anga local witness spot changes altered selected topics at 238 observations. All denominators are 1,260; these are rule sensitivity/selectivity observations, not accuracy, independent validation or personal fit.

## Next experiment boundary

Freeze a bounded integrated Phaladeepika transit/period candidate on generic inputs and exercise it against invented outcome labels, separate from the original 90-column benchmark. Specify endpoint and exact-versus-sampled exposure semantics, make all search alternatives explicit, and do not treat these broad topics as exact realized events. The full doctrine and astronomical Shadbala backend remain incomplete. The previous VSOP87+DE441 orbital-gravity backend incompatibility is unchanged. No individual-score execution or prior blocked-operation retry in this pass.
