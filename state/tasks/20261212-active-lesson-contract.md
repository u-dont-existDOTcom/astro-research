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

### New China regional-clock findings (2026-12-13)

- Guangxi 1933 primary report confirms approval of 110°E on 1933-09-01; first-use day not stated. May 1938 monograph still prints 110°E.
- Feng Lei 2020 reports 1938 Zhongyuan +8 and 1939 Longshu +7 for Guangxi; exact local change orders/dates not retrieved. An undated handwritten annotation in the 1938 monograph reports 120°E from 1942-11-01; original order missing.
- Macau DIL 764 original scan confirms 1942-04-30 23:00 advance. DIL 781 original scan says “o próximo dia 17” without month; preserve 17 October and 17 November candidates.
- Xi'an 1949-11-02 notice effective Nov 3 is reproduced by Xinhua; original notice missing. Chengdu: 2010 IANA correspondence reports 1949-12-27 but identifies it as liberation and says the change was announced about ten days later; 2014 correspondence quotes the 1950-01-06 Garrison Command notice and noon-siren procedure. Original notices missing.
- Tibet: preserve a 1959 Beijing-Time candidate and a latter-half-1960 Beijing-Time candidate against UTC+06; the 2014 correspondent’s second-half-1959 date is conjectural. The 1954 almanac exception is reported but the original page is not inspected.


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
3. Retrieve the original Guangxi 1942 order and 1938/1939 local transition notices; resolve Macau DIL 781 month; retrieve Xi’an/Chengdu notices and the 1954 almanac/Tibet directive.
4. Complete glyph-level collation of the Xudaozang birth-hour clauses and seek an independently inspectable Jielan facsimile.


## 2026-12-13 final pre-publication verification

- Full repository suite: **729 tests passed** under the project Python 3.12.3 environment; focused China historical civil-time suite: **26 passed**.
- Canonical repository preflight and exclusive task-lock checks passed on the expected research branch.
- Repository audit: **0 errors, 4 warnings** (existing hosted GitHub-control verification gaps and missing public licence).
- Changed-payload scan: 9 files; zero private markers, email addresses, binaries or broken relative links. Registry source references and critical Macau/Tibet alternatives passed; git diff check passed.
- No personal birth records, interviews, private outcome evidence or individual scores were used or added.
- PR #54 remains OPEN/DRAFT/unmerged; the verified additions are ready to push to its existing head branch.


## Publication receipt — 2026-12-13

- Research content commit 1fd59ec3a23c5cd121034d69e996072fa8b0eeb5 was pushed to origin/research/timing-method-coverage-20261206 and the exact remote head was verified.
- PR #54 is OPEN, DRAFT, unmerged and mergeable. The branch is updated in place; no duplicate PR was created.
- Fresh hosted checks are required on the final PR head; local 729-test success is not presented as hosted CI.


## 2026-12-14 continuation — 1948 and 1954 source recovery

- 1948 Highway Bureau circular in *公路公報* vol.37 nos.24–25 directly inspected. Circular no. 72300 (1948-04-13) cites Interior Ministry letter no. 0469 (1948-03-03) and Transport Ministry order no. 6104 (1948-03-20); the preamble reports Executive Yuan approval of revised boundaries after Northeast/Taiwan restoration. Exact approval day is not printed.
- The attached national boundary map is present and visually inspected, but not georeferenced. Its visible meridian list labels both 120°30′ and 127°30′ as Changbai; preserve this anomaly rather than infer a correction or adopted offset.
- Feng Lei 2020 footnote 55 cites the 1948 cross-zone railway rule in *交通公報* vol.11 no.14. Operational details remain secondary until the original issue is retrieved; keep the rule railway-only.
- The 1954 *天文年历* has catalogue identity 10253517 (Purple Mountain Observatory), but the original time-zone page remains uninspected. The reported temporary 120°E use outside Xinjiang/Tibet and unfinished formal zone division remain mediated through Guo 2003.
- *People’s Daily* 1954-06-22 p.3 directly states that the eclipse-prediction table uses 120°E for Gansu and 90°E for Xinjiang/Tibet. This is direct evidence for the astronomical table, not universal household/institution clock use. Xinjiang UTC+06 earliest direct evidence in this registry is now 1954; exact adoption day remains unknown.
- Registry, tests and public source document updated. Focused China civil-time suite: 30 passed; full project suite: 733 passed under Python 3.12.3. Canonical preflight passed; audit 0 errors/4 existing warnings; changed Markdown relative links 0 broken; exact changed-payload scan 0 raw emails/binaries; `git diff --check` passed. Fresh hosted CI on the new commit remains pending.
- No personal data, private interviews, private event histories, outcome scores or forecasts used/published.

