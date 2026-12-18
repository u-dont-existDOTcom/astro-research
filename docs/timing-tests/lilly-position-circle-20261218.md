# Lilly's nonangular position circles and a bounded spherical comparator

## Source and scope

William Lilly, *Christian Astrology* (1647), Book III, [Wellcome original](https://wellcomecollection.org/works/s7z7c46y), [p651](https://iiif.wellcomecollection.org/image/b30338724_0685.jp2/full/1600,/0/default.jpg) directly states that Regiomontanus tables made it possible to obtain position circles for nonangular significators and names Argolus as Lilly's preferred procedure. Lilly explicitly leaves the full procedural exposition to those authorities. The [parallel digital transcription](https://theemeraldtablet.com/books/lilly-christian-astrology-1647/book-3-effects-of-directions/) assists location; the scan confirms the identification.

Directly read printed [p771](https://iiif.wellcomecollection.org/image/b30338724_0805.jp2/full/1600,/0/default.jpg), [p772](https://iiif.wellcomecollection.org/image/b30338724_0806.jp2/full/1600,/0/default.jpg), [p773](https://iiif.wellcomecollection.org/image/b30338724_0807.jp2/full/1600,/0/default.jpg), [p774](https://iiif.wellcomecollection.org/image/b30338724_0808.jp2/full/1600,/0/default.jpg), [p775](https://iiif.wellcomecollection.org/image/b30338724_0809.jp2/full/1600,/0/default.jpg), [p776](https://iiif.wellcomecollection.org/image/b30338724_0810.jp2/full/1600,/0/default.jpg), [p777](https://iiif.wellcomecollection.org/image/b30338724_0811.jp2/full/1600,/0/default.jpg), [p778](https://iiif.wellcomecollection.org/image/b30338724_0812.jp2/full/1600,/0/default.jpg), [p779](https://iiif.wellcomecollection.org/image/b30338724_0813.jp2/full/1600,/0/default.jpg), and [p780](https://iiif.wellcomecollection.org/image/b30338724_0814.jp2/full/1600,/0/default.jpg). Three individual pole magnitudes are explicitly printed: 40° for the Sun (p771), 40°6′ for the Moon (p774), 48° for Fortune (p777); their respective columns are oblique descension, not ordinary right ascension or geographic-horizon descension.

The source prints both no-latitude-label and explicitly latitude-bearing rows for a number of contacts. For example, p773 Jupiter bodily contact gives 240°00′ versus 240°45′ OD with latitude, p776 Mars bodily contact 140°58′ versus 140°22′ with latitude, p780 Jupiter bodily contact 232°37′ versus 231°43′ with latitude. These are differences in tabulated coordinates, not measured outcomes. Treat the two promittor variants separately; do not infer an unprinted latitude from an outcome. This comparator deliberately does not reconstruct the latitude-bearing rays, terms' efficacy, the printed natal chart, or a historical ephemeris.

## Distinct calculation candidates

**Reuse and adapt:** use standard spherical coordinate rotation and position-circle intersection, not a fitted numerical rule. The [modern geometry baseline](../../tools/timing_tests/techniques.py) directs bodies (optionally zero-ecliptic-latitude zodiacal rays) to the four angles using RA or OA/OD; its horizon arcs use a clipped inverse-sine argument. Keep that baseline unchanged. The new comparator uses the same angular geometry in its nondegenerate domain but refuses a missing/tangent crossing rather than clipping. The source-specific branch accepts the pole directly, and the independently derived modern position-circle branch has an explicit geometric construction. Neither is a claim to have read or recovered Argolus' tables.

Given equatorial RA α and declination δ, define a signed effective pole p and coordinate C = α − asin(tan(p) tan(δ)), normalized modulo 360°. A positive north-latitude pole gives OA; a negative pole gives OD (as in these three printed table families). Use one and the same significator pole for both actors. Forward arc = C(promittor) − C(significator) modulo 360°; converse reverses the difference. The angular limits reduce to the formulas in existing `pd_arcs`. No shortest-arc choice, time-key selection or event model is implied. Ecliptic inputs require explicitly supplied latitude and obliquity.

For a separate modern Regiomontanus-plane candidate, let A be ARMC, t = α − A, and φ be geographic latitude; set

- q = atan2(sin t, cos t + tan φ tan δ), the directed equatorial intersection relative to the meridian;
- p = atan(tan φ sin q), the signed effective pole for the common circle.

The circle is the plane through the north/south horizon points and significator; its normal is the cross product of the north-horizon vector and the significator unit vector. Substituting the promittor's rotated RA after the forward arc again places it in this same plane. This is tested by a separate Cartesian triple-product calculation in all four quadrants and both geographic hemispheres. At RA=A or A+180° with zero declination the pole is zero, and at RA=A±90° it becomes ±φ; thus the four-angle baseline is a special case. Circumpolar/tangent significators and tangent/non-crossing promittors under the effective pole are explicitly outside the comparator, not silently assigned synthetic arcs.

## Printed term-boundary verification

Only the readily identified whole-degree term-boundary entries across pp771–780 are taken as non-body ecliptic points (44 records). The pole metadata are supplied exactly as printed and obliquity is **explicitly assumed 23°30′**, a round comparison constant, not optimized or proven to be Lilly's table obliquity. Convert each term longitude with ecliptic latitude zero to RA/declination and compute OD under the corresponding supplied pole. Compare computed minus printed OD, without rounding. Results:

| Scope | Rows | Absolute residual ≤3′ | Absolute residual ≤5′ | Largest residual |
|---|---:|---:|---:|---:|
| All | 44 | 37 | 42 | 57.27′ |
| Sun pole 40° | 15 | 15 | 15 | 2.40′ |
| Moon pole 40°6′ | 11 | 10 | 11 | 3.16′ |
| Fortune pole 48° | 18 | 12 | 16 | 57.27′ |

Two estimates fall outside 5′: p777 18° Virgo term boundary prints OD 173°19′ (computed ≈174°16.27′, positive residual 57.27′); p780 19° Sagittarius term boundary prints OD 229°44′ (computed ≈229°50.50′, +6.50′). The first also creates an unusually small separation from the preceding 15°54′ row, OD 173°16′; retain the literal coordinate, do not silently edit it or assign a cause. A second scan/printed witness and the exact historical obliquity/pole tables remain future work. The close fit to supplied pole supports the coordinate family; it is neither exact reproduction of the historical tables nor verification of the modern pole-derivation branch against Lilly's original nativity.

This is bounded public historical arithmetic, not empirical astrological validation. No personal natal input, timestamps, interview evidence, age predictions or score are included. Implementation: [position-circle comparator](../../tools/timing_tests/lilly_position_circle.py); [invented geometry and public printed term tests](../../tests/test_lilly_position_circle.py). The [separate time-key audit](lilly-primary-direction-keys-20261218.md) remains independent.
