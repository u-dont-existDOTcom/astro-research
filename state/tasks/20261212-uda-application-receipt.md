# UDA application receipt — astrology timing-method coverage

**Updated:** 2026-12-13 UTC

**Task:** astro-research-timing-method-coverage-20261206

**Canonical repository:** u-dont-existDOTcom/astro-research

**Branch / draft:** research/timing-method-coverage-20261206 / PR #54

## Bootstrap and authority

- Re-ran the canonical repository preflight before writing; the active repository is astro-research, not the archived humandesign repository.
- Read the current UDA AGENTS.md and LESSON-INDEX.md, plus the relevant current patterns: codex-github-operating-system, context-compaction-resilience, research-before-reinvention, existing-work-scan-and-scholarly-discovery, source-interpretation-provenance, test-efficiency-and-verification-budget, coverage-before-depth-in-selection and exclusive-active-task-locks. Also read the human-readable-operational-references pattern referenced by UDA AGENTS.md.
- Read the active repository README, docs/INDEX.md, docs/astrohd/README.md, state/CURRENT-STATE.md and active task lock.
- The repository AGENTS.md refers to a privacy/portability manifest, but no such file was present in the checkout or found by filename search. The root README and docs/astrohd/README.md privacy boundaries were read and followed. No private evidence store was opened. This missing manifest reference remains a repository setup gap; its contents were not inferred.
- No personal birth records, interview responses, private event histories, person-level scores or forecasts were read or published.

## Substantive research added or corrected

### China historical timekeeping

- JACAR B12081037400 and B12081039400 establish a one-hour relative advance from 1917-07-16 and restoration from 1918-01-11; neither supplies an absolute UTC offset. The previous +08:23 claim is withdrawn.
- JACAR B12081048900 places Harbin time 90 minutes ahead of Irkutsk in August 1919; this is a relative timetable comparison, not evidence of a Harbin DST interval.
- The 1924 National Diet Library guide and 1925 national timetable transcription support UTC+08:26 for those editions only.
- The 1926 Bradshaw guide's +1h23 CER/SMR relation is retained. UTC+09:23 is conditional on an unproven equivalence of two clock labels.
- The 1928–1932 +08:30 legacy database candidate remains low confidence.
- JACAR B04011418700 documents the 1932 Xinjing-time announcement, Harbin-area implementation on November 15 and CER change at midnight November 17.
- The 2019 Manchukuo almanac study confirms the 120°E to 135°E meridian change beginning with the 1937 almanac.

### Zi Wei

- Quanshu Vol. III: 36 annual clauses have source-bound natal-star bindings; dignity lookup remains diagnostic-only.
- Jielan/Jingxiang Ji: retained as a competing method. The current Shixingji text is a 2025 modern edited composite; the annual-table attribution to Jielan Vol. II remains editor-attributed pending direct facsimile collation.
- 1607 Xudaozang: retained as a separate 18-Flying-Stars system. NLC shelf volumes 167/168/169 covers were checked as 卷之一/之二/之三.
- The birth-hour passage has 36 distinct branch/position slots and 37 transcription occurrences because 亥时上四刻 appears twice under 天贯分宫 and 又天贯分宫. Both wordings remain separate. The clauses are located on Volume I PDF pages 11–24; glyph-level collation remains incomplete. No modern-minute conversion or outcome scoring is admitted.

## Verification state

- Combined focused China/Zi Wei source and binding suite: 90 passed. After replacing literal personal-name strings in privacy guard tests with generic markers, the two affected modules passed all 21 tests.
- Final full suite using the repository Python 3.12.3 virtual environment: 726 passed. The earlier system-Python full run was invalid because it lacked required dependencies.
- Repository audit: 0 errors, 4 warnings (three hosted GitHub controls unverified and repository licence missing).
- Changed-document relative-link check: 13 Markdown files passed. Exact public-payload privacy scan: 32 changed/new files, zero private-marker hits, zero email hits and no unexpected data/binary artifacts. IANA encoded mailing-list URL returned HTTP 200. Git whitespace check passed.
- The AGENTS.md reference to a privacy/portability manifest remains unresolved because no such file was found in the active checkout; README and docs/astrohd/README privacy rules were followed.
- Public research commit a8b6a0d (a8b6a0dd9cae12ed64c8609fc630d35247f9caa8) was pushed to the existing task branch; remote head was verified to match. Draft PR #54 is OPEN and remains a DRAFT. The research branch has now been additively reconciled with main (docs index, timing README and current-state checkpoint). The merge candidate passed the 726-test local suite and repository audit; hosted checks are pending on the resulting merge commit. PR #54 remains OPEN/DRAFT and unmerged.

## Next actions

1. Run focused Xudaozang tests and the full suite using .venv.
2. Run repository audit, relative-link check, exact-payload privacy/source-text scan and git diff review.
3. Commit and push only the verified public research changes to the existing task branch.
4. Verify the exact GitHub head and hosted checks; keep PR #54 unmerged.
5. Continue primary-source regional timekeeping recovery and Xudaozang glyph-level collation.