## Updated next actions

1. Run full `.venv` test suite and repository audit.
2. Complete relative-link, exact public-payload privacy/source-text, preflight and diff checks.
3. Commit/push to the existing timing-method-coverage branch; verify exact GitHub head and fresh CI; keep PR #54 draft and unmerged.
4. Retrieve original 1954 almanac page and 1948 Traffic Gazette vol.11 no.14; georeference the 1948 map only after resolving its printed anomaly. Continue Xi’an/Chengdu notices, Guangxi 1942 order and Xudaozang glyph collation.


## 2026-12-14 continuation — Xudaozang scan/transcription collation

### Activated UDA lessons and enforcement

- Re-fetched the current `u-dont-existDOTcom/universal-dev-architecture` `AGENTS.md` and `LESSON-INDEX.md` on this turn. Applied `task-time-lesson-activation`, `source-interpretation-provenance`, `existing-work-scan-and-scholarly-discovery`, `exclusive-active-task-locks`, `context-compaction-resilience`, `outcome-advancement-and-strategy-efficacy`, `codex-github-operating-system`, and the owner-facing artifact/handoff rules.
- Current task identity remains `astro-research-timing-method-coverage-20261206`, branch `research/timing-method-coverage-20261206`, PR #54. Canonical preflight confirms the public `astro-research` repository; the archived `humandesign` path is not a write target. Competing task sources remain suspended under the active lock.
- Parent outcome remains source-backed expansion of distinct astrology timing methods and historical rules. This pass is evidence acquisition/source collation, not predictive validation. A scan/transcription difference must be reported as a witness discrepancy, not promoted into a new historical rule without checking the primary witness.

### Primary-source findings

- NLC Volume I scan PDF pages 11–24 visually reviewed. Downloaded scan size 22,720,525 bytes; SHA-256 `ae39779b9da3403d10b4548c80d819af9d0b12d1d69bba89b0a120b82fc50760`.
- Two confirmed transcription variants: 寅時中四刻 scan `輕快` vs Wikisource `輕怏` (p.14); 午時末刻 scan `先剋母` vs Wikisource `先剋毋` (p.18). Registry anchor corrected to `先剋母`.
- The earlier claim of a 戌時上四刻 mismatch was false: both scan p.22 and Wikisource line 171 read `先刻父`; the claim is withdrawn and the agreement is regression-tested.
- Both 亥時上四刻 source occurrences are visible on NLC p.23 under `天貫分宮` and `又天貫分宮`; their different wordings are retained as separate occurrences.
- Full clause-by-clause glyph collation remains incomplete; the two confirmed variants are not claimed to be exhaustive. No conversion to modern minutes, outcome scoring or personal validation is admitted.

### Artifacts and verification

