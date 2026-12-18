# Lilly's original competing primary direction keys and printed-table audit

## Source scope

William Lilly, *Christian Astrology* (1647), Book III ch. CLXVI. Directly inspected the [Wellcome copy](https://wellcomecollection.org/works/s7z7c46y) at pp [708](https://iiif.wellcomecollection.org/image/b30338724_0742.jp2/full/1600,/0/default.jpg), [709](https://iiif.wellcomecollection.org/image/b30338724_0743.jp2/full/1600,/0/default.jpg), [710](https://iiif.wellcomecollection.org/image/b30338724_0744.jp2/full/1600,/0/default.jpg), [711](https://iiif.wellcomecollection.org/image/b30338724_0745.jp2/full/1600,/0/default.jpg), [712](https://iiif.wellcomecollection.org/image/b30338724_0746.jp2/full/1600,/0/default.jpg), [713](https://iiif.wellcomecollection.org/image/b30338724_0747.jp2/full/1600,/0/default.jpg), [714](https://iiif.wellcomecollection.org/image/b30338724_0748.jp2/full/3000,/0/default.jpg), [715](https://iiif.wellcomecollection.org/image/b30338724_0749.jp2/full/1600,/0/default.jpg), [767](https://iiif.wellcomecollection.org/image/b30338724_0801.jp2/full/1600,/0/default.jpg), [780](https://iiif.wellcomecollection.org/image/b30338724_0814.jp2/full/1600,/0/default.jpg). Prose read via OCR and checked against [chapter 166 digital text](https://theemeraldtablet.com/books/lilly-christian-astrology-1647/book-3-chapter-166/); numerical tables read from original images. Independently collated p713/p714 against 1647 [EEBO microfilm](https://archive.org/details/bim_early-english-books-1641-1700_christian-astrology-_lilly-william_1647), [leaf 744](https://iiif.archive.org/iiif/bim_early-english-books-1641-1700_christian-astrology-_lilly-william_1647$744/full/2400,/0/default.jpg), [leaf 745](https://iiif.archive.org/iiif/bim_early-english-books-1641-1700_christian-astrology-_lilly-william_1647$745/full/2400,/0/default.jpg). No modern image is reproduced. Compare Rumen Kolev's [historical primary directions review](https://babylonianastrology.com/downloads/Lilly1.pdf), pp14–16, which distinguishes geometry and three keys; this work independently checks a finite printed table rather than relying on retrospectively fitted examples. Existing modern `pd_arcs` and `pd` in [techniques](../../tools/timing_tests/techniques.py) use modern equatorial geometry and tropical-year scale with 0.98564733°/year default. They are **not** changed by this source audit.

## Three keys and source geometry

Chapter 166 identifies three opinions. Lilly expresses preference for Naibod where time permits, and uses the simpler Ptolemaic key otherwise; his preference is not evidence of predictive superiority.

- Ptolemy (pp708–709): equatorial degree per year; five arcminutes per nominal month, six days per remaining arcminute. Explicitly oblique ascension (OA) for Ascendant and right ascension (RA) for Midheaven. Keep nominal year/month/day components apart from actual calendar dates.
- Maginus (pp709–712): annual key from the Sun's equatorial RA difference from birth to the next day at the same hour, using apparent diurnal motion, not OA or lunar/sun relative displacement. Forward modular subtraction is a mathematical extension for wrap, not a newly solved ephemeris. The printed example RA difference is 54′; a separate reference table has 31 degree rows across twelve signs (372 cells). p711 rounds to next degree only for **more** than 30′; seconds may explicitly be omitted. Collated only 26 cells: all 12 sign starts, all 12 30° endpoints, Libra 6° = 54′21″ and 7° = 54′25″. All twelve adjacent boundary values agree, but keep both printed rows. At 6°37′ Libra lookup yields 54′25″ or truncated 54′. No interpolation or general 372-cell recovery claimed.
- Naibod (pp713–715): literal degree table gives years/days/hours; minute table gives days/hours. Add raw entries, then carry at 24h/day and **365 days/year**, as explicitly demonstrated. A distinct constant-key candidate uses 59′8″ per year and an explicit year-unit choice, not silent substitution for printed cells.

p767's explicit instruction adds 360° to the promittor's OA when necessary for subtraction. p780 Fortune directions have oblique descension column; all eighteen printed arcs differ from the OD values by a common base (verified from the full column). Its note attributes a reverse subtraction convention to some practitioners. The generic helper implements forward and converse differences of **supplied coordinates in one equatorial family**, normalizing modulo 360°, not a shortest-distance convention or a full solver. It does not reconstruct spherical geometry of nonangular significators or convert any ecliptic zodiacal aspect into a promittor. The historic converse label here is not assumed synonymous with every modern converse definition.

## Source arithmetic conflicts, not repaired by expectation

p712 prints two examples, 11°55′ and 19°52′, with truncated key 54′ per nominal year. The whole-year quotient is correctly 13 and 22; the cumulative table holds 11°42′ and 19°48′. Instead of subtracting those accumulated arcs from the target, the prose uses their trailing 42′ and 48′ as remainder, yielding reported 284 and 324 days at the stated nominal 6d18h per minute. Actual remainder is 13′ and 4′; using the identical stated minute multiplier gives 87d18h and 27d. Exact fractional years (715/54, 1192/54) remain a separate arithmetic comparison. This explains a concrete inconsistency without claiming to know the author's intended correction or extending the erroneous worked example as the general algorithm.

Both exact printed Naibod prose examples independently reproduce: 11°55′ → 12y33d14h; 19°52′ → 20y57d21h. Their direction ages are printed public computation examples, not observed outcomes.

## 149/150 printed Naibod cells and competing time units

p713: all 90 degree rows legible; both copies agree on e.g. 80° → 81y62d24h, non-normalized. p714: EEBO clarifies rows 25, 27–30, 41, 44, 48, 50, 52; the Wellcome bottom-left index/row is damaged or discrepant. In both copies the middle day digit at 39′ is too faint for decisive reading; retain unknown (candidate visual reading 2?0d21h). No interpolation into the raw table. 59/60 minute rows usable across the two copies. Both agree on 8′ = 44d10h and 60′ = 374d14h; 30′ = 185d4h directly legible in EEBO. The raw 60′ row is never used instead of degree 1 in normalized degrees/minutes decomposition.

A constant key of 59′8″ (3548 arcseconds per year; source mean-Sun motion stated in Book I) and nearest-hour half-up compare as follows. Raw degree age interpreted using 365.25-day year units yields 73 exact, 16 one hour lower and one hour higher. Using 365-day units yields 14 exact, 22 +1h, 16 +2h, 12 +3h, 12 +4h, 10 +5h, 4 +6h. Thus the *construction* matches the 365.25-day comparator much more closely, even though separate-table composition explicitly carries at 365 days. Neither result supplies an exact formula: intersecting all 90 nearest-hour slope constraints yields an empty interval under either year unit. At quarter-day year construction, lower bound is set by row 85 and upper by 38 (approximately 8894.47647 vs 8894.46053 hours/degree). No single exact linear slope under that rounding convention reproduces every degree cell.

For p714 minutes against the 365.25-day nearest-hour formula: 50 equal, six −1h, three larger discrepancies (8′ −120h, 30′ −3h, 60′ +96h), and 39′ unknown. Literal table and computed key are competing numerical candidates. Do not silently repair the anomalies or convert the nominal age directly to an actual historical civil calendar.

## Worked-table reproduction

All 26 arc-age rows p767 and all 18 p780 directly read from scans (only public arc and age values transcribed; no birth coordinates, times, or person outcomes). Literal degree/minute composition with 365-day carry exactly reproduces 37/44. Residuals are printed minus computed in nominal hours:

| Page, row | Arc | Printed − literal hour residual |
|---|---|---:|
| 767, 17 | 48°30′ | +3 |
| 767, 20 | 49°12′ | −128 |
| 767, 22 | 50°30′ | +3 |
| 767, 26 | 52°07′ | +5 |
| 780, 1 | 53°19′ | +480 |
| 780, 12 | 64°11′ | −2 |
| 780, 14 | 66°13′ | −2394 |

p767 row 1 (39°30′) reproduces the table's anomalous 30′ cell, while rows 17 and 22 instead differ by +3h (the ideal rounded minute value). One correction does not explain all worked rows; no preferred mechanism or typographical cause assigned. 14 other direction-table pages pp765–779 have not been collated in full. The [previous concurrence candidate](lilly-direction-concurrence-20261218.md) remains separate.

[Source-local implementation](../../tools/timing_tests/lilly_primary_direction_keys.py); [tests](../../tests/test_lilly_primary_direction_keys.py). These numerical diagnostics are not a complete primary direction engine, a source-specific outcome model, or evidence of astrological predictive validity.
