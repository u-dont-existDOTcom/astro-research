# Kalachakra Apsavya outcome binding: what the source does and does not fix

**Status:** source reconciliation only; no Apsavya event-type scoring admitted yet.

## Source reading

- [BPHS 64.56–58 Sanskrit and ELS rendering](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-64/). Verse 56 explicitly extends the method to reverse-sign cases. Verse 58 has the phrases *pāpasya api* (even of a malefic) and *śubhasya api ripoḥ* (even of a benefic enemy). ELS's English renders these as ordinary benefic/malefic and friend/enemy distinctions, thereby losing the two exceptions expressed by *api*. This is a translation discrepancy, not a reason to silently replace the Sanskrit-sensitive existing helper.
- [English BPHS witness, PDF page 210 (zero-based 209)](https://starlore.info/pdf/Brihat_Parashara_Hora_Sastra.pdf#page=210), page image inspected. The commentary explicitly describes the exception in terms of the AD lord's friendship with the MD lord: a friendly malefic can be favourable and an inimical benefic unfavourable. This corroborates the existing 64.58 override helper and the need to keep nature and friendship as distinct inputs.

## Remaining binding gap

The eight Apsavya rows reverse their paired Savya sequences exactly. Reversing the *period sequence* is already implemented. It does not settle how the Apsavya natal Navamsa, the associated reversed Savya template and the Chapter 64 clause's Amsa heading are to be matched. Nor does an instruction about favourable versus unfavourable results specify which particular life-event description to retain or replace when the polarity reverses. Reusing Savya clauses by reversed occurrence coordinates or by natal-Amsa/planet-lord matching would be distinct experimental adapters, not a uniquely attested event-specific outcome rule.

The prior synthetic calculator and explicit friendship override remain valid within their stated scope. Preserve all Apsavya charts as not admitted to the current event-specific scorer rather than treating them as failed forecasts or doubling the reversal. Before adding a source-grounded Apsavya scorer, locate a worked reverse-case outcome table/example or a documented doctrinal mapping; preserve any competing policies and the separate polarity override. Generic favourable/unfavourable claims can be tested independently of the unresolved specific-event clauses once friendship/nature inputs are source-bound.

## Generic Chapter 3 inputs now executable

The separate `bphs_planetary_friendship.py` module derives natural friendship from the classical sign lords, exaltation and mūlatrikoṇa signs (BPHS 3.49–55). It retains the direction of the relationship: friendship need not be reciprocal. Temporary relations use occupied sign offsets (3.56), and compound relations preserve all five grades (3.57–58). The 3.11 nature helper requires explicit Moon-phase and Mercury-malefic-conjunction classifications; unknown inputs remain unknown. No phase/conjunction threshold, ephemeris epoch or natural/temporary/compound preference is assumed. The full seven-planet natural matrix, all sign pairs and five compound grades are tested. [Sanskrit and ELS source witness](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/).

These inputs do not resolve the event-specific binding gap above. In particular, do not silently use the natal compound relation instead of a natural relation (or the reverse direction), or interpret a favourable override as an instruction to replace one named event type with its opposite. Apsavya charts remain unscored for event-specific comparisons.
