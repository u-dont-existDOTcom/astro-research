# Public astrology research checkpoint

## Parent goal

Broaden the source-defined astrology timing-method library across traditions, preserve materially different source readings, implement only reproducible rules, and distinguish discovery, selection adjustment and independent validation. Broad method discovery is permitted; a method is not invalid merely because it was discovered among many candidates.

## Canonical repository and active task

- Active public repository: `u-dont-existDOTcom/astro-research`.
- The former `humandesign` repository is archived.
- Active timing-method branch: `research/timing-method-coverage-20261206`.
- Draft PR: #54.
- Separate interview/model-selection design branch: PR #52; it contains blank instruments and methodology, not participant answers.
- Personal birth records, interviews, event histories, response codings, individual rankings and private forecast outputs remain in the private research environment.

## Completed source and implementation work

- **BPHS Chapter 61:** seven-family 32-method Ayurdaya taxonomy registered (Pinda 12, Dhruva 4, Rashmi 4, Amsa 4, Ashtakavarga 4, Vishaya 2, Nakshatramsaka 2). Verse 15's local thirty-kind Ashtakavarga count remains unresolved; the earlier 7×4+2 candidate fails to account for the Karana repeat, and per-table versus combined counting is unknown.
- **Pinda school cross-reference:** Iyer's Chapter VII references are to *Bṛhat Jātaka* Chapter VII, not BPHS Chapter 7. The Yavanacharya planetary values match *Bṛhat Jātaka* VII.1; Jeevasarma is cross-referenced to VII.9. Badarayana remains commentarial-only pending a primary witness.
- **Karana/Bindu:** BPHS Chapter 66 v.69 defines Karana/Bindu and Sthana/Rekha; vv.70–72 describe construction and mark placement. The complement applies only to raw marks before purification.
- **BPHS Chapter 46:** eligibility and sequence engines cover Ashtottari, seven conditional Nakshatra Dasha families, Shasthihayani, Kaala, Chakra and Yogini, with translation variants preserved.
- **Varahamihira:** *Bṛhat Jātaka* IX source map and synthetic implementations cover distinct Ashtakavarga transit, age-year and SAV rules. Unresolved calendar conversion and endpoint conventions remain explicit.
- **Zi Wei:** branch coordinates are separated from natal palace indexes; classical decade/minor-limit and selected annual-star placements have synthetic tests. Childhood-limit work remains partial.
- **Jaimini:** sign-Dasha duration, Antardasha and sequence variants are mapped; the dual-lord hierarchy and direction rules remain incomplete.
- **Timing controls:** generic interval normalization, shared circular shifts, chart-decoy aggregation and alert-burden calculations use invented fixtures only.

## Remaining source work

1. Resolve BPHS Chapter 61 v.15's thirty-kind enumeration, including whether the count applies per mark table or across both.
2. Map v.12 half/double/add/subtract clauses without guessing.
3. Interpret v.5's 100/120-year scale wording.
4. Locate a matching Jyotisha *Prakriyamala* witness.
5. Obtain an authorized D. P. Saxena copy or a second primary Rashmi witness.
6. Locate an independent primary Badarayana witness.
7. Continue Chapter 70.37–42 input-layer, *guru-sthana* and inherited-remainder questions; complete Jaimini dual-lord/direction rules and remaining Zi Wei annual/childhood limits.

## Validation boundary

The pre-rewrite branch head passed local tests and the hosted repository-compliance workflow. The rewritten head must be revalidated after the history cleanup. Synthetic tests establish only the tested calculation contracts. No personal event scoring, personal lifespan calculation or independent human predictive validation is claimed by this public source-review task.

## Evidence and next action

- [Source-method coverage matrix](../docs/timing-tests/source-method-coverage-20261206.md)
- [BPHS Chapter 61 Ayurdaya taxonomy](../docs/timing-tests/bphs-ch61-ayurdaya-taxonomy-source-map-20261207.md)
- [BPHS Chapter 61 Ashtakavarga source map](../docs/timing-tests/bphs-ch61-ashtakavarga-source-map-20261207.md)
- [Generic interval-aware controls](../docs/timing-tests/range-controls.md)
- [Completion-claim scope audit](COMPLETION-CLAIM-AUDIT-20261122.md)

Next: continue BPHS Chapter 61 source collation and preserve every unresolved textual clause as unknown until a source witness resolves it. Do not score private events during source review.
