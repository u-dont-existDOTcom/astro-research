# Public astrology research checkpoint

## Goal

Broaden and implement source-defined astrology timing methods across traditions, preserving distinct historical readings and validating calculations on invented fixtures. Discovery may be broad; method count alone does not invalidate a genuine method. Selection-adjusted nulls and independent validation answer different questions.

## Authority / baseline

- Active public repository: `u-dont-existDOTcom/astro-research`.
- Active branch: `research/timing-method-coverage-20261206`.
- Active draft: PR #54.
- The former `humandesign` repository is archived and is not an active destination.
- Person-specific birth records, interviews, event histories, response codings, individual rankings and private forecast results belong only in the private repository.

## Current checkpoint

- BPHS Chapter 61 has a seven-family, 32-method Ayurdaya taxonomy. The v.15 statement of thirty Ashtakavarga Daya kinds is a separate local count; its exact enumeration is unresolved.
- The Pinda school cross-references are to Bṛhat Jātaka Chapter VII, not BPHS Chapter 7. The Yavanacharya planetary values match Bṛhat Jātaka VII.1; the commentarial attribution and separate 100/120-year wording still need interpretation.
- BPHS Chapter 66 v.69 defines Karana/Bindu and Sthana/Rekha; vv.70–72 describe construction. The raw-mark complement is not applied after Trikona Shodhana.
- Chapter 61 v.12 half/double/add/subtract clauses, the Prakriyamala witness, Badarayana primary witness and Rashmi sequence disagreement remain open.
- Generic timing code and invented-data tests are retained. No personal event scoring or personal lifespan calculation is part of this public task.

## Completed

- Verified the canonical public repository and active timing-method branch.
- Corrected the Chapter 61 Pinda cross-reference: Iyer's Chapter VII references are to *Bṛhat Jātaka* Chapter VII, not BPHS Chapter 7; the Yavanacharya value sequence matches Bṛhat Jātaka VII.1.
- Corrected the Karana source mapping: BPHS Chapter 66 v.69 defines Karana/Bindu and Sthana/Rekha; the complement is limited to raw marks before purification.
- Preserved the explicit distinction between the chapter's 32-method taxonomy and verse 15's local 30-kind statement; the latter's enumeration remains unresolved.
- Added regression tests for the corrected source references, mark nomenclature and unresolved count.
- Replaced person-derived public summaries with source/method-only documentation and preserved the superseded originals in the private research archive.

## Remaining

1. Resolve the Chapter 61 v.15 thirty-kind enumeration, including whether the count applies per mark table or across both.
2. Collate v.12 adjustment clauses and v.5 100/120-year wording against primary witnesses.
3. Acquire a matching Jyotisha Prakriyamala witness and an independent Badarayana witness.
4. Resolve the Rashmi sequence disagreement with an authorized secondary source or a second primary witness.
5. Continue the previously recorded BPHS Chapter 70, Varahamihira Chapter IX, BPHS Chapter 46, Zi Wei and Jaimini source gaps in the active task record.

## Blockers / unresolved

- No matching Jyotisha Prakriyamala witness has been located.
- No independent primary Badarayana witness has been located.
- The v.15 count cannot yet be operationalized without an explicit enumeration.
- The Rashmi source discrepancy remains unresolved.
- Latest GitHub Actions validation for the rewritten branch has not yet been confirmed.

## Evidence / artifacts

- [Chapter 61 Ayurdaya taxonomy](../docs/timing-tests/bphs-ch61-ayurdaya-taxonomy-source-map-20261207.md)
- [Chapter 61 Ashtakavarga Daya](../docs/timing-tests/bphs-ch61-ashtakavarga-source-map-20261207.md)
- [Source-method coverage](../docs/timing-tests/source-method-coverage-20261206.md)
- [Generic timing controls](../docs/timing-tests/range-controls.md)
- [Completion-claim scope audit](COMPLETION-CLAIM-AUDIT-20261122.md)

## Next safe action

Continue Chapter 61 source collation and keep every unresolved source clause separate from executable rules. After updating the source maps, run focused and full synthetic tests, the repository audit, relative-link checks and a privacy scan. Do not score personal events during source review.
