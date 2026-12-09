# Selection adjustment and shift-null validity for timing-method searches

**Date:** 9 December 2026  
**Scope:** generic statistical method for broad, source-defined timing-method searches. This document contains no participant data or individual results.

## 1. The question being tested

A broad search is legitimate. The number of methods searched does not invalidate a genuine candidate. The statistical question is whether the best observed candidate is more extreme than would be expected under a specified no-signal null after accounting for the search.

Keep three claims separate:

1. **Observed fit:** how well a frozen candidate matches the event windows.
2. **Selection-adjusted global evidence:** whether the best score across the declared candidate family is unusual under a valid joint null.
3. **Independent validation:** whether the frozen candidate predicts genuinely new people or unused outcomes.

A selection-adjusted result on the discovery data is not independent validation.

## 2. Joint maximum-statistic procedure

Let there be (m) candidate variants. For each candidate (j), calculate an observed score (Z_j). For each resample (b), apply the *same resampling transformation* to every candidate and calculate the joint null scores (Z_{bj}^{*}).

The observed maximum is:

[
T_{mathrm{obs}}=max_{1le jle m} Z_j
]

Each resample contributes one maximum:

[
T_b^{*}=max_{1le jle m} Z_{bj}^{*}
]

If the resampling scheme is a valid randomization test, a Monte Carlo global-null p-value can be calculated as:

[
p_{mathrm{global}}=
rac{1+sum_{b=1}^{B}mathbf{1}(T_b^{*}ge T_{mathrm{obs}})}
{B+1}
]

The plus-one form assumes the observed configuration is not already included in the (B) sampled transformations. Exact enumeration uses the rank among the complete transformation set.

**The same transformation must be used for every candidate within a resample.** Independent shifts or permutations for each candidate destroy their joint dependence and do not produce the required maximum-statistic null.

The maximum-statistic test addresses the **complete/global no-signal null** for the declared family. It does not automatically provide strong family-wise error control under arbitrary partial alternatives. Strong control requires additional conditions, such as subset pivotality for Westfall–Young procedures, or valid intersection tests in a stepdown/closed-testing procedure. Do not label a simple maximum-statistic result “strong FWER control.”

A maximum-statistic result is only as valid as its underlying randomization or resampling scheme. The formula cannot repair an invalid null.

## 3. Circular shifts are not automatically valid randomization tests

A common circular shift of all event windows has useful descriptive properties:

- It preserves every event window's width.
- It preserves the relative spacing and clustering of the event windows.
- It applies one shared offset to all candidate variants.
- It provides a sensitivity distribution for how the observed fit changes under alternative temporal alignments.

Those properties do **not** establish exchangeability or stationarity.

Circular wrapping joins the end of the observation table to its beginning. A life chronology is not naturally circular: age, exposure, social circumstances, event rates and the astronomical activation series can all change over time. Adjacent shifts also produce strongly overlapping surrogate configurations. A fraction of shifted scores exceeding the observed score is therefore not automatically a calibrated p-value.

The exact truncated time-shift procedure of Yuan and Shou (2024) is not the same as ordinary circular shifting. Its finite-sample validity requires at least one of the two time series to be strictly stationary and uses a truncated shift construction/statistic. Stationarity must be justified for the actual series and sampling design; a failed-to-reject stationarity test is not proof of strict stationarity.

For a nonstationary or unverified life-event chronology:

- retain common circular shifts as a **sensitivity diagnostic**;
- report the empirical exceedance fraction, not a calibrated p-value;
- do not claim that the maximum-shift fraction establishes statistical significance;
- do not silently replace circular shifts with a different null after seeing which candidate benefits.

If a defensible stationary-series or conditional-randomization design is established independently of the observed fit, freeze it as a separate null-model arm before scoring.

## 4. Separate null questions

These controls answer different questions and must not be merged.

| Control | Question | What it does not establish |
|---|---|---|
| Shared event-window shifts | Is the observed temporal alignment unusual relative to the specified shift sensitivity? | Valid significance without shift invariance/stationarity |
| Joint maximum statistic | Does the best candidate beat the declared family under a valid global null? | Strong FWER under partial alternatives without extra assumptions |
| Chart decoys | Is the reference chart more specific than decoy charts under the stated sampling design? | Temporal association or independent validation |
| Quiet-period alert burden | How much of the explicitly confirmed quiet exposure is covered by predicted periods/alerts? | A lifetime false-positive rate or that unreported time was quiet |
| Independent new-person validation | Does the frozen rule generalize to new people or unused outcomes? | Causality |

For chart decoys, each decoy must receive the same complete candidate search as the reference chart. Compare the reference's best-of-family statistic with each decoy's own best-of-family statistic, not with a single preselected technique.

## 5. Timing-only and domain-specific outcomes

For a source-defined Dasha system, every date may belong to some active period. If every period has at least one outcome clause, a timing-only measure such as “some outcome is active” is 100% by construction. That is temporal coverage, not evidence that the system predicted an event.

