# Phaladeepika — major-period, ordered subperiod and placement outcome rules

Status: public, generic source research; no individual chart or life-event inputs.

## Witnesses and coordinates

Primary comparison witnesses:
- G. S. Kapoor's translation/commentary, [printed pp. 176–181, 186–188, 197–208](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf) (inspected page images, printed page number minus one = PDF zero-based page index).
- V. Subrahmanya Sastri (1950), [Chapter 19](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621591.html), [Chapter 20](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621592.html), [Chapter 21](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/d/doc1621593.html). These pages contain Sanskrit/transliteration and English OCR; uncertain readings remain uncertain. Spot variants are not a complete independent Sastri transcription.

## Executable outcome layer

[Topic registry and binder](../../tools/timing_tests/phaladeepika_outcome_topics.py):
- 19.5–17 (12 rows, excluding 19.8 lunar-strength modifier) and 19.18–26 (9 rows) are separately selectable. Kapoor's commentary distinguishes the first more general list from the specific Vimshottari list; this classification is commentarial rather than an explicit title in Mantreswara's verses. Do not concatenate both lists or treat the first as uniquely applicable to all shifted-star systems.
- Chapter 21.3–83 comprises 81 ordered parent-child planetary positions, in the source's cyclic order Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury, Ketu, Venus. Each parent block starts with its own planet. This is a rotation of the nine-lord sequence used by the period engine. Binding is occurrence-preserving and uses complete parent subdivisions before clipping at age zero.
- Every selected pair arm includes 81 positions and 82 coded rows: 21.4 has a separate conditional adverse branch. The two explicit schools at 21.41 (Jupiter major, Mercury subperiod) remain separate, not a pooled set. The first adverse and the second favourable descriptions are independently selectable.
- Printed label corrections: Kapoor p.204, 21.50 belongs to Saturn/Ketu, not Jupiter/Ketu; p.206, 21.67 is Ketu/Venus despite missing labels; p.207, 21.74 belongs to Ketu/Mercury, not Ketu/Venus. The ordered blocks and Sastri's Sanskrit/English witness agree on these assignments. The corrected binding does not silently alter the underlying outcome wording.
- Sastri spot comparison modifies 21.4b, 9, 10, 13, 58, 63, 68, 70, 81, 82. These include changes in fire, land, office and reputation themes; crops versus land; ambiguous loss wording; foreign travel versus foreign trade; sibling versus wider kin/animal danger; female association versus spouse; and property/wealth specificity. This is a deliberately partial sensitivity to inspected differences, not a claim of full independent witness coverage.
- Only selected, original analytical topic/direction tags are encoded; verse references identify the source, not an exhaustive translation. In particular, broad family involvement, distress, fear or loss is not a verified event type. 21.3's paternal separation/fear language and possible loss, 21.8's ambiguous elder, and 21.68's elder-loss referents are not specific realized-event assertions. Five lexical birth/delivery candidates (12, 67, 69, 72, 74) retain source qualifiers as metadata, not a strict scoring rule. Other references to children or acquisition are not silently upgraded to childbirth. No individual mortality, medical risk, or sex-specific prediction is enabled.
- 19.5 and 19.6 require explicit adverse/favourable Sun placement facts. 19.15 preserves conjunctive benefic-association plus favourable-house reading (Sastri) and the disjunctive Kapoor rendering. 19.16's Virgo/Pisces/Scorpio qualification is separate; its end-of-period losses have no resolved duration and are not spread across the whole period. Unknown facts produce unresolved records, not false or favourable alternatives. Opposed thematic clauses may coexist; no net sign is chosen by fit.
- 21.4b uses the witness-specific adverse-placement or malefic-Moon condition. The base clause remains distinct. Do not select the condition after inspecting any person's outcomes.
- 21.1/84 point toward further subdivisions, but the exact parent-child versus outer-parent interpretation for deeper ordered-pair results remains open. Current pair binding covers MD/AD only.

## Placement diagnostics

