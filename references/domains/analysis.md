# Data analysis

For a result someone will act on. The craft minimum: provenance, method, and uncertainty are stated before conclusions.

## 1. Question and design

- Write the question so a dataset could answer it: population, outcome, comparison, time window, unit of analysis.
- Name the unit: a person, a transaction, a store-day. A wrong unit inflates n and shrinks intervals.
- State the design before looking at the outcome: cross-section, panel, experiment, quasi-experiment.
- Pre-register the primary outcome and the main test when the work is confirmatory. Exploratory work is labeled as such.

## 2. Provenance

- Source, owner, extraction date, and version.
- Filters and exclusions, with the row count before and after each.
- Missingness: how much, where, and whether it is informative.
- Duplicates: the key, the count, and how they were resolved.
- Units, currency, timezone, and rounding.
- A snapshot or hash so the numbers can be reproduced after the source changes.

## 3. Data quality

Inspect before modelling:

- Ranges and impossible values.
- Distribution and outliers; decide whether to keep, cap, or exclude, and say why.
- Category consistency (`USA`, `U.S.`, `United States`).
- Date parsing and gaps.
- Join keys and fan-out: a many-to-many join silently multiplies rows.
- Survivorship: who is missing from the data, and why.

## 4. Method statement

State:

- What is measured, and how.
- The test or model, and why it fits the question.
- Assumptions and how they were checked.
- Alternatives considered and why they were not used.
- What result would change the conclusion.
- Software and version; the seed for anything random.

## 5. Causality

- Correlation is not causation; say which claim the design licenses.
- An experiment supports a causal claim within its sample and protocol.
- An observational estimate needs a design: difference-in-differences, instrumental variable, regression discontinuity, matching, or a defensible adjustment set.
- Name the confounders and the mechanism.
- Check pre-trends for DiD, the exclusion restriction for IV, the running variable for RDD.
- A regression coefficient is not a mechanism.

## 6. Uncertainty

- Report n, the effect size, and a confidence interval, not only a p-value.
- Distinguish statistical from practical significance.
- Show sensitivity to the main assumption; a result that flips with a small change is fragile.
- Correct for multiple comparisons, or state that the analysis is exploratory.
- For a forecast, give a range and the assumptions behind it.
- Round to the precision the data supports.

## 7. Visualization

- One chart answers one question; the title states the finding.
- Bar charts start at zero; line charts may not, and the axis says so.
- Show the distribution, not only the mean; a mean can hide two populations.
- Label axes with units; source line with period and n.
- Do not use color as the only encoding.
- A table is better than a chart for three numbers.

## 8. Reproducibility

- Keep the script, the query, and the snapshot together.
- One command reruns the analysis from raw to output.
- Seed, package versions, and environment recorded.
- Recompute the headline by a second method.
- The row counts in the text match the data.
- A reader with the snapshot gets the same numbers.

## 9. Failure modes

| Failure | Symptom |
|---|---|
| Wrong unit | n too large, intervals too narrow |
| Survivorship | Only the successful cases remain |
| Simpson's paradox | The pooled trend reverses within groups |
| Cherry-picked window | A trend that depends on the start date |
| p-hacking | Many tests, one significant, no correction |
| Leakage | A feature contains the outcome |
| Mixed vintages | Two years of data compared as one |
| Fan-out join | Row count silently doubles |
| Mean-only summary | Two populations reported as one |
| Overclaim | A correlation written as an effect |
| Unstated exclusion | n changes without a note |

## 10. Delivery checks

- [ ] Question, unit, and design stated.
- [ ] Provenance and exclusions with row counts.
- [ ] Missingness and duplicates handled.
- [ ] Method, assumptions, and alternatives stated.
- [ ] Effect size and interval reported.
- [ ] Headline recomputed by a second method.
- [ ] Script, snapshot, seed, and versions available.
- [ ] Charts start at zero where required and carry a source line.
