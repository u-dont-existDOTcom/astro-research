# Public astrology research checkpoint

## Goal

Broaden the source-defined astrology timing-method library across traditions, preserve materially different source readings, implement only reproducible rules, and distinguish discovery, selection adjustment and independent validation. Broad method discovery is permitted; a method is not invalid merely because it was discovered among many candidates.

## Authority / baseline

- Active public repository: `u-dont-existDOTcom/astro-research`.
- The former `humandesign` repository is archived.
- Active timing-method branch: `research/timing-method-coverage-20261206`.
- Draft PR: #54.
- Separate interview/model-selection design branch: PR #52; it contains blank instruments and methodology, not participant answers.
- Personal birth records, interviews, event histories, response codings, individual rankings and private forecast outputs remain in the private research environment.

## Current checkpoint

- BPHS Chapter 61 has a seven-family 32-method Ayurdaya taxonomy. Verse 15's local thirty-kind Ashtakavarga count remains unresolved; the earlier 7×4+2 candidate fails to account for the Karana repeat, and per-table versus combined counting is unknown.
- BPHS Chapter 46 eligibility and sequence engines cover Ashtottari, seven conditional Nakshatra Dasha families, Shasthihayani, Kaala, Chakra and Yogini, with source/translation variants preserved.
- *Bṛhat Jātaka* IX has a source map and synthetic implementations for distinct Ashtakavarga transit, age-year and SAV rules.
- Zi Wei separates branch coordinates from natal palace indexes and has synthetic tests for classical decade/minor-limit and selected annual-star placements.
- Jaimini sign-Dasha duration, Antardasha and sequence variants are mapped; dual-lord hierarchy and direction rules remain incomplete.
- Generic timing controls use invented fixtures only.

## Completed

- Iyer's Chapter VII cross-references are to *Bṛhat Jātaka* Chapter VII, not BPHS Chapter 7. The Yavanacharya planetary values match *Bṛhat Jātaka* VII.1; Jeevasarma is cross-referenced to VII.9. Badarayana remains commentarial-only pending a primary witness.
- BPHS Chapter 66 v.69 defines Karana/Bindu and Sthana/Rekha; vv.70–72 describe construction and mark placement. The complement applies only to raw marks before purification.
- Interval-aware timing controls, common circular-shift nulls, chart-decoy aggregation and alert-burden calculations are implemented and tested with invented inputs.

## Blockers / unresolved

1. Resolve BPHS Chapter 61 v.15's thirty-kind enumeration, including whether the count applies per mark table or across both.
2. Map v.12 half/double/add/subtract clauses without guessing.
3. Interpret v.5's 100/120-year scale wording.
4. Locate a matching Jyotisha *Prakriyamala* witness.
5. Obtain an authorized D. P. Saxena copy or a second primary Rashmi witness.
6. Locate an independent primary Badarayana witness.
7. Continue Chapter 70.37–42 input-layer, *guru-sthana* and inherited-remainder questions; complete Jaimini dual-lord/direction rules and remaining Zi Wei annual/childhood limits.

## Remaining

The source-specific blockers above remain open. Continue primary-witness collation and synthetic implementation checks; do not substitute private event scoring for unresolved source work.

## Evidence / artifacts

- [Source-method coverage matrix](../docs/timing-tests/source-method-coverage-20261206.md)
- [BPHS Chapter 61 Ayurdaya taxonomy](../docs/timing-tests/bphs-ch61-ayurdaya-taxonomy-source-map-20261207.md)
- [BPHS Chapter 61 Ashtakavarga source map](../docs/timing-tests/bphs-ch61-ashtakavarga-source-map-20261207.md)
- [Generic interval-aware controls](../docs/timing-tests/range-controls.md)
- [Completion-claim scope audit](COMPLETION-CLAIM-AUDIT-20261122.md)

## Next safe action

Continue the Kalachakra source crosswalk: reconcile BPHS 46.87 Navamsa with 46.89 row totals and the 46.90–91 example, compare all 12 Chapter 64 Amsa tables with the 16 Chapter 46 rows, and map all 54 outcome verses to exact Antardasha sign occurrences. Preserve every unresolved textual clause as unknown. Then resume the remaining BPHS source blockers. Do not score private events until the source/parameter freeze is complete.


## 7 December 2026 — Kalachakra Dasha source candidate

- BPHS Chapter 46/64 Kalachakra is now a separate source-defined candidate, not conflated with the conditional Nakshatra Dasha systems.
- The public source map records the 16 group/pada rows, three birth-balance methods (fixed-15, actual-quarter, longitude), sign-year weights, Deha/Jeeva, named Gati transitions and Chapter 64 Antardasha arithmetic/outcome testimony.
- Synthetic implementation/tests cover row membership, the published Krittika-3 34°50′ balance (3.65 years remaining in Capricorn), fixed-15 versus actual-quarter divergence, proportional AD durations and full-parent clipping before birth.
- Source provenance correction: the online Volume II scan labelled “Santhanam Vol. 2” identifies Gouri Shankar Kapoor as its translator; another scan identifies Goud Subhakrishna. The exact translator of the local file named `BPHS-Santhanam-Vol-2.pdf` remains unverified.
- Chapter 64 outcomes are not yet ready for scoring. The full 12-Amsa/16-row crosswalk and 54 outcome-to-AD-occurrence mapping remain open; the GK-V2 calculation tables and GS-V2/ELS/VP outcome verses are separate Chapter 64 witnesses pending recension concordance. BPHS 46.87 Navamsa (Mrigasira-4 → Scorpio) does not straightforwardly agree with the 100-year Apsavya row used in the 46.90–91 example; the code records Navamsa separately from row total. Fear of parental death is not actual death; Capricorn/Saturn vv.41 and 44 are separate; v.56 reverse-order instruction and v.58 friendship/enmity rule are distinct.
- Focused BPHS test suite: 138 tests passed; Python compilation, relative-link checks, `git diff --check`, active-repository preflight and repository audit passed (0 audit errors; 4 existing warnings).
- No personal birth record, event history, private evidence, individual score or forecast output has been added to the public repository.