[Placement helpers](../../tools/timing_tests/phaladeepika_placement.py) encode a bounded subset separately:
- 19.8: three ten-tithi lunar strength bands (medium, full, weak), with tithis 1–30 counted continuously from waxing Pratipada. Not thirds of a major period.
- 20.22: equal Rasi/Navamsa placement is favourable in the source; combustion or debilitation makes this a mixed-result diagnostic. The adverse 6/8/12 pair clause has two explicit computational readings: Kapoor common-type ownership/occupancy and distributive reading of Sastri. Missing chart facts remain unknown.
- 20.29: inclusive sign count from the MD lord to the AD lord, not the reverse and not the ascendant. The source's adverse set is 6, 8, 12; other positions favourable. This sign-count interpretation does not itself bind all house subjects or decide net event polarity.
- 20.30: exact favourable dignity magnitudes for exaltation, moolatrikona, own and friend (1, 3/4, 1/2, 1/4); enemy qualitative only; debilitation nil (Sastri) versus almost nil (Kapoor). Reverse the dignity ordering for malefic/adverse magnitude, as stated in the verse. Combustion follows debilitation. Neither "little" nor "almost nil" is assigned an arbitrary fraction. These are textual ordinal/magnitude diagnostics, not calibrated probabilities.
- Required inputs are caller-supplied chart facts. Natal/entry/transit placement, combustion orb, functional benefic definition, strength ranking and house method must be explicitly frozen before an experiment; no defaults inferred from outcome fit. No hidden weighting of 19/21 topic tags by these modifiers.

20.2–20 house-lord clauses, 20.21 cross-chapter effect binding, 20.23/24 additional triggers, 20.28 enmity/house alternatives, 20.33 phase timing and 20.34–37 transit conditioning still require source-specific implementation. Do not claim the full placement doctrine is complete.

## Exact generic exposure diagnostic

Complete 120-source-year cycle, full first period, no individual data. The same 120-year rotation gives the same coverage for any seed when placement facts are unchanged. Percentages below are the union of intervals for one broad topic, irrespective of direction; lower–upper uses definite clauses versus definite plus unresolved conditional clauses. These are deterministic coded-topic time fractions, not event probabilities or empirical predictive accuracy.

| Topic | 19.5–17 general | 19.18–26 Vimshottari | 21 pair: school 1 | 21 pair: school 2 |
|---|---:|---:|---:|---:|
| Parent | 0.00% | 21.67% | 0.94% | 0.94% |
| Children | 72.50–77.50% | 55.00% | 40.31% | 42.19% |
| Spouse/relationship | 57.50–62.50% | 60.83% | 25.99% | 25.99% |
| Enemies | 5.83% | 23.33% | 30.89% | 30.89% |
| Wealth gain | 30.83–50.83% | 79.17% | 39.69% | 41.58% |
| Wealth loss | 15.83% | 25.00% | 19.68% | 19.68% |
| Distress | 20.83–25.83% | 22.50% | 15.72% | 15.72% |

The table uses Kapoor base tags, conjunctive Rahu reading and unknown placement facts. A high broad overlap can result from extensive exposure alone. A zero in this selective coding is not proof that the source or a person's life lacks that topic. Full cycles are not life horizons. The two lists and both 21.41 schools have different exposure burdens; preserve those denominators and compare chart decoys and genuinely unused outcomes under separately frozen, authorized experiments.

## Verification boundary

Eighteen focused synthetic regressions exercise all ordered pairs, corrected labels, both schools, witness spot changes, lexical qualifiers, unknown conditions, full-parent clipping, exact duration-sum parity, all 144 relative-sign pairs, lunar bands, dignity and paired-house alternatives. Source interpretation is not validated by a passing arithmetic test. No personal score, independent-predictive claim or new private execution is made.

Next: finish the Chapter 20 house-lord and transit-conditioned rules, including source-specific house topics and timing gates. Keep source binding separate from personal-event evaluation and preserve prior blocked-operation boundaries.