For Kalachakra specifically:

- The Chapter 65 Rasi-Dasha-in-Amsa family supplies an outcome for each of the nine ordered Rasi-Dasha positions. A timing-only “any outcome active” score is therefore structurally uninformative.
- The Chapter 64 Antardasha family also covers most of its table sequences. A source-lord omission in a particular Amsa is a gap in the source's outcome statements, not a prediction that no event can occur during that period.
- Report timing-only coverage as a diagnostic. Do not turn source silence into a negative prediction.

Domain-specific scoring is a separate endpoint. Freeze the event-to-source-clause mapping before generating or inspecting period outputs. Preserve:

- strict event-type candidates;
- broad domain-only or near-match candidates;
- unmatched events, which receive no domain-specific score.

Do not promote a broad domain overlap into a strict event-type prediction. Do not choose the best clause for an event after seeing which period it activates. If multiple clauses are allowed by the frozen mapping, use their predeclared union or preserve them as separate source-interpretation arms.

For an event window (W_i) and a predeclared event-specific clause activation (A_i(t)), a transparent interval score is:

[
h_i=rac{1}{|W_i|}sum_{tin W_i}A_i(t)
]

and the equal-event-weight score is:

[
S=rac{1}{n}sum_{i=1}^{n}h_i
]

An exact-day event is a one-day window. An interval-coded event remains its full inclusive interval; do not replace it with a midpoint or model-selected date. Equal event weighting prevents a long interval from dominating merely because it contains more days.

Strict and broad endpoints, core and supplementary event sets, and exact-day-only sensitivities must be reported separately. If a single winner is selected across several endpoints or subsets, those selection choices must also be included in the search family or handled by a separately justified higher-level correction.

## 6. Period-based alert burden

A Dasha outcome clause is active over a period interval, not a smooth daily probability curve. For this type of candidate, calculate direct interval exposure rather than applying an arbitrary 95th/99th percentile threshold to a binary curve.

For each clause and each predeclared domain union, report:

- total active days and fraction of the observation period;
- number of distinct active episodes;
- median and longest episode duration;
- event-window coverage;
- days and episodes overlapping explicitly owner-confirmed quiet intervals;
- quiet-period alert episodes per confirmed quiet year.

Only explicitly confirmed quiet intervals count as quiet exposure. Unreported dates and unmatched alerts are not automatically false alarms. A non-exhaustive quiet-period sample cannot support a lifetime false-alarm rate.

## 7. Full-search accounting

The candidate family must include every method, source interpretation, parameter setting, endpoint and scoring rule actually examined before choosing a winner. Keep a machine-readable variant registry with:

- stable variant ID;
- source family and witness;
- period-engine and birth-balance implementation;
- ayanamsa/input basis;
- software snapshot/profile;
- projection clock;
- outcome-clause interpretation;
- event endpoint and event-set identifier;
- null model and resampling seed;
- score definition and abstention/failure status.

Do not form an indiscriminate Cartesian product. Record which axes apply to which engines and preserve unrun or unsupported arms as unrun; do not quietly promote them into a default. Correlated source witnesses remain correlated variants, not independent replications.

When multiple endpoints are not commensurable, report their results separately. Do not select the most favorable endpoint and then correct only within that endpoint.

## 8. Interpretation and validation boundary

Retrospective development data can help discover a candidate and expose source/implementation problems. It cannot establish independent predictive validity. Before confirmatory validation:

1. freeze source rules, software/settings, outcome mapping, event coding and timing resolution;
2. use new people or genuinely unused outcomes;
3. code event types and windows without access to chart predictions;
4. preserve interval uncertainty and source provenance;
5. report misses, false alarms, unmatched events and abstentions;
6. keep prediction, ordinary causation and any proposed mechanism as separate claims.

A selected method need not be rejected because it was found among many alternatives. It must, however, survive the full declared search comparison and then perform on independent data.

## References

- Yuan, Y. and Shou, W. (2024). “An Exactly Valid and Distribution-Free Statistical Significance Test for Correlations Between Time Series.” *PLOS Biology* 22(5): e3002645. [https://doi.org/10.1371/journal.pbio.3002645](https://doi.org/10.1371/journal.pbio.3002645)
- Westfall, P. H. and Troendle, J. F. (2008). “Multiple Testing with Minimal Assumptions.” *Biometrical Journal* 50(5): 745–755. [https://doi.org/10.1002/bimj.200810478](https://doi.org/10.1002/bimj.200810478)
- Romano, J. P. and Wolf, M. (2005). “Exact and Approximate Stepdown Methods for Multiple Hypothesis Testing.” *Journal of the American Statistical Association* 100(469): 94–108. [https://doi.org/10.1198/016214504000000539](https://doi.org/10.1198/016214504000000539)
- Westfall, P. H. and Young, S. S. (1993). *Resampling-Based Multiple Testing: Examples and Methods for p-Value Adjustment*. Wiley.
