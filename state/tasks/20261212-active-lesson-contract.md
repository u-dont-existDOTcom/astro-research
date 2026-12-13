# Active lesson contract — China historical clocks and Zi Wei outcomes

**Updated:** 2026-12-13 UTC

**Parent task:** astro-research-timing-method-coverage-20261206

**Canonical repository:** u-dont-existDOTcom/astro-research

**Branch / draft PR:** research/timing-method-coverage-20261206 / #54

## Owner outcome

Recover historically correct birthplace civil-time standards by region, beginning with China, and expand source-backed Zi Wei outcome rules and competing timing systems. Do not substitute repository maintenance or test counts for source discovery.

## Binding invariants

- Run the canonical-repository preflight before writing. All public astrology research belongs in astro-research; the former humandesign repository is archived.
- Publish only public-source research, generic calculations, source-located paraphrases and synthetic tests. Personal birth records, interviews, event histories, private scores and forecasts stay in the authorized private evidence store.
- Preserve exact source labels, locators, variants, translations and editorial paraphrases separately. Do not resolve conflicts by personal fit.
- Distinguish railway, government, almanac, local and household clocks. Relative clock relations are not absolute UTC offsets.
- Keep PR #54 a draft; do not merge.
- No personal outcome scoring or empirical validation in this source-discovery task.

## Current research state

### China / Harbin

- Harbin Time existed as a distinct CER standard from 1903 to 1932, with multiple adjustments; no single absolute offset is established for the whole period.
- JACAR B12081037400/B12081039400 establish a one-hour relative advance from 1917-07-16 and restoration from 1918-01-11, not an absolute +08:23 offset.
- JACAR B12081048900 establishes Harbin +90 minutes relative to Irkutsk in August 1919, not a DST interval.
- The 1924 guide and 1925 timetable support +08:26 for those editions only.
- The 1926 Bradshaw +1h23 relation is direct; +09:23 is conditional on unproven equivalence of two South Manchuria clock labels.
- The 1928–1932 +08:30 legacy database candidate remains low confidence.
- JACAR B04011418700 documents the 1932 Xinjing announcement, Harbin-area implementation and CER transition dates.
- The 2019 almanac study confirms the 135°E meridian from the 1937 almanac.

### Zi Wei

- Quanshu Vol. III: 36 annual clauses have source-bound natal-star bindings; dignity comparisons remain diagnostic-only.
- Jielan/Jingxiang Ji: separate competing method; current Shixingji text is a 2025 modern edited composite; the claimed 1581 base and annual-table placement require facsimile collation.
- 1607 Xudaozang: separate 18-Flying-Stars system, not merged with modern 14-star Zi Wei. NLC shelf volumes 167/168/169 covers verify 卷之一/之二/之三.
- Xudaozang birth-hour coverage: 36 distinct branch/position slots, 37 source occurrences due to duplicate 亥时上四刻 under two headings; Volume I scan pages 11–24. Scan presence is visually verified; glyph-level collation is incomplete. No conversion to modern minutes or equal-duration intervals.

## UDA application

Read the current UDA AGENTS.md and LESSON-INDEX.md and applied the relevant indexed patterns: codex-github-operating-system, context-compaction-resilience, research-before-reinvention, existing-work-scan-and-scholarly-discovery, source-interpretation-provenance and test-efficiency-and-verification-budget. Also followed the coverage-before-depth and exclusive-active-task-locks patterns and the human-readable-operational-references pattern referenced by UDA AGENTS.md.

The project AGENTS.md refers to a privacy/portability manifest, but no such file was found in the checkout or by filename search. The root README and docs/astrohd/README.md privacy rules were read and followed. No private evidence store was opened; no personal data was used.

## Verification and publication

- China focused suite: 23 passed.
- Zi Wei focused suite before latest birth-hour changes: 64 passed.
- Full suite under .venv: 723 passed before latest birth-hour registry/test additions.
- Combined focused China/Zi Wei suite: 90 passed; the two changed privacy guard modules: 21 passed.
- Full suite under .venv: 726 passed.
- Repository audit: 0 errors, 4 warnings (hosted controls and missing licence).
- Changed-document relative links: 13 Markdown files passed; privacy scan: 32 changed/new files, no private markers/emails/unexpected data artifacts; IANA encoded link HTTP 200; git diff --check passed.
- Privacy/portability manifest referenced by AGENTS.md was not found in the checkout; README privacy rules were read and followed.
- Public research commit a8b6a0d (a8b6a0dd9cae12ed64c8609fc630d35247f9caa8) was pushed and the remote branch head verified. PR #54 remains OPEN and DRAFT. The research branch has now been additively reconciled with main (docs index, timing README and current-state checkpoint). The merge candidate passed the 726-test local suite and repository audit; hosted checks are pending on the resulting merge commit. PR #54 remains OPEN/DRAFT and unmerged.

## Next actions

1. Complete the final staged-diff and exact-payload privacy/source-text review.
2. Inspect/reconcile the PR conflict with main and obtain a fresh hosted check on the current head without merging.
3. Continue Guangxi 1942, Xi’an/Chengdu, Tibet 1959 and Macau 1942 historical clock research.
4. Complete glyph-level collation of the Xudaozang birth-hour clauses and seek an independently inspectable Jielan facsimile.
