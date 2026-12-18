# Phaladeepika shifted-star periods and Nisarga: source calculation and clock

**Status:** executable generic timing arithmetic; no individual scores or predictive validation.

## Starting-star variants

[Phaladeepika, G. S. Kapoor edition, 22.15–16, pp.213–214](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf#page=213) and [V. Subrahmanya Sastri edition, scan pp.286–287](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/ocr/1621570/286) agree on three alternative inclusive counts from the natal lunar Nakshatra. Verse 15 carries forward the earlier major-period interpretations. The [Jataka Parijata XVIII.34–35 witness](https://astrofoxx.wordpress.com/wp-content/uploads/2018/11/jataka-parijata-vol-3.pdf#page=315) likewise describes the alternative seeds (text lead; OCR not used for new arithmetic). Its strength-based selection rule is not implemented here. The modern [OpenJyotish Vimsottari options documentation](https://github-wiki-see.page/m/velteyn/OpenJyotish/wiki/Vimsottari-Dasa-Options) explicitly uses these as shifted Vimshottari seeds.

| Seed | Inclusive count | Zero-based offset from natal star |
|---|---:|---:|
| Janma (reference) | 1 | 0 |
| Kshema | 4 | 3 |
| Utpanna | 5 | 4 |
| Adhana | 8 | 7 |

Use the 27-star cycle (Ashwini index zero). Reuse the previously established nine-lord Vimshottari order/weights corroborated by Phaladeepika 19.2. Kapoor p.174's explanatory table prints Venus as 10 years, while the verse translation and Sastri's translation at [scan p.229](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/ocr/1621570/229) give 20. The latter preserves the 120-year cycle; the table cell is a documented error, not a silently selected candidate.

## Balance variants and period tree

[Kapoor 19.3, pp.174–175](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf#page=174) gives a fixed divisor of 60 ghatis and separately documents the generally used measured-duration divisor and longitude approximation. Sastri's [scan pp.229–230](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/ocr/1621570/230) corroborates fixed 60 and specifies twelve-month conversion.

Four remaining-fraction arms for each starting seed:

- fixed 60: remaining natal-star transit ghatis divided by 60;
- actual duration: remaining transit divided by measured entire natal-star transit;
- angular: fraction of the equal-angle natal star not yet crossed;
- full opening period: no reduction, a separately documented modern software comparison.

The first two reuse actual lunar ingress/egress from the existing MoonCrossings bridge. The offset chooses a new opening lord; applying the natal remaining fraction to that lord is an explicit composition of 22.16 with 19.3 or the later comparator, not a newly asserted historical balance formula. No future target-star transit is substituted. A literal fixed-60 fraction above one is retained as an unavailable arm, not capped. The invented Punarvasu example with 20 remaining ghatis reproduces 16/3 years for the Janma fixed-divisor arm; with a 72-ghati total, measured duration gives 40/9 years instead.

The generic [calculator](../../tools/timing_tests/phaladeepika_nakshatra_nisarga.py) preserves complete major periods including the elapsed portion before age zero. For nested periods, [21.1–2, Kapoor p.196](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf#page=196) gives parent-lord-first ordering and parent duration multiplied by child weight/120. The source's Venus/Sun example has one year at the second level and 18 days at the third level on a 360-day conversion. Birth-clipped children retain their full coordinates; prebirth children are not observations. No subperiod is recalculated from the visible remainder.

## Nisarga (Naisargika)

[22.17, Kapoor p.214](https://www.panchanga.lv/wp-content/uploads/2020/06/Phaladipika_Shri-Mantreswara.pdf#page=214), [Sastri scan p.287](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/ocr/1621570/287) and [Brihat Jataka 8.9, Sanskrit with Neely translation](https://www.wisdomlib.org/hinduism/book/brihat-jataka-by-varahamihira-sanskrit-english/d/doc1501695.html) agree on the fixed sequence:

| Lord | Years | Source age interval |
|---|---:|---|
| Moon | 1 | 0–1 |
| Mars | 2 | 1–3 |
| Mercury | 9 | 3–12 |
| Venus | 20 | 12–32 |
| Jupiter | 18 | 32–50 |
| Sun | 20 | 50–70 |
| Saturn | 50 | 70–120 |

Half-open intervals; no assertion that the last boundary is a person's lifespan. The seven periods have no natal seed and thus supply an important age-only baseline rather than chart-specific evidence. Sastri/Neely place the disputed Yavana Lagna period after the sequence; Kapoor renders it within Saturn's allocation. No duration for that separate Lagna component was established; do not subtract, extend or recycle periods by guesswork. Chart-conditioned planetary judgment and the BPHS-specific strength-based alternative are separate future research, not folded into the fixed age schedule.

Brihat Jataka 8.9, Iyer edition [p.86 and commentary](https://www.rarebooksocietyofindia.org/book_archive/196174216674_10151670519936675.pdf#page=130), describes prosperity when natural and ordinary periods coincide; the note allows ordinary subperiods too. The same-lord intersection is an explicit executable reading of coincidence, at major or subperiod level separately. It does not convert general prosperity to a particular event. It must use a common clock and preserve the unconditioned age-only baseline. No individual mortality or lifespan interpretation is implemented.

## Actual solar-year clock

[Phaladeepika 19.4, Sastri scan p.230](https://www.wisdomlib.org/hinduism/book/phaladeepika-by-mantreswara-text-and-translation/ocr/1621570/230) specifies the natal Sun's zodiac position as the recurring yearly boundary for the lunar-star period system. This is distinct from either fixed 360-day or fixed 365.25-day projection. The generic [return clock](../../tools/timing_tests/phaladeepika_solar_year.py) accepts a declared solar-longitude provider, brackets each forward return, and linearly subdivides the actual containing solar year for fractional source ages. The within-year interpolation is an explicit engineering reading; tropical versus sidereal zodiac frame must be supplied, not inferred. No extrapolation beyond the computed return boundaries and no prebirth clock projection. Clip visible ages only after full-parent arithmetic.

## Verification

- [Twelve focused regressions](../../tests/test_phaladeepika_nakshatra_nisarga.py) cover all 27 starting stars and wrap, alternative fractions, explicit invalid literal fractions, exact parent/subperiod partition, both worked examples, finite natural sequence, natural/ordinary intersections, and uniform/nonuniform solar return clocks.
- Independent implementation comparison to the pre-existing `engine/astro_engine.py` Janma angular calculation: 162 invented longitude/clock combinations (three interior positions per star, both fixed clocks), every 10 MD, 90 AD and 810 PD coordinate agreed within 2e-8 days. This establishes backward calculation parity, not predictive validation.
- Live Moira release environment smoke on invented UTC epoch J2000: three actual tropical returns (365.24054545, 365.24492640, 365.24217964 days) and three Lahiri returns (365.25365209, 365.25854158, 365.25618463 days). Maximum solar-longitude residual below 7e-9 degrees, and fractional-year projection within the correct bracket. This is provider/root consistency, not an independent ephemeris validation.

Next: bind the nine-lord outcome clauses of Phaladeepika 19 and 21, with placement conditions and source-witness alternatives separated; resolve the separate 22.11 mnemonic school and subperiod start policy. Keep all individual evidence private and genuinely unused-outcome validation separate.
