# UDA application receipt — astrology timing-method coverage

**Updated:** 2026-12-14 UTC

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

### China regional civil-time follow-up (2026-12-13)

- Guangxi 1933 NLC report inspected: provincial approval instruction dated 1933-09-01, 110°E / UTC+07:20 standard; first-use day not stated.
- Feng Lei 2020 reports Guangxi 1938 Zhongyuan +8 and 1939 Longshu +7 wartime changes; exact local orders/dates remain unverified. An undated handwritten annotation on the 1938 monograph reports 120°E from 1942-11-01; it is not the original order.
- Macau original DIL 764 scan confirms the 1942-04-30 23:00 one-hour advance. DIL 781's original scan orders a rollback on “o próximo dia 17” but omits the month; preserve October 17 and November 17 interpretations.
- Xi'an 1949-11-02/11-03 notice is reproduced by Xinhua; original notice not retrieved. Chengdu: the 2010 IANA translation says 1949-12-27 but identifies it as liberation and places the announcement about ten days later; 2014 correspondence quotes the 1950-01-06 Garrison Command notice and noon-siren procedure. Original notices not retrieved.
- Tibet: preserve a 1959 Beijing-Time candidate and a latter-half-1960 Beijing-Time candidate against UTC+06; the 2014 correspondent’s second-half-1959 date is conjectural. The 1954 almanac exception is reported but its original page has not been inspected.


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


## 2026-12-13 final pre-publication verification

- Full repository suite: **729 tests passed** under .venv; focused China historical civil-time suite: **26 passed**.
- Canonical repository preflight and active exclusive task-lock checks passed.
- Repository audit: **0 errors, 4 warnings**.
- Changed-payload scan: 9 files, zero private markers, zero email addresses, zero binaries, zero broken relative links; registry source references and critical alternatives passed; git diff check passed.
- PR #54 remains open, draft and unmerged. New changes are ready for publication to its existing branch.


## Publication receipt — 2026-12-13

- Research content commit 1fd59ec3a23c5cd121034d69e996072fa8b0eeb5 was pushed to origin/research/timing-method-coverage-20261206 and the exact remote head was verified.
- PR #54 is OPEN, DRAFT, unmerged and mergeable. The branch is updated in place; no duplicate PR was created.
- Fresh hosted checks are required on the final PR head; local 729-test success is not presented as hosted CI.


## 2026-12-14 continuation — UDA task-time application

- Re-read the current UDA `AGENTS.md` and `LESSON-INDEX.md`; activated the relevant task-time lesson, source-interpretation/provenance, existing-work/scholarly-discovery, coverage-before-depth, context-compaction and exclusive-task-lock controls. Project task activation route is the current owner directive plus the active task lock and this task-local contract.
- Re-read repository `AGENTS.md`, active task lock, current state, README, docs index, AstroHD privacy boundary and task-local contract/receipt. Canonical preflight passed before writing. The repository privacy/portability manifest referenced by `AGENTS.md` is still absent; README and `docs/astrohd/README.md` provide the operative public/private boundary.
- Preserved source wording separately from interpretation: 1948 circular's dates/order chain, attached map, and duplicate Changbai meridian label are recorded literally as a source anomaly; the 1948 railway rule remains secondary until its original issue is retrieved; the 1954 almanac quote remains secondary pending its original page; the 1954 newspaper is direct evidence only for the eclipse table's time basis.
- No personal birth records, private interview responses, event histories, individual outcomes or forecasts were accessed or published.
- Focused China civil-time tests: 30 passed; full project suite: 733 passed under Python 3.12.3. Canonical preflight passed; repository audit 0 errors/4 existing warnings; changed Markdown relative links 0 broken; changed-payload scan 0 raw email/binary hits; `git diff --check` passed. Commit/push and fresh hosted CI remain pending.


## 2026-12-14 continuation — selected-glyph primary-source collation