- Updated public registry, Xudaozang method document and docs index; added regression tests for the two confirmed variants, the corrected 戌 agreement and the duplicate 亥 occurrences.
- Focused Xudaozang registry tests: **13 passed**. Full project suite: **736 passed** under Python 3.12.3. Canonical preflight passed; repository audit 0 errors/4 existing warnings; changed Markdown relative links 0 broken; changed-payload raw email/binary scan 0 hits; `git diff --check` passed.
- Research commit `2454b60bb5c5d4c67e2798e132c69818e89df9bd` is pushed and exact remote head verified. PR #54 remains OPEN/DRAFT/unmerged; fresh hosted check pending.
- No personal birth records, private interview responses, private event histories, individual scores or forecasts were accessed or published.

### Next actions

1. Verify fresh hosted CI on the new head; do not merge PR #54.
2. Continue full collation of all 37 source occurrences, maintaining separate primary-scan and transcription readings.
3. Continue original 1954 almanac and 1948 Traffic Gazette recovery, then Xi’an/Chengdu/Guangxi historical notices and Jielan facsimile research.


## 2026-12-14 further continuation — four transcription variants and full-text glyph search

- Extended the selected-glyph scan/transcription comparison. Four confirmed differences are now recorded: 寅中 輕快/輕怏 (NLC p.14); 午末 先剋母/先剋毋 (p.18); 戌中 快樂/怏樂 (p.22); 戌上 closing glyph 續/績 in 損妻換續/損妻換績 (p.22). The 戌上 anchor 先刻父 agrees; the earlier claimed anchor mismatch remains withdrawn.
- Searched the full 3,039-line Wikisource transcription: 怏 occurs exactly twice (lines 109 and 173), both in the birth-hour passage, and both corresponding NLC glyphs are 快. 毋 occurs twice (lines 141 and 2911); line 141 is 母 in the scan, while line 2911 is outside the birth-hour passage and remains uncollated. 績 occurs once (line 171); the NLC scan reads 續.
- Both 亥 upper occurrences remain visually confirmed on NLC p.23 under 天貫分宮 and 又天貫分宮. Full collation of all 37 occurrences is still incomplete; do not treat the selected differences as exhaustive.
- Updated public registry, method document and tests. Focused Xudaozang tests: **14 passed**; full project suite: **737 passed**; canonical preflight passed; repository audit 0 errors/4 existing warnings; changed Markdown links 0 broken; raw emails 0; binaries 0; personal identifiers 0; two expected negative-test sentinel strings; `git diff --check` passed.
- Research commit `5c983a682d056d60cddfb06c13d2c942fa714332` pushed; exact remote head verified. PR #54 remains OPEN/DRAFT/unmerged. GitHub Actions run #248 passed. No personal evidence or scores were used or published.

### Next actions

1. Continue full clause-by-clause collation of the 37 source occurrences; specifically inspect the non-birth-hour 毋 at Wikisource line 2911 and any other character-search candidates.
2. Continue 1954 almanac and 1948 Traffic Gazette primary-source recovery; then regional timekeeping notices and Jielan facsimile.
3. Keep PR #54 open and draft.


## 2026-12-15 continuation — executable construction coordinate and 18 limit-section inventory

- Confirmed source construction pages from NLC Volume I pp.25–34. The Life rule now needs no emendation of the ambiguous 印 glyph: use the p.29 verse and p.31 explicit 申-at-子 count to 卯-at-未. This agrees with an independent enumeration across 144 known-branch combinations. Preserve the actual printed 印 and 王 glyphs, both genuine 貴/實 and 太陰/大陰 differences, and the corrected 天壽、天空 scan reading.
- Corrected the raw wikitext logical-line count to 3,111 (snapshot pinned in registry); the prior claim of 3,039 lines is superseded for this snapshot. The four variant search counts and line positions remain unchanged. The second 毋 occurrence at raw line 2911 is visually located in Vol. III p.51; it agrees with 毋, unlike the birth-hour substitution.
- Inspected Vol. III pp.52–67 and source-mapped all 18 sections under 星行限吉凶論; add six omitted sections and retain short source trigger anchors, distinct conditions, and paraphrased domains; missing 天空 section is not manufactured. This is section-level source coverage, not clause-complete scoring.
- Verification: 26 focused tests and 740 full-suite tests passed; repository audit 0 errors/4 existing warnings. Measured 12.11 seconds test time for one focused and one full invocation (4.31% of 281.19-second measurement window), no forced redundant runs. No participant inputs or scores used.
- Lesson: distinguish an unclear character in a worked example from a fully specified arithmetic instruction elsewhere in the same primary source. Use explicit source example and independent step count to validate calculations; compare the source's complete visible section headings against the prior registry to expose genuinely missing coverage. Pin the transcription representation and hash because line numbers can change between renderings.
- Next: exact conditional/geometry binding of the 18 limit sections, full 37-clause birth-hour collation, annual anchor, other small-fortune arm, regional clock sources and Jielan facsimile. Keep PR #54 draft/unmerged.


