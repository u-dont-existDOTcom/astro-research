# Life Patterns source-semantic adjudication v01 — 6 December 2026

## Status and scope

**Provisional textual adjudication; not independently reviewed.** This is the first source-by-source comparison of the active Ptolemy III.13, Lilly CVIII, and Human Design feature mappings. It classifies semantic relationships; it does not validate astrology, establish causal equivalence, freeze the questionnaire, or authorize participant use.

The machine-readable record is [life_patterns_source_feature_semantic_adjudication_v01.json](../../tools/astrohd/reference/research/life_patterns_source_feature_semantic_adjudication_v01.json). The reproducible builder is [build_life_patterns_source_feature_semantic_adjudication_v01.py](../../tools/astrohd/scripts/build_life_patterns_source_feature_semantic_adjudication_v01.py), with contract tests in [test_life_patterns_source_feature_semantic_adjudication_v01.py](../../tools/astrohd/tests/unit/test_life_patterns_source_feature_semantic_adjudication_v01.py).

## Results

The earlier v03 audit found **33 feature keys used by more than one active model family**, producing **67 pairwise comparisons**:

- Ptolemy–Lilly: 25
- Ptolemy–Human Design: 25
- Lilly–Human Design: 17

| Relationship | Pairwise comparisons |
|---|---:|
| Same observable core | 15 |
| Narrower observable overlap | 21 |
| Adjacent but distinct | 25 |
| Non-equivalent | 6 |
| **Total** | **67** |

“Same observable core” does not mean identical full constructs, conditions, causal theories, or predictive directions. “Narrower overlap” means a candidate question can measure one specific facet, not the entire source description. Adjacent and non-equivalent mappings must not be pooled.

## Pairwise classification

| Feature key | Ptolemy–Lilly | Ptolemy–HD | Lilly–HD | Candidate handling |
|---|---|---|---|---|
| aesthetic | Adjacent | — | — | Separate source-specific indicators |
| boasting | Same core | — | — | Narrow indicator; review and pretest first |
| change_mind | Adjacent | — | — | Separate source-specific indicators |
| cheerfulness | Same core | Same core | Same core | Narrow indicator; review and pretest first |
| compassion | Narrower overlap | Narrower overlap | Narrower overlap | Narrow indicator; review and pretest first |
| confrontation | Same core | Adjacent | Adjacent | Separate source-specific indicators |
| deception | Same core | — | — | Excluded from self-report |
| deliberation | Narrower overlap | — | — | Narrow indicator; review and pretest first |
| detail | — | Narrower overlap | — | Narrow indicator; review and pretest first |
| discussion | — | Narrower overlap | — | Narrow indicator; review and pretest first |
| eloquence | Same core | Adjacent | Adjacent | Separate source-specific indicators |
| faith_practice | — | Adjacent | — | Separate source-specific indicators |
| faultfinding | Same core | Not equivalent | Not equivalent | Separate source-specific indicators |
| firmness | — | Narrower overlap | — | Narrow indicator; review and pretest first |
| frankness | Narrower overlap | Adjacent | Adjacent | Separate source-specific indicators |
| generosity | Same core | Adjacent | Adjacent | Separate source-specific indicators |
| harshness | Narrower overlap | — | — | Narrow indicator; review and pretest first |
| inquiry | — | Narrower overlap | — | Narrow indicator; review and pretest first |
| invention | — | Narrower overlap | — | Narrow indicator; review and pretest first |
| lavish_spending | Same core | — | — | Narrow indicator; review and pretest first |
| leadership | Narrower overlap | Adjacent | Adjacent | Separate source-specific indicators |
| learning | Narrower overlap | Narrower overlap | Narrower overlap | Narrow indicator; review and pretest first |
| pleasure | Same core | Adjacent | Adjacent | Separate source-specific indicators |
| practical | — | Adjacent | — | Separate source-specific indicators |
| reflection | Narrower overlap | Narrower overlap | Narrower overlap | Narrow indicator; review and pretest first |
| reliability | Adjacent | Adjacent | Adjacent | Separate source-specific indicators |
| risk | Adjacent | Adjacent | Adjacent | Separate source-specific indicators |
| sociability | — | Adjacent | — | Separate source-specific indicators |
| solitude | Same core | Narrower overlap | Narrower overlap | Narrow indicator; review and pretest first |
| talk | Same core | Not equivalent | Not equivalent | Separate source-specific indicators |
| timidity | Same core | — | — | Narrow indicator; review and pretest first |
| trust_caution | Same core | Not equivalent | Not equivalent | Separate source-specific indicators |
| work | Narrower overlap | Adjacent | Adjacent | Separate source-specific indicators |

