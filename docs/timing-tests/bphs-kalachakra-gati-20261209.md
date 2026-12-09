# BPHS Kalachakra Gati timing: distinct two-wheel outcome family

**Status:** source-bounded, executable retrospective candidate. No individual prediction or proof of predictive validity.

## Source collation

The Sanskrit witness at [BPHS 46.96–111](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/) and the [English chapter rendering](https://divyachadhava.com/en/sanatan-sahitya/bphs-chapter-46-dashas-of-grahas) agree that named irregular movements receive distinct results. Both describe frog, monkey and lion movements. The [Jataka Parijata 17.89–91 witness](https://vedicpupil.in/library/jataka-parijata-book-by-vaidyanatha/kalacakradash-ch17/89) and [modern worked sequence explanation](https://astroveda.wikidot.com/kalachakra-dasa) also distinguish these classes.

This is a separate Chapter 46 major-Dasha outcome family, **not** a substitute for the unresolved reverse-wheel Chapter 64 Antardasha or Chapter 65 event-clause binding. The orientation-specific outcome verses 101–108 explicitly cover both Savya and Apsavya; there is no need to invent a reverse-case event mapping for these verses.

### Occurrence identity and conflicting readings

- The named frog pairs are Virgo/Cancer and Leo/Gemini (99), and lion pairs Pisces/Scorpio and Sagittarius/Aries (100). The Sanskrit pairs permit the reverse directions; the English examples usually give one direction. The modern explanation explicitly distinguishes both directions.
- Cancer/Leo is the named monkey pair, but it also occurs as a normal progression in ordinary rows. Classify it only in the six row occurrences that belong to the reversed local sequence, following the worked sequence explanation. Do not classify all zodiacal one-sign reversals or all Cancer/Leo pairs as special.
- General outcomes in 101–108 are orientation-specific. The additional transitions in 109–111 are ordered pairs: do not silently reverse their outcome clauses when reversing the row.
- There is a material textual/translation disagreement in 110: the Sanskrit has Cancer to Leo, whereas the English rendering gives Leo to Cancer. Keep both in the corresponding witness arms. Verse 108's Sanskrit/ELS mentions loss of rank, while the English witness renders loss of dwelling; keep distinct domain tags. Verse 107's father's loss/destruction wording versus distress remains ambiguous, not an exact realized event. Verse 106 differs in description of harm to children. Fear/danger language is not converted into confirmed injury or loss.
- The two outcome witnesses use one shared period arithmetic. They are sensitivity arms, not statistically independent methods.

The machine-readable clause registry in the module records 13 clause groups covering 101–111 (109 and 110 each split into two, and 111's specific transition kept separately from its occupant-nature modifier). Source event semantics are kept separate from permissive broad-domain tags. The latter can match thematic overlap without demonstrating that the same event or direction was predicted. The occupancy modifier in 111 and direction/travel rules in 112 onward are withheld; they require separate inputs and coding. No individual lifespan inference is supported.

### Timing and uncertain conventions

The primary arithmetic is the existing nine-period BPHS fixed-row cycle. A period receives the Gati of its incoming registered occurrence. The module validates all nine occurrences, signs, chronology and continuity, not merely zodiacal distance.

Explicit candidate choices:
1. Exclude row-wrap transitions or admit them if they have a named pair. The source's rotated nine-period birth window permits a wrap, but whether the same special-transition outcomes govern that engineering join remains a sensitivity.
2. Censor the first birth-clipped period's incoming transition, or infer its nominal predecessor in the registered row. The latter is an explicitly hypothetical prebirth-entry convention.
3. Use the Sanskrit/ELS or English witness's outcome tags and directed clauses.

The destination major period is the active interval, following the English rendering's Dasha-result wording; no fitted number of days around the entry and no substitution of Antardasha intervals. Unclassified transitions mean no asserted Gati outcome, not an assertion that no event can happen.

## Implementation and verification

- [Module](../../tools/timing_tests/bphs_kalachakra_gati.py)
- [Synthetic tests](../../tests/test_bphs_kalachakra_gati.py)

Tests cover all 16 rows and 144 rotations, paired reverse classification, ordinary-versus-special Cancer/Leo steps, both wrap and birth policies, ordered verse directions, witness differences and invalid schedules. Existing Chapter 64/65 scorer is unchanged. The interval interface is compatible with the generic fractional-day exposure scorer. Any personal chronology coding, schedule generation or comparisons must occur privately under a separately frozen protocol.
