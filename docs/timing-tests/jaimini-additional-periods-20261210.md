# Navamsa, Kendradi, Drig and Lagnadi — bounded source calculations

Status: generic public-source arithmetic, not individual-event prediction, personal fit or independent validation. Extends the existing [Jaimini calculation layer](jaimini-sign-periods-20261209.md). Code: [jaimini_additional_periods.py](../../tools/timing_tests/jaimini_additional_periods.py). Use the original sign period and source witness identities, not one silently combined model.

## Source witnesses

- [Jaimini Sutras, B. Suryanarain Rao / B. V. Raman, 1949, 2.3.1–4](https://www.ebharatisampat.in/pdfs/ebharati-pdf-1619416068Jaimini-Sutras-Suryanarain-Rao-1949.pdf#page=181), printed pp.169–170: nine-year Navamsa, even ascendant Abhimukha commentary, and distinct Sthira calculation. Searchable PDF text checked; screenshot requests for these pages failed, so the printed glyphs were not independently visually verified. [Secondary comparison](https://www.scienceoflight.net/science-of-light-course/classical-vedic-astrology/parashara-and-jaimini-2/).
- [BPHS 46.175–190 Sanskrit/translation](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/) and [grouped English translation](https://divyachadhava.com/en/sanatan-sahitya/bphs-chapter-46-dashas-of-grahas): Kendradi, Drig, Lagnadi. The ELS English interpretation of 185–186 refers to lords/planetary aspects and fixed signs; the sign-aspect reading and Sthira comparison are supported by the Sanskrit and grouped English witness. Do not treat the English witnesses as independent primary recensions.
- P. V. R. Narasimha Rao, [Vedic Astrology: An Integrated Approach, Ch.19](https://storage.yandexcloud.net/j108/library/rptviqw0/P.V.R._Narasimha_Rao_-_Vedic_Astrology_-_An_Integrated_Approach.pdf#page=234), printed pp.226–227 (PDF indices 233–234); both page images inspected. [Author-hosted edition, Ch.21](https://www.vedicastrologer.org/articles/vedic_astro_textbook.pdf#page=279), printed pp.267–268 (PDF indices 278–279), both images inspected. Only sign-order examples used, not any example person's data.
- [2005 Rao/Rath discussion of Drig](https://jyotish-blog.blogspot.com/2005/08/parasaras-teachings-on-drigdasa.html): explicit classical versus modern direction dispute, dual-Lagna repair and unresolved duration interpretation. This is later commentarial evidence, not proof the repair occurs in the classical verse.

## Navamsa — JUS 2.3.1–2

Odd ordinal sign ascendant begins at itself. Even ordinal sign ascendant uses Abhimukha, from Rao's commentary: inclusive eighth from movable, sixth from fixed, seventh from dual. Zero-based offsets are 7/5/6. Each sign has nine source years; 12 occurrences. This is a Rasi period system called Navamsa, not automatic use of the D9 ascendant. Keep the nine indexed one-year parts as an explicit equal-part arithmetic reading of the note; no child sign sequence claimed.

The inspected sutras and commentary settle the seed and nine-year length more clearly than the complete progression. Three labeled straight-order sensitivities are implemented: always forward, direction from Lagna ordinal parity, direction from selected seed ordinal parity. None is asserted as the sole complete historical progression. E.g. Cancer's Abhimukha is Aquarius: the latter two direction conventions differ.

## Kendradi — BPHS 46.175–177 and Rao 19

Supply the selected stronger Lagna/seventh seed (existing bounded strength comparator can retain ties) or the explicitly supplied Atmakaraka placement. Three groups of four: angular, succedent, cadent. In Rao's Lagna variant, traverse from seed using ordinary odd/even direction, not odd-footed; Saturn in seed gives forward, Ketu reverses. Simultaneous Saturn/Ketu retain both labeled alternatives instead of choosing a priority. Atmakaraka extension uses explicit AK sign direction and no unverified exception rule.

BPHS 175 calls for strength ordering, whereas Rao 19.2 provides sequential house-group order. Retain both house-order and caller-supplied strength-rank, seed-first arms. Enumerate all tied orders within each group (higher supplied integer rank means stronger); no result-dependent tiebreak. Seed-first within the angular group is a bounded interpretation, not a completed strength hierarchy. Each period uses the exact sign-specific years and selected lord of one coherent Chara realization. No planetary Kendradi Graha/Moola calculation claimed. Source theme of material prosperity in Rao remains a broad domain lead; no validated event-specific rule here.

Worked sequence checks reproduce the published Gemini forward and Taurus reverse groups, using only generic zodiac geometry.

## Drig — BPHS 46.185–187 and modern variants

Start at ninth, then the other three signs that receive its Rasi aspect. Repeat from tenth and eleventh. Use sign aspects, not degree or planetary aspects. Three direction arms:
- BPHS 187 ordinal reading: reverse for movable, forward for fixed, forward for odd dual and reverse for even dual.
- Rao textbook Ch.21: odd-footed forward, even-footed reverse for each anchor.
- Rao 2005 reversed-dual local reading: movable/fixed as in BPHS, but the discussion's prose and worked Virgo example reverse the dual-sign rule relative to its own literal verse gloss. Preserve both rather than erase this internal contradiction.

The literal 9/10/11 anchors contain a repeated-sign defect if a twelve-unique-sign cycle is assumed: for all four dual ascendants, exactly ten distinct signs appear in twelve occurrences, with two omitted and two repeated. For non-dual ascendants, all twelve are present. The Rath correction discussed in 2005 changes anchors to 9/8/7 for dual ascendants only and restores all twelve. Both are executable. No automatic deduplication or hidden insertion of missing signs; every repeated sign keeps its own occurrence path.

Length alternatives: BPHS 186's Sthira-like comparison gives a bounded 7/8/9-year-by-modality reading; Rao textbook 21.2 gives Narayana/Chara-like supplied sign durations. The 2005 discussion explicitly recognizes the duration ambiguity. Keep order and duration axes separate and record their composition, not a claim of unique combined source authority. The Libra-ascendant sequence in Rao's Example 80 is checked without using the example chart or person. Rao's spiritual-practice interpretation is a research lead, not an individual prediction.

## Lagnadi — BPHS 46.188–190

Grouped English witness scales elapsed lunar mansion time by twelve signs and adds that displacement to Lagna longitude. Implement exact rational shift y = (Lagna + 360*f) mod 360, f in [0,1). First sign is floor(y/30), first period elapsed fraction is (y mod 30)/30; progression ordinary odd/even from the shifted sign. First full period begins at negative elapsed fraction times its full supplied duration, so later subdivision need not restart at zero.

Two explicit input readings: measured time fraction between the enclosing lunar mansion crossings, and angular fraction as an engineering proxy. Reuse the existing numerically bracketed Moon-crossing helper and validate its ordering. Fractions are exact relative to supplied numerical boundaries, not a claim of exact astronomical ephemeris. The ELS translation is less clear about mansion input; the measured-mansion arm follows the grouped English, not a fully resolved independent Sanskrit reading.

The inspected passage does not uniquely fix every sign-year weight; caller supplies twelve positive weights, rather than claiming Chara or equal years are uniquely prescribed. The smoke uses a declared Chara table as an experimental composition. No next-cycle extrapolation.

## Verification and remaining gaps

Ten new focused regression tests: all 12 ascendant seed coordinates and 36 Navamsa progressions; all 36 Drig anchor/direction combinations; all 72 literal/repaired group sequences and both durations; repeated occurrence paths, worked sign orders, strength ties, simultaneous exceptions, exact partial first period and longitude wrap, measured/angle bridge and invalid-input rejection.

Executed generic astronomy smoke using Moira 7.0.0, artificial J2000 noon UTC, zero latitude/longitude, origin offsets 0/17/61/113 days in Lahiri/Raman, mean nodes. Eight settings, one declared Chara realization per setting. No personal input or event labels. Exact finite occurrence continuity and child partition boundaries checked:

| Layer | Executed |
|---|---:|
| Navamsa schedules | 24 |
| Nine-part Navamsa partitions | 288 |
| Drig schedules | 96 |
| Of which contain repeated signs | 12 |
| Kendradi schedules | 32 |
| Lagnadi schedules | 16 |
| Lagnadi measured/angle seed pairs | 8 |

Total 168 schedules (separate parameter arms, not independent observations). The measured/angle Lagnadi seed coordinates differed by 0.1064824–0.6728067 degrees; none crossed a seed-sign boundary on these eight cases. Synthetic all-Lagna checks cover the repeated-sign geometry not sampled by these few epochs. No empirical accuracy or predictive claim.

Do not route repeated Drig cycles through the previous outcome adapter that requires twelve distinct signs. Each occurrence can be bound individually if a later, explicitly source-labeled outcome composition is frozen. Complete Bala/AK/Brahma selection, Navamsa progression, Lagnadi duration witnesses and specific outcome mappings remain open. Mandooka/Trikuta progression (46.179–180) and Karaka/Graha alternatives (175–178) still require source work; the grouped English Mandooka count is not a sufficiently unambiguous twelve-sign sequence to guess. The remaining Chinese Zi Wei annual-star and civil-age work is the next distinct source family, not contingent on resolving every Jaimini variant. Earlier private-operation blockers unchanged; no retry/reroute. Public files contain no personal evidence.
