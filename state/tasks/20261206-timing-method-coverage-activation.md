# Timing-method coverage — task-local activation receipt

**Task:** astro-research-timing-method-coverage-20261206
**Canonical repository:** u-dont-existDOTcom/astro-research
**Branch:** research/timing-method-coverage-20261206
**PR:** #54 (draft)
**Current unit:** clause-level outcome concordance and Apsavya rule source correction (8 Dec 2026).

## Owner goal and boundaries

Continue broad source-defined astrology timing-method coverage without scoring personal event histories before source rules and parameters are frozen. Public artifacts may contain source-derived method descriptions, generic calculation code, short paraphrases, neutral event-domain tags and synthetic tests. They must not contain private birth records, interviews, event histories, correspondence, individual scores or forecasts.

## Activated operating rules

- Canonical repository preflight before every write; do not write to archived humandesign.
- Preserve source witness, edition, printed page and chapter-numbering variants; do not reconcile variants by event fit.
- Distinguish literal source wording, translation, proposed emendation, mechanical mapping and analyst-created event-domain coding.
- Retain repeated sign/planet occurrences; do not deduplicate or silently assign one repeated lord to one sign.
- Map individual outcome clauses, not whole numbered Sanskrit verses, to Amsa groups. Amsa markers may occur mid-verse; preserve clause coordinates and marker position.
- Keep separate witnesses and their chapter numbering explicit: Goud/VedicPupil/ELS Chapter 64 Antardasha outcomes; Pramana labels the same 58-verse family Chapter 65; VedicPupil Chapter 65 is a distinct 32-verse/108-clause Navamsha Dasha witness; Goud Chapter 65 is the separate 108-slot Rasi-Dasha-in-Amsa family.
- Chapter 46 defines Apsavya sequence orientation; Chapter 64 vv.56–58 define result interpretation. Never attribute the outcome modifier to Chapter 46 or reverse an already-Apsavya sequence twice.
- Public tests use synthetic or source-published examples only. Personal validation remains in the authorized private store.
- Keep the current exclusive task lock and PR #54 branch; preserve unrelated open work.

## Source/work receipts

- Goud Subhakrishna Volume II scan: 552 PDF pages, 11,872,488 bytes, SHA-256 ad7172b615568eb812961c71cff352f354c5676b955bc34cfcfdcf431404cd45. Chapter 64 tables pp.799–824; Antardasha outcomes pp.825–833; Apsavya note p.834; Chapter 65 Rasi-Dasha-in-Amsa outcomes pp.835–841.
- VedicPupil and EnjoyLearningSanskrit label the 58-verse Kalachakra Antardasha family Chapter 64. Pramana labels the same Sanskrit family Chapter 65. VedicPupil Chapter 65 is a separate 32-verse/108-clause Navamsha Dasha outcome witness. Its Amsa markers can occur mid-verse; all twelve nine-sign runs align with Goud once v.65.6 is read as Vṛṣa/Taurus and the Mṛga/Capricorn marker is placed at v.65.26.
- Completed: 12 Chapter64 Amsa tables mapped to eight sequence templates; 16 Chapter46 rows and eight Apsavya reversals; separate 46.89 Purna Ayu from the 46.90–93 Dasha-row total; 58 Chapter64 outcome clauses across 54 numbered verses; 108 Goud Chapter65 Rasi-Dasha clauses; 108 VedicPupil Chapter65 Navamsha Dasha clauses with 12 marker coordinates, including five mid-verse boundaries; 26 VedicPupil/Goud clause wording variants retained.
- Preserved unresolved: v.6 Sun-clause Amsa assignment (primary Taurus carry-forward; ELS Gemini alternative); Capricorn-Amsa Sun outcome not stated in vv.41–44; separate Saturn verses 41/44 with unresolved Capricorn/Aquarius occurrence assignment; v.25 bandhu/budha; v.38 indu/induja; remaining Goud/VedicPupil wording variants; three balance methods; Apsavya modifier.

## Current next action

Finish source freeze by preserving the Chapter 64 v.6 clause-level Amsa alternative, the unstated Capricorn Sun outcome, the two distinct Saturn results, and the v.25/v.38 textual alternatives. The Goud/VedicPupil Chapter 65 clause-level sequence concordance is complete; all 108 clause coordinates and 12 Amsa boundaries are explicit; retain all 26 wording variants. Then freeze the three balance methods and Apsavya modifier before any private event scoring.

- Latest validation: focused BPHS tests 162 passed; full repository tests 355 passed under the Python 3.12 project virtual environment; audit 0 errors and 4 existing warnings; local Markdown links and privacy marker scan passed.