### Six non-equivalent bridges

- **faultfinding — PTOLEMY_HD:** HD Gate 18 concerns correcting perceived flaws in patterns or systems, with an explicitly impersonal improvement frame. Interpersonal criticism of other people is not the same behavior.
- **faultfinding — LILLY_HD:** Lilly's faultfinding/censorious theme concerns criticism of people; HD correction is framed as impersonal repair and pattern improvement. Do not pool these.
- **talk — PTOLEMY_HD:** HD Gate 56 concerns storytelling and narrative stimulation, not how much a person speaks in ordinary conversation. Narrative skill is not talkativeness.
- **talk — LILLY_HD:** Lilly's talkativeness/taciturnity and HD narrative storytelling are distinct constructs. Do not use a storytelling item as a talk-volume measure.
- **trust_caution — PTOLEMY_HD:** The cited HD 5/1 profile witness concerns practical communication, research, and concern for reputation; it does not establish generalized suspicion that others are dishonest.
- **trust_caution — LILLY_HD:** Lilly's mistrust/suspicion is an interpersonal attitude; the cited HD profile theme concerns reputation and practical communication, not generalized suspicion.

These are concrete false bridges in the existing crosswalk:

- **Faultfinding versus correction:** criticism of another person's conduct is not the same as noticing and correcting an impersonal error or flaw.
- **Talkativeness versus storytelling:** speaking a lot is not the same as telling stories or communicating experience.
- **Suspicion versus reputation-related wariness:** a concern about how one's work or reputation is perceived is not generalized suspicion that others are dishonest.

The full rationales for all 67 comparisons are retained in the JSON, including the 25 adjacent relationships.

## Condition and direction audit

The source-condition review is separate from semantic similarity:

- **Ptolemy:** 17 of the 33 active features occur in both the recorded dignified and opposite profile sets across different planetary mixtures: boasting, cheerfulness, compassion, confrontation, deception, deliberation, generosity, harshness, lavish_spending, learning, pleasure, risk, sociability, solitude, talk, trust_caution, work.
- **Lilly:** 7 occur in both strong and weak profile sets: boasting, deliberation, lavish_spending, solitude, talk, trust_caution, work.

This does **not** mean that one natal configuration simultaneously produces both descriptions. It means the same modern feature key is used in multiple source profiles and conditions. Therefore a single universal positive/negative valence cannot be inferred from the feature key. The actual planet combination, condition, source clause, and polarity must remain attached to each model prediction.

Ptolemy's introduction itself says the inquiry into character is complex: Mercury, the Moon, their configurations, rulers, signs, and other conditions contribute different kinds of testimony. The 15 planetary solitary/allied profiles are not a context-free checklist of personality traits.

Lilly's CVIII distinguishes well-affected/strong from weak/unfortunate positions, but several mapped features occur in both sets. This is a reason to preserve his exact planetary clause and condition, not to translate every strong/weak description into a simple good/bad trait score.

## Source provenance and limits

### Ptolemy

The source witness is F. E. Robbins's 1940 Loeb English translation of Tetrabiblos, Book III.13. The [LacusCurtius text](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Ptolemy/Tetrabiblos/3D%2A.html) reproduces the recorded translation. The general method is at III.13 §§ 23–33; the planetary solitary/allied descriptions are §§ 34–61; the Moon and Sun modifiers follow at §§ 62–64. The source itself requires attention to the governors' configuration, familiarity, domination/overcoming, and lunar/solar testimony. The 15 operational profile rows are therefore not a context-free trait checklist or a complete implementation of the whole source method. The Greek text was not freshly collated against a critical edition in this pass.