- Per-turn bootstrap: re-fetched current UDA `AGENTS.md` and `LESSON-INDEX.md`; read the task-time activation, source provenance, exclusive-task-lock, outcome-advancement, context-compaction, GitHub operating-system and handoff requirements. Re-read the project `AGENTS.md`, `ACTIVE-TASK.json`, canonical current-state checkpoint, README, docs index and AstroHD privacy boundary.
- Canonical preflight returned `CANONICAL_PUBLIC_ASTRO_RESEARCH_CHECKOUT`, origin `u-dont-existdotcom/astro-research`, repository sentinel present, no legacy HD write path. Active task and branch remained the required timing-method-coverage task and branch.
- Existing-work scan found the current Xudaozang registry already represented 36 distinct slots / 37 occurrences and marked glyph collation incomplete; the work therefore extends the existing artifact rather than creating a competing system.
- Primary witness: re-downloaded NLC Volume I scan, visually reviewed PDF pages 11–24; size 22,720,525 bytes; SHA-256 `ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760`. Wikisource remains a working transcription witness, not a critical edition.
- Confirmed variants: 寅中 scan `輕快` / transcription `輕怏`; 午末 scan `先剋母` / transcription `先剋毋`. Confirmed agreement: 戌上 both witnesses `先刻父`; earlier claim of `先剋父` in Wikisource was a false comparison and is withdrawn. The duplicate 亥 upper slot is visually present twice on p.23 under separate headings with distinct wording. Full collation remains incomplete.
- Updated registry, method document, docs index and tests; no personal evidence or scores were accessed. Focused Xudaozang suite 13 passed; full suite 736 passed; canonical preflight passed; repository audit 0 errors/4 existing warnings; changed Markdown links 0 broken; changed-payload email/binary scan 0 hits; `git diff --check` passed.
- Commit `2454b60bb5c5d4c67e2798e132c69818e89df9bd` pushed to the existing branch; exact remote head verified. PR #54 remains open, draft and unmerged. GitHub Actions run #244 (`Universal repository compliance` / `Deterministic repository audit`) completed successfully on the new research-content head.

## Remaining execution

1. Verify fresh hosted workflow on the new head and record the exact run/check result.
2. Continue full character-level collation of all 37 source occurrences.
3. Continue original 1954 almanac and 1948 Traffic Gazette retrieval, plus remaining regional notices and Jielan facsimile.


## 2026-12-14 further continuation — four variants and full-transcription search

- Re-read the task-local state, active task lock and UDA continuation contract before this extension. Canonical repository remains `u-dont-existDOTcom/astro-research`; no write to the archived `humandesign` repository.
- Added a fourth confirmed transcription variant: 戌時上四刻 closing glyph, NLC p.22 `續` vs Wikisource line 171 `績` in `損妻換續` / `損妻換績`. The source anchor `先刻父` agrees across witnesses.
- Full Wikisource glyph search: 怏 2 occurrences (lines 109, 173), both scan as 快; 毋 2 occurrences (lines 141, 2911), birth-hour line 141 scans as 母 and line 2911 is outside this passage/unreviewed; 績 1 occurrence (line 171), scan reads 續. Four confirmed scan/transcription differences are now represented. Full collation remains incomplete.
- Focused Xudaozang suite **14 passed**; full suite **737 passed** under Python 3.12.3; canonical preflight passed; repository audit 0 errors/4 existing warnings; changed Markdown relative links 0 broken; raw emails 0; binaries 0; personal-identifier hits 0; two expected negative-test sentinels; `git diff --check` passed.
- Research commit `5c983a682d056d60cddfb06c13d2c942fa714332` pushed; exact remote head verified. GitHub Actions run #248 (`Universal repository compliance` / `Deterministic repository audit`) passed. PR #54 remains OPEN/DRAFT/unmerged.
- No personal birth records, private interviews, event histories, individual scores or forecast outputs were used or published.

## Remaining execution

1. Continue full clause-by-clause collation, including the unrelated 毋 at line 2911 and further scan/transcription candidates.
2. Continue original 1954 almanac and 1948 Traffic Gazette retrieval, plus Xi’an/Chengdu/Guangxi notices and Jielan facsimile research.
