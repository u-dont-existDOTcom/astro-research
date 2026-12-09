# Phaladeepika 22: two Kalachakra schools and a new first-period rule

## Direct source collation

Mantreswara's *Phaladeepika*, Chapter 22, in G. S. Kapoor's English translation and commentary, [printed pp.209–214](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf#page=209), was inspected page by page. Cross-check: [Sanskrit verses 1–15](https://kundalivigyan.com/phaladeepika/22-kalchakra-dasha), including 10–13.

- Verses 1–3 allocate the same seven planetary year weights as BPHS, but define alternating three-Nakshatra groups of twelve padas. In the first triad the sign assignment is Aries through Pisces; in the second it is Scorpio through Leo, Cancer through Aries, Pisces through Sagittarius. Repeat the alternating triads. Kapoor's labels call the former Apasavya and the latter Savya, opposite to the BPHS row convention used in this repository. Preserve the actual sequences, not ambiguous labels.
- Verses 5–9 list the nine-sign mnemonic rows. Comparison with the BPHS registry finds a material printed difference in Bharani pada 3: Kapoor p.211 gives Sagittarius as the ninth sign instead of Virgo. The printed row totals 84 years rather than the expected 83 of v.14. Preserve the difference as a likely table/translation error, not a silently selected prediction variant; independent mnemonic decoding or another reliable edition is required to resolve it.
- Verse 10 reports one school's initial Dasha based on the time remaining in the natal Moon's pada, scaled by the years of the sign's own lord, followed by the natural pada order described earlier. It is not the same as the BPHS method allocating elapsed fraction to the full nine-period row.
- Verse 11 expressly identifies another school's mnemonic sequence rule. Its period ordering remains distinct; do not assume verse 10's balance formula belongs to verse 11. Verse 13 gives the proportional subperiod length from a mnemonic row's sign weight, parent years and row total. The exact first-subperiod/start rotation must still be collated.
- Verse 12 gives a separate generic adverse-transition statement for the three special junction classes. It does not supply the event-specific BPHS 46.101–111 clauses. Verse 15–16 records additional Utpanna, Adhana and Kshema starting Nakshatras; verse 17 gives Nisarga planetary period lengths. These are new source leads for later coverage, not implemented or scored in this pass.

## Executable distinct candidate

The generic [verse-10 pada-order calculator](../../tools/timing_tests/phaladeepika_kalachakra.py) implements the two explicit mappings, alternating triads, all 108 starting padas and the first-period balance. The time-fraction input is explicit; a longitude-based fraction is an engineering sensitivity, not the verse's literal time calculation. A caller supplies the duration convention; the code does not choose between a nominal equal-time pada and actual astronomical crossing times. Continuing beyond the last zodiac pada is not fixed by the inspected passage: stopping and repeating are explicit separate policies. No forced wrapping, individual lifespan estimate, event outcome binding or private scoring.

For an invented example, the first Ashwini pada at half elapsed yields 3.5 remaining years in Aries, followed by full 16-year Taurus, 9-year Gemini and 21-year Cancer periods. The BPHS row-total calculation would instead allocate 50 elapsed years across the first nine-sign row. These are genuinely different timing calculations.

[Synthetic tests](../../tests/test_phaladeepika_kalachakra.py) verify all 108 starting padas, time-fraction arithmetic, exact angular boundaries, sequence reversal and explicit wrap choices.

## Reverse-wheel source acquisition lead

Girish Chand Sharma's 2006 English BPHS, volume II, chapter 66, pp.472–497, explicitly lists separate tables for both wheels and illustrative horoscopes in the [chapter contents](https://www.wisdomlib.org/shop/books/jyotisha/brihat-parashara-hora-shastra/doc234240.html) and [publisher-distributor contents](https://www.exoticindia.com/book/details/maharishi-parasara-s-brihat-parasara-hora-sastra-compendium-in-vedic-astrology-two-volumes-idj549/). Chapter 67 pp.498–504 lists the Navamsa-sign outcomes.

The accessible [OCR preview](https://www.scribd.com/document/583888418/Brihat-Parasara-Hora-Sastra-With-English-Translation-Girish-Chand-Sharma-Volume-2) confirms the chapter boundary and visible tables numbered 34 and 35 around pp.475–482, but the table OCR is too corrupted to identify all entries reliably. Obtain a legible authorized page image/edition before transcribing. This is a promising primary-edition lead for reverse-wheel *calculation*; it does not yet resolve particular Chapter 64/65 outcome-to-Amsa assignments or friendship overrides. No additional reverse-wheel event interpretation is admitted on this basis.

**Follow-up:** the [shifted-star, Nisarga and solar-year module](phaladeepika-shifted-stars-nisarga-20261209.md) now implements 22.15–17 timing arithmetic and explicit 19.3–4 balance/clock variants. No personal scoring.
