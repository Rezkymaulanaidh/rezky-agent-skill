# Worked example: thesis discussion section (Deep, passes)

A Deep run on a chapter that has to survive a reviewer. The author supplied the analysis output; the job is to write the Discussion without inventing results.

Request: "Write the Discussion for Chapter 4. My regression output is attached. The finding is that sleep duration predicts GPA, but the effect is small."

## Activation

External examiners, a claim that will be cited, and a result whose size matters. Deep. Modules: `references/domains/academic.md`, `references/domains/academic-id.md`, `references/academic/structure.md`, `references/evidence.md`.

## Phase 1: Brief

1. Audience: two examiners, one methodologist.
2. Decision: accept the chapter as defensible, or send it back for re-analysis.
3. Shape: 900-1,100 words, four moves: restate the finding, compare with prior work, name the limits, state the implication.
4. Constraint: campus guide requires APA 7 and a Bahasa Indonesia abstract; the chapter itself is English.
5. Unknowns: whether the sleep measure is self-report or actigraphy. Asked once; the author confirmed self-report.

## Phase 2 and 3: Claims

| CID | Claim | Material | Source | Tier | Source date | Locator | Supports | Label | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | In this sample, a one-hour increase in sleep duration is associated with a 0.11 GPA point increase | yes | Author's `results.csv`, model 3 | S1 | 2026-11-28 | `results.csv`, row 3, coefficient column; Appendix A1 | yes | V | Recomputed from the coefficient and SE |
| C2 | The 95% CI excludes zero but the effect is below the 0.2 GPA threshold the author set as practical significance | yes | Same model | S1 | 2026-11-28 | `results.csv`, rows 3-4; Appendix A1 | yes | V | CI [0.03, 0.19] |
| C3 | Prior work reports effects of similar magnitude | yes | Two studies supplied by the author | S2 | 2021, 2023 | Author's bibliography, entries 12 and 19 | partial | S | One study used actigraphy, so conditions differ; kept off the main conclusion |
| C4 | Self-report sleep measures tend to overestimate duration | yes | Methodological review supplied by the author | S2 | 2020 | Bibliography entry 4, section 3 | yes | V | Cited for the limitation only |

The main conclusion rests on C1 and C2, both `V`. C3 is `S` and appears in the comparison paragraph as "broadly consistent", not as confirmation.

## Phase 4: Deliverable (excerpt)

> **4.3 Discussion**
>
> The model estimates that one additional hour of sleep is associated with a 0.11-point higher GPA (95% CI [0.03, 0.19]). The interval excludes zero, so the association is unlikely to be noise at this sample size. It is also small: the upper bound stays below the 0.2-point difference the study pre-registered as practically meaningful. The honest summary is a reliable but modest association, not a lever for intervention.
>
> These estimates are broadly consistent with two earlier cohorts, though neither used the same sleep measure (C3). Because duration was self-reported, it is likely overstated, which would attenuate rather than inflate the estimate (C4). The design is cross-sectional, so the direction of the association is not identified.
>
> For the campus, the result supports screening for short sleep as one correlate among several. It does not support a claim that extending sleep by one hour raises GPA by 0.11. That claim would require a trial, and the current data cannot rule out reverse causation.

## Phase 5: Scorecard

Tier: Deep. Verifier: subagent audit against the brief and `results.csv`; it found one overclaim in the first draft ("improves GPA") and it was cut to "is associated with".

| Dimension | Score | Points | Evidence / locator | Note |
| --- | --- | --- | --- | --- |
| Accuracy | 3 | 30.0 | C1-C4; the causal verb was removed | `S` claim does not carry the conclusion |
| Traceability | 3 | 25.0 | Coefficients, CI, bibliography entries, row numbers | Reader can recheck every number |
| Completeness | 3 | 20.0 | Four moves present; campus format noted | Abstract language flagged for the bilingual pass |
| Domain craft | 3 | 15.0 | `academic.md` §6 and `academic-id.md` §4 | Practical-significance threshold stated |
| Structure | 2 | 6.7 | Moves are in order | The comparison paragraph is long |
| **Total** |  | **96.7 / 100** | Gate 75, Accuracy >= 2, Traceability >= 2 | Pass |

Hard fails: none. Spot check 3/3: C1, C2, C4 recomputed or re-read at the cited locator.

## Output contract

```text
Assumptions: Sleep duration is self-reported; the 0.2 GPA threshold was pre-registered, as the author states.
Verification: 3 V claims, 1 S kept off the conclusion, 0 A, 0 U. Coefficients recomputed from results.csv; bibliography entries checked in the supplied PDFs.
Limitations: Cross-sectional design; no causal claim. The comparison with prior work is limited by differing sleep measures. The Bahasa Indonesia abstract is not drafted here.
Next check: Confirm the pre-registration document for the 0.2 threshold before submission, and have the methodologist read §4.3 for the reverse-causation paragraph.
```