## 2026-12-15 further continuation — bounded limit-clause bindings

- Applied source-interpretation-provenance, active canonical task routing, test-efficiency measurement and existing public Zi Wei clause-binding approach. The active branch and exact prior remote head were verified before edits.
- Selected 93 provisional outcome-clause bindings across all 18 sections; exact raw anchors checked against pinned text at their line. Rechecked selected load-bearing primary-image glyphs and conditions on six PDF pages. No generic geometry or clock assumption introduced.
- Transferable lesson: do not equate lexical star-contact verbs or reuse modern-system geometry just because terms look familiar; a Boolean condition adapter should preserve unknown evidence and refuse input overrides of explicit coordinate checks. Primary scan and raw wording are distinct records.
- Next: complete clause and glyph collation, recover source contact geometry, annual anchor, alternate small-fortune arm, regional civil-time and Jielan witnesses. No personal scoring; keep draft PR open and unmerged.

- Local verification: 35 focused tests before selected-scan regression; 750 full-suite tests passed including that additional regression. Audit 0 errors/4 existing warnings. Test measurement: 14.80 seconds (6.10% of 242.70 seconds), one focused and one full invocation, no forced redundant greens.

## 2026-12-15 further continuation — timing geometry, regional clocks and Jielan acquisition

- Preserve the annual sequence, inferred year anchor, minor-cycle alternative, distinct layout rule and explicit opposition separately. Historical trine comparator stays external; no generic contact or timing layer is defaulted. Ten direct natal-prose status checks provide only explicitly attested positive labels, no adverse inference.
- Recover contemporary newspaper follow-ups and distinguish decision, preparation, actual local clock practice and relative comparison from a fixed absolute offset. An archival catalogue proves a holding or edition identity, not the contents of the sought page.
- Focused invocations: six; full test suite 761 passed; audit 0 errors/4 existing warnings, canonical preflight passed. Test-efficiency measurement 17.56s of 582.12s, zero forced redundant-green seconds.
- Next: legible independent Jielan annual table and adjacent leaves, 1948 Gazette and 1954 almanac originals; complete remaining glyph/geometry research and only then freeze alternative rules for independent empirical validation. No participant inputs or individual predictions used.

## 2026-12-16 — source coverage and archive acquisitions

- Direct 37 occurrence opening anchors with line/page identity supersede older drifted transcription locator; keep scope distinct from complete clause collation. All 17 natal prose opening sections checked; preserve unresolved combined status and separate broad summary witness; no automatic strength-group union.
- For historical clocks distinguish exact institutional meridian from approximate relative comparisons; directly verify continuation columns before interpreting newspaper evidence. Catalogue institution-code index plus institution directory can verify historical holding but cannot prove present access or text contents.
- Authenticated nonbinding document inquiries pending, no fees authorized or correspondence published.
- Verification: 35 focused, 765 full tests, 0 audit errors/4 existing warnings. Telemetry 13.32s of 355.58s, one focused and one full, no redundant-green time. Next: remaining source-access responses and full glyph/geometry collation; preserve separate private evidence store.