### Lilly

The source comparison must include both **CVII** and **CVIII**. CVII (printed pp. 534–538) determines the principal significator through the Ascendant/intercepted sign, dignity, dispositor, Mercury's conjunction or dispositor, multiple occupants, and planetary condition. CVIII (printed pp. 539–543) supplies the five planetary manners descriptions, strong/weak clauses, luminary modifiers, and examples of planetary mixtures. The CVIII adjective lists are therefore not a standalone natal personality algorithm; their meaning depends on the CVII selection and condition process.

The chapter text is available in a [printed-page transcription covering pp. 500–543](https://cdn.astmd.gr/attachments/2023/11/29/williamlilly500-543.pdf#page=41), including CVII's general rules and CVIII's planetary descriptions and mixture examples. The 1647 full-volume retype reproduces a title page stating **“The Second Edition Corrected, and Amended”** ([title-page witness](https://oss.azoth.work/mooc/pdf/c90fde4965c388fb/Christian-Astrology-1647-Digital-Version.pdf#page=1)), while The Emerald Tablet's metadata labels the 1647 text “first edition” ([chapter transcription](https://theemeraldtablet.com/books/lilly-christian-astrology-1647/book-3-chapter-108/)). The chapter excerpt itself does not include a title page. This remains an edition-witness conflict; no fresh photographic first-print collation is claimed. The existing operational map's own witness is the World Astrology typeset transcription, which labels its witness as the second edition.

### Human Design

The operational map reuses the prior complete owner-authored gate/channel/profile catalogues and selected contemporary semantic witnesses. It is not a new full first-party Ra Uru Hu text collation or all-line review. The [Human.Design gate descriptions](https://human.design/the-human-design-system/gates) explicitly say their short descriptions apply to a gate in a defined center and black/conscious. The [profile descriptions](https://human.design/the-human-design-system/profiles) are also secondary descriptions. The [Jovian Archive channel and gate pages](https://jovianarchive.com/pages/channels-in-human-design-the-life-force) provide current mechanical context, but do not convert every secondary behavioral paraphrase into a first-party construct.

Accordingly, HD direct/proxy labels remain operational mapping judgments, not empirical confidence. A rule described as direct is not a measured behavioral effect.

## Vocabulary-only exception: aspiration

The key aspiration is present in the Ptolemy-derived vocabulary and the HD archetype map, but it is **not used by a current Ptolemy III.13 profile row**. It is therefore not counted among the 33 active multi-family overlaps or 67 active pairwise comparisons. The machine-readable audit records this exception explicitly. Do not describe it as an active Ptolemy-versus-HD model overlap.

## Measurement implications

1. Keep source-specific definitions and directions. Do not pool by feature key alone.
2. For same-core or narrower-overlap pairs, a shared item is only a candidate narrow indicator. It still needs independent source review and chart-blind cognitive pretesting.
3. For adjacent or non-equivalent pairs, use distinct source-specific questions or remove the mapping from that model comparison.
4. Keep participant self-report, recalled comments, independent informant reports, blind observer tasks, and prospective diaries separate.
5. Preserve opportunity denominators, no-opportunity codes, reference periods, context, and exceptions.
6. Do not turn Ptolemy dignity or Lilly strength into a universal positive/negative trait scale.
7. The v04 item bank remains researcher-only. This adjudication does not authorize recruitment, participant administration, scoring, or confirmatory validation.

## Next gates

1. Obtain independent source-specialist review of all 33 feature records and 67 pairwise judgments.
2. Correct overclaimed mappings and preserve source alternatives.
3. Revise the 58-feature v04 candidate bank so adjacent/non-equivalent mappings have separate indicators or are excluded for the relevant family.
4. Only after separate approval, conduct chart-blind cognitive pretesting of the 63 v04 question parts.
5. Freeze source-specific coding, model eligibility, and reliability criteria before prospective validation.

No participant answers, informant identities, personal birth records, individual model scores, or private research evidence are included in this document.
