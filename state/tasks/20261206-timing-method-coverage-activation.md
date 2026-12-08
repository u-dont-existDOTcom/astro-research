# Timing-method coverage — task-local activation receipt

**Task:** astro-research-timing-method-coverage-20261206
**Canonical repository:** u-dont-existDOTcom/astro-research
**Branch:** research/timing-method-coverage-20261206
**PR:** #54 (draft)
**Current unit:** external implementation scan and Moira 7.0.0 Kalachakra ayanamsa-option freeze (8 Dec 2026).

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

- Moira 7.0.0 source check: TheDaniel166/moira main head 57cc7e50602d109314f30d52abbfabef8d0c996e; pyproject.toml confirms version 7.0.0. Ayanamsa.ALL contains 17 names (12 base + 5 apparent star-anchor variants); kalachakra_profiles() and the discovery/OpenAPI test bind the same list. Date-derived Kalachakra uses true mode; base star anchors are astrometric, apparent variants apparent; no custom ayanamsa objects/offsets. Its UTC-to-UT1 path is EOP-first; UT1-to-TT uses direct EOP Delta-T when covered and otherwise the hybrid resolver; TT-to-TDB uses pinned NAIF LSK naif0012.tls. The Kalachakra result omits the UT1 source_mode, so a separate utc_to_ut1_with_truth receipt is required.
- Moira has two admitted Kalachakra profiles (Santhanam/BPHS longitude-row cycle and Rao 2000 continuous-row cycle). The Santhanam profile uses 46.93 longitude balance only; fixed-15 and actual-quarter formulas remain outside that profile and remain separate source arms here. Projection clocks are explicit savana_360 / julian_365.25, with no default.

## Current next action

Moira 7.0.0 ayanamsa option set is frozen for the software arm (all 17 named values, no default). Remaining private parameter work is to declare the actual ephemeris reader/version, UTC/UT1/TT/TDB/Delta-T policy, projection clock, exact birth-time source/uncertainty, location/time-zone conversion, and event coding before private scoring. Keep Moira as a comparator for the 46.93/Santhanam arm only; retain the two other balance formulas and the separate source outcome families.

- Latest validation after Moira 7.0.0 option freeze: focused BPHS tests 171 passed; full repository tests 364 passed; AstroHD unit tests 526 passed (6 optional skips) under the existing Python 3.12.3 project environment; repository audit 0 errors/4 existing warnings; canonical preflight, local Markdown links, privacy-marker scan and git diff checks passed. System Python lacked optional analysis dependencies, so the full run used the existing project virtual environment.