## 2026-12-16 — original-source geometry and policy correction

- Direct source rules need not match modern star placement or four-angular-house geometry. Preserve explicit month/hour counts, separately unresolved day count direction, sexagenary residue vs absolute age, and named star/target/time-context anchors. Compare alternate witnesses without collapsing their categories or treating unlisted strength as weak.
- Recover original government gazettes where a reprint or OCR supplied prior wording. The 1945 original and reprint independently read Kunlun, not Kashi; original dated letter distinguishes approval by a date from a separate approval day, publication and demonstrated local implementation. Add the original source to individual zone candidates without creating a universal civil offset.
- Focused Xudaozang 54 before final angular addition, China 35; 776 full suite tests, audit 0 errors/4 existing warnings. Observer 13.93s/348.56s, two focused and one full; no forced redundant greens. Public primary evidence and synthetic coordinates only; no individual records or outcomes.
- Next: outstanding archival sources and historical layer/geometry/glyph questions, freeze candidates and independently validate in authorized private evidence store. Keep draft PR unmerged.

## 2026-12-16 — ordinal-source evidence and exact institutional effective date

- Verify apparently anomalous names and dates from higher-resolution images and independent witnesses before turning them into source conflicts. The 1948 Highway circular did not duplicate Changbai: 120°E Zhongyuan and 127.5°E Changbai are distinct. The telegraph instruction gives an explicit July 1 implementation date, a common reference-clock rule distinct from regional station clocks, and a conflicting cover date. Keep those and actual-clock use separate. Minguo year 37 is not volume 37.
- Direct source table glyphs and chart orientation are evidence, not a global sign/house selector. Same-edition cross-passage conflicts remain separate. Use explicitly supplied ordinal branch/segment slots, preserve duplicate wording and opening-marker absence without converting it into a negative event claim. Review paraphrases against the selected clauses; domain omissions and copied claims can materially misrepresent a source even with correct glyphs. Separate stage words from executable time windows; eight-position and hundred-ke statements do not resolve durations.
- 69 focused Zi Wei, 36 focused China, 791 full tests; 0 errors/4 existing audit warnings. Parent observer 13.79s/374.62s, two focused, one full, no forced redundant greens at measurement. No private data published. Remaining original archival pages and full timing/clause bindings are not resolved; PR remains draft.

## 2026-12-16 — primary railway order after first publication

- Use the combined volume printed index to identify issue and order number, then verify the actual issue cover and order facsimile rather than treating catalogued wording as substantive evidence.
- A cross-zone railway can distinguish train-operation time from local office policy. Exact signed/publication day is not a separate demonstrated clock-change day. The regional bureau order does not establish the national railway order or actual station-specific time. Do not make civil defaults.
- Verification: 37 focused / 792 full tests; audit 0 errors / 4 existing warnings. Observer 13.75s/63.51s; one focused, one full; zero forced redundant green time.

## 2026-12-16 — parallel transcription and numbered-house evidence

- A parallel digital transcription can clarify ordinal terms while disagreeing on nearby branch tokens. Preserve both witnesses rather than using mnemonic agreement as a definitive emendation. Keep literal annual versus limit coordinates, source-worked examples versus generalized geometry, and raw ordinal versus modern clock date distinct; missing coordinates are unknown, not non-events.
- Direct numbered headings and qualitative groups need not use modern house labels; neither diagram orientation nor a printed sequence alone proves functional spatial orientation. Explicitly test both coordinate hypotheses and refuse weights/defaults. Review clause paraphrases and domains even where glyph anchors agree.
- Catalogue acquisition identifiers are not shelfmarks or contents; targeted issue-range recovery can advance an archive enquiry without changing clock rules.
- Focused parent runs 8/239, separate 23/38/5 lane tests, 807 full tests; canonical preflight and audit 0 errors/4 existing warnings. Parent observer 19.27s/245.37s; zero forced redundant-green time. Original archival returns, character-level collation and independently frozen prediction scoring remain open.

