# Person-specific top-model selection: hypothesis and test design

5 December 2026. New question: might each person have an interpretation within a shared, predeclared model library that places their own reported birth chart first among candidate birth times, even when the same interpretation does not fit everyone?

This is distinct from requiring one universal model, and distinct from requiring one model to beat every competitor under every interpretation. It is a per-person model-selection hypothesis. It is testable, but searching many interpretations on the same profile used to select the model creates a multiple-comparisons/overfitting problem.

## Define what “first” means

For person i, candidate model m, and the fixed candidate chart grid D, calculate one score S(i,m,d) for every d in D. The person's reported chart d(i) is:

- **unique #1** if exactly one timestamp attains the maximum and it is d(i);
- **co-top** if no timestamp scores strictly higher than d(i), but one or more timestamps tie it;
- **not top** if any other timestamp scores higher.

A co-top is not equivalent to a unique match. Always report the size and time distribution of the top tie set. A model that places 65% of the century grid in first place is not discriminating simply because the true date is among them. Model variants are correlated; counting variants as independent votes or interpreting their fraction as a probability is invalid.

Distinguish three hypotheses:

1. **One common model:** the same fixed interpretation places many people's charts first.
2. **A person-specific model exists:** each person's own profile has at least one model in a shared, frozen library that places their chart first.
3. **A unique person-specific model exists:** exactly one model does so, and it is sufficiently discriminating.

The second is the owner's current idea. It does not imply the third. If “one model” is intended to mean exactly one, the count of top models must be one, not merely at least one.

## Existing-model diagnostic

The [audit script](../../tools/astrohd/scripts/audit_personal_top_model_multiplicity_v01.py) reads only already-executed full-grid rank receipts. It does not recalculate charts, add interpretations, or select new models. It validates every rank denominator and counts both unique and tied top results. The primary broad evidence profile is the already frozen contextual HD coding and original broad Western coding; the narrow profiles are a sensitivity. The candidate pool comprises the existing complete-catalogue HD archetype/source-specific arms and the fixed Western planetary-character, conditioned Ptolemy and Lilly arms. These are finite candidate libraries, not every possible astrological interpretation, and not equally supported independent hypotheses.

A unique #1 requires higher = 0 and tied = 1, because the tied count includes the reference timestamp itself. Do not define uniqueness as tied = 0. The private receipt stores exact model tags and tie sizes. Personal ranks, dates, chart inputs and receipt contents must never be copied to public Git.

## How to test whether this happens for other people

1. **Freeze the library.** Declare the candidate models, evidence mappings, abstention rules, tie tolerance, chart grid and birth-source quality rules before evaluating a new respondent. No new model arms selected because a known person's result is disappointing.
2. **Obtain comparable behavior evidence.** Use the same neutral questionnaire and construct definitions for each person. Preserve nulls and contextual answers; unequal coverage can change scores and tie plateaus. Verify participant consent, source provenance and birth-time uncertainty.
3. **Separate model selection from its test.** Split a sufficiently detailed questionnaire into development and held-out constructs/questions before scoring. Choose the person-specific model using only the development part. Then apply that frozen model to held-out behavior evidence and check whether the true birth chart remains uniquely/co-top ranked, with the full tie-set size reported. If model selection and assessment use the same answers, the result is development only.
4. **Repeat across independent people.** Use the identical model library and selection procedure for each participant. Report the fraction whose chart is unique #1, co-top, or not top; the number of models qualifying; and top tie-set size. Do not infer “everyone” from one or two cases.
5. **Run multiplicity controls.** Reassign birth records across participants (while preserving source-quality strata) or use a predeclared chart/profile permutation scheme. For every shuffled assignment, repeat the entire search across the same model library. Compare observed unique/co-top rates and tie sizes with this null distribution. A model found after searching 1,000 variants must be compared with a null that also searches all 1,000.
6. **Check model identity and stability.** Report whether the same model wins for several people or whether model choices differ. Repeat under narrow/broad evidence codings, nearby birth-time uncertainty, and predeclared source families. A person-specific model that changes with small wording, coverage or time changes is weak evidence.

A first/second-person comparison can develop the procedure, but it cannot establish that every person has a model. A failure on the first transfer is a development result, not a reason to expand the library after seeing that person's answers. Any new family added later requires another independent test.

## Present boundary

A private owner-profile audit of existing rank receipts has been executed. Its result, exact counts, model tags and tie-set sizes remain in the authorized private evidence store. It does not establish the person-specific-model hypothesis for other people. The transfer respondent's behavioral coverage was already found to be materially incomplete. Do not run new model selection on that respondent until the previously prepared neutral follow-up is answered and adjudicated. The corrected working birth input remains the 1994 record; historical incorrect-input calculations are superseded for new work.

The next useful experiment is therefore: finish the transfer questionnaire, then apply this same frozen model library, and only afterwards design a multi-person, held-out, permutation-controlled study. No model bank expansion is needed to test the initial hypothesis.
