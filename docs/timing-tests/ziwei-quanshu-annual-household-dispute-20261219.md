# Annual Tai Sui: household and official-conflict endpoint candidates

Historical source: [Quanshu Vol. III](https://zh.wikisource.org/wiki/紫微斗數全書/卷三), the twelve separately headed annual Tai Sui star lists (lines 328–458). This is a bounded domain extension of the [financial encounter candidate](ziwei-quanshu-annual-financial-candidate-20261218.md), not a complete Zi Wei judgment or an empirically validated claim.

## What the words actually cover

The digital witness was checked at the annual headings, separating them from the preceding natal-stem and Miao-conditioned groups. These are authored endpoint interpretations, not predictions:

| Endpoint arm | Branches with explicit wording | Locator |
|---|---|---|
| Marriage-related celebration | Rabbit, Dragon, Horse, Goat | 365, 376, 400, 411 |
| Household addition | Dragon | 376 |
| Childbirth-related celebration | Goat | 411 |
| Official conflict (official/legal trouble in broad historical usage) | Ox through Dog, inclusive | 341, 353, 365, 376, 388, 400, 411, 423, 434, 446 |

Household addition and childbirth are not interchangeable: the former includes an increase in the household but is not an explicit modern birth record. Marriage-related celebration is not identical to a legal marriage date; generic success, celebration, household prosperity, or the Rooster adverse row's separation language does not establish marriage or divorce. Official conflict is not a prediction of arrest, litigation, criminality, or a legal outcome. The passages combine official and verbal conflict in some rows; everyday interpersonal disagreement alone is not an official-conflict endpoint.

The four channels have 16 explicit branch-endpoint cells out of 48. They share the original source encounter lists, not independent evidence. Each uses the existing named principal-star same-palace encounter hypothesis, exact source lexemes and excluded-token metadata. No added or inferred star mappings. Preserved witness variants are not adjudicated here.

## Executable distinction

The [adapter](../../tools/timing_tests/ziwei_quanshu_annual_household_dispute.py) reuses the validated exact annual partition and literal encounter atoms without importing the financial classification. For each domain and interval it returns one of:

- source silent (unknown, not no event);
- unknown principal-star placement;
- exposed bounded candidate;
- no bounded encounter (the admitted subset only, not no event);
- unknown annual branch.

Duration totals partition each endpoint separately. No net polarity, quantified personal forecast, event score or inference about the missing source conditions is emitted.

## Future retrospective comparison

Freeze independently recorded domain-specific observations and confirmed quiet windows before chart scoring. A marriage-related celebration need not be a person's major turning point; compare that endpoint separately, not as a proxy for subjective life significance. A household addition, a recorded birth and official conflict must likewise have distinct documentary criteria and opportunity periods. Keep confirmed quiet endpoint-specific. Unrecorded days and unexpressed source years are not negative observations. Use shared temporal shifts only when event-window coverage is comparable, report unsupported fractions and conditional results separately, and retain complete unknown support rather than imputing exposures. Until such outcome coding exists, this module is a candidate inventory and exact interval adapter only, not an empirical experiment.

The [invented tests](../../tests/test_ziwei_quanshu_annual_household_dispute.py) cover all 48 cells, overlapping favorable/adverse contacts, ambiguous wording, missing support, and the 2024 annual calendar boundary.

The adapter also exposes `score_endpoint_exposure` for separately frozen endpoint windows on a whole UTC-day horizon and independently confirmed same-endpoint quiet windows. It carries source-silent and missing-placement fractions separately, conservative duration bounds on event/quiet exposure, and conditions the shared circular-shift comparison on complete event-window support. Episode count is not bounded by unioning unknown intervals. The invented four-day fixture verifies both partial-coverage abstention and known-support scoring.