## 2026-12-17 — explanation coverage vs selectivity and three digital witnesses

- Find adjacent sections through actual table-of-contents/previous-section links; a third digital transcription may align verbatim and does not establish independent print lineage. A missing paragraph is a displayed-text difference, not a negative rule. Keep natal element bases, trigram mappings, stage-direction policies and limit roles distinct.
- A modern explanation's high textual overlap is not exact source reconstruction: enumerate all eligible unlisted conditions, conflicts, missing terms and counting units; retain unknowns and avoid treating unlisted source claims as negatives. A separate source-stage sequence can falsify an exact mechanistic explanation without testing astrology on people.
- Direct scan paraphrase/domain coverage now spans all 37 ordinal birth-hour occurrences; selected review is not exhaustive character collation. Editor-reported competing geometries and elemental maps remain separate from page-verified primary sources.
- Exact archival reel identification supports acquisition, not contents or clock change. Public source catalogue references only; no correspondence or personal data.
- 831 full tests, parent focused 18, lane focused 24/39/26+7/8; canonical preflight and audit 0 errors/4 existing warnings. Parent observer 13.70s/545.46s, zero forced redundant greens. No method scoring or new historical default.

## 2026-12-17 — institutional clocks and Dipper/childhood periods

- Separate application, approval, explicit implementation date, exact switch hour and demonstrated compliance. Railway reference, station-local clocks and ordinary civil clocks are distinct. A catalogue issue range allows acquisition, not a factual clock claim.
- Named source classification and ordinal splits are not date or outcome predictors. Joint/central/unknown roles are distinct. An inconsistent worked example is a literal diagnostic, not authority to silently repair a witness; missing childhood years are unresolved.
- Selected source-image checks preserve literal readings, nearby qualifications and domain meaning without extrapolating a complete collation.
- 77 focused, 840 full tests in the established virtualenv. Initial system-Python full run invalid due to missing dependencies; corrected. Observer 22.92s/796.78s, no forced redundant-green time. Use the project interpreter before full verification. No private research evidence published.

## 2026-12-17 — native archive recovery and exact time precision

- When publication search produces contradictory OCR, recover original native viewer IDs through the current collection rather than relying on stale links or OCR. Direct bilingual scan verifies number/meridian and exact separate implementation notice. Distinguish an official clock gap from a person's unknown clock basis; date-only ISO input must not silently become midnight. Use exact date/time boundary tests.
- Source-level arithmetic agreement can justify reuse of a numeric kernel, not conflation of a modern software witness with an edited historical source. Keep natal/current-year triggers and missing calendar/placement/priority conditions distinct. A same-layer candidate may disprove a literal worked fixture without establishing the fixture's original layer; later quotation is not a source correction.
- Original-image natal versus limit context may materially differ. Keep favorable and adverse modifiers tied to context and grouping; no generic strength or event scoring. Public acquisition links only, not correspondence.
- 7 focused + 278 affected + 41/41 focused, final 849 complete; audit 0 errors/4 existing warnings. Two full runs justified by material hour/minute precision change; telemetry 34.41s/760.88s, 0 redundant-green seconds.

## 2026-12-18 — independently corroborate institutional meridians and outcome granularity

- A directly read legal order can name a clock without specifying its meridian. Separate the order from a contemporary report, almanac numerical anchor and actual regional/railway implementation. Later legal correspondence can independently establish an adjacent jurisdiction's same clock jump without conflating jurisdictions.
- Source chapter labels vary; a passage-specific financial claim can differ from another passage within the same witness while agreeing with the parallel witness. Explicit month/year/decade outcome duration is not a unique temporal-coordinate formula. Preserve both favorable and adverse atoms, missing values and conflicting source claims without scores. Test the precise in-palace arm separately from expanded contact hypotheses.
- Retain the existing public/private separation and draft PR. Next source gaps and diagnostics recorded in current state.
- 7 focused, 43 affected, 858 full tests passed. Audit 0 errors/4 existing warnings. Observer 17.01s/509.53s, zero redundant-green time. No private birth records, interviews, private evidence or scores read or published.

## 2026-12-18 — complete seasonal date bounds and test competing daily cursor

- Exact effective day from original legal notice and separate company clock hour cannot be merged into a universal regional shift. A dated correspondence compared across seasonal clocks may suggest the switch instant but not literally prescribe it; distinguish relative offset, numeric base, effective day, conditional fold and observed usage. Publication bundle names may differ from printed issue metadata. Scope government orders to the jurisdiction and preserve excluded railways.
- Contemporary diary evidence cited in later scholarship can identify a local change day without establishing numerical offset or legal cessation elsewhere. Catalogue leads are not source contents.
- Continuous vs resetting lunar-day arithmetic is a genuine method candidate, not arbitrary scoring. Require actual regular-month lengths and valid day; leave intercalary and hour policy unresolved. Attribution through two modern transcriptions does not establish the original printed page or independent editions. Contact geometry reachability under an explicitly modern table is a structural result rather than an empirical event test.
- 869 full tests pass; first targeted import error corrected; 48 China, 13 transit and 5 Wang tests passed. Observer 17.18s/670.53s, zero forced redundant-green time. Audit 0 errors/4 existing warnings. No new empirical or private-record scoring.

## 2026-12-18 — separate legal clock label, offset anchor and historical natal methods

- A city decree naming another reference clock does not itself establish absolute offset. A later approximate GMT broadcast correspondence anchors nominal offset but does not logically establish earlier continuity or exact seconds. Keep the rollback claim as secondary until original newspaper is inspected; separate nominal national/administrative DST policy from actual cities and individuals.
- Publisher erratum and facsimile previews can directly recover narrow printed natal rules and validate literal day table rows. Do not treat a single bureau or partial natal group as a fully verified chart engine. A natal intercalary preference can coexist with another explicitly permitted procedure; ambiguous day-15 inclusivity and cyclic wrap remain hypotheses. Never transport natal rule into a distinct continuous transit rule without evidence. Distinguish annual current-year and natal-year coordinates.
- Branch-family classification can invert across source passages; require lexical source-local actor facts, supplied contact layer, explicit branch/geometry and distinguish six named absences from seven encounters, generic category from named list, actor from position count. Unknowns and conflicting arms survive; these atoms are not empirical predictive validity.
- Verification: 884 full; 51 China, 8 Wang, 4 Quanshu final focused/affected. Audit 0 errors/4 existing warnings. Observer 16.54s/682.80s, zero forced redundant-green time. No private data or new empirical claims.

## 2026-12-18 — primary clock records and recurrence actors

- Recover actual pages through lawful public archive viewers and exact issue manifests, not through speculative scan URLs or unverified source attribution. A prior secondary statement may become directly verified while the original order remains incomplete; keep separate nominal numerical anchors and old/new label conventions. Distinguish 23:00 from 24:00, prescribed office hours from clock changes, direct relative shifts from assumed continuity, and arithmetic fortress mean time from observed record-clock basis. Exact issue retrieval is not proof a target article exists or is absent.
- A reported natal editorial reversal is not a new general annual placement rule. Distinguish different annual actors and explicit period scopes; enumerate any/all geometry sensitivities and overlaps without treating counts as empirical results.
- Focused China 53/56 (stale assertion corrected), 8 Zi Wei; full 898 then 899 after material issue-manifest/test addition. Audit 0 errors/4 existing warnings. Parent observer 27.33s/575.89s and separate recurrence observer 0.96s/191.92s, zero forced redundant greens. No private data, correspondence or individual scores published.

## 2026-12-18 — distinguish printed table cells and independent period adjudication

- Direct numerical anchors can expose compensating discrepancies in reconstructed tables. Preserve source-verified cells separately from normalized interpolation; do not call an endpoint-matching arithmetic kernel a full table transcription. Separate monthly and daily period conventions, distinguish sign from ruling planet, and retain half-open explicit annual boundaries and missing calendar policy.
- Multiple independently evaluated periods do not imply a consistent pair judgment or transitive contact geometry. Witness-specific vocabulary is not automatically a motion or outcome classification; context-specific priority rhetoric does not identify a universal combining rule. Explicitly reject unverified cells and report unknowns, not scores.
- A masthead page-count mismatch is a precise missing-page acquisition target, not proof of absent original content. Negative bounded contents search and positive office-schedule evidence support a candidate without a new clock default. Public holdings/source links only; no correspondence.
- Focused Lilly 8 (initial source-table mismatch corrected), separate Zi Wei 8; full 915 tests passed. Audit 0 errors/4 existing warnings. Parent observer 16.54s/660.03s, no forced redundant greens; separate Zi Wei observer 0.05s/154.75s.

## 2026-12-18 — second physical copy and direct source-internal failures

- Use independently inspected physical-copy images to resolve worn digits. A large numeric discrepancy is a targeted collation trigger, not permission to silently normalize. Here 56′ initially lost a faint 4; the second microfilm corrected it. Distinguish 88 verified rows, two unknown, and 28 one-minute differences from chosen normalized scale.
- A printed table's heading does not certify all ordinal cells; preserve collision/typo-looking entries and explicit reconstruction separately. A repeated printed contact-date discrepancy can refute a common rounding algorithm without determining authorial error or predictive validity. Preserve date labels separately from elapsed minutes and calendrical conversion.
- Distinguish return-coordinate arithmetic from comparative condition scopes, and natal Moon/Sun from return Moon. Keep strength predicates independent; no inferred combining priority. Edited supplemental volume provenance must not be attributed to the earlier original; identify actual source actors and ordinal halves rather than inventing count thresholds.
- Inspect full historical diagram(s), column layout, source-local elements and polarity; exact actor-order match counts are structural, not empirical. A missing/duplicate glyph or short row must not be repaired by a neat rotation.
- Source acquisition routes and reporting/institutional time convention are not civil-clock rules. Public source/holdings links only.
- 19 final focused Lilly, 7 trajectory, 6 Xudaozang final focused, 939 full tests; audit 0 errors/4 existing warnings; parent observer 17.00s/775.13s, no forced redundant greens. Keep unresolved two glyphs and missing primary pages explicit.

## 2026-12-18 — directed contact identity and dated exception evidence

- Absence of a returning actor in a complete source chapter is meaningful: do not fill a symmetric 7×7 matrix when the print contains six directional sections. Annual snapshot contacts differ from daily passage; honor explicit named targets, retain node/fortune aspect uncertainty and qualify signed rays, stationary equality and half-open crossing bounds separately.
- A later-year trigger that names the same responsible planet must bind identity across stages, not join independent existential conditions. Repeated cusp signs are not unique house assignments; condition clauses can coexist, and literal all-planet pattern examples do not imply majority or symmetric inverse rules.
- Competing rosters can collapse under one coordinate kernel and geometry yet diverge under broader distributed scope; enumerate structural equivalences before counting candidates. Local source clauses permit events outside natal configurations, so a universal natal veto is unsupported.
- A dated printed exception from general time-reference adoption is not a conversion offset, transition day, or claim of exclusive local practice. Retain later contradictory evidence with the competing reported transition years and avoid extending a known earlier offset by assumed continuity.
- 35 Lilly and 59 China final focused tests, eight per Zi Wei lane, 972 full tests passed. One test-placement error corrected. Observer parent 17.86s/560.98s through full run, no forced redundant greens. Audit 0 errors/4 existing warnings. No private data or empirical score.
