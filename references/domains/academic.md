# Academic writing

For journal articles, thesis chapters, reports, essays, and research proposals. The craft minimum: every section advances one claim, and the method is reproducible from the text alone.

## 1. The argument spine

Before drafting, write four sentences:

1. The claim: what the reader should believe after reading.
2. The evidence: what you observed, measured, or read.
3. The warrant: why that evidence supports that claim.
4. The limit: where it stops holding.

If the four do not connect, the outline is not ready. A paper with a strong method and no claim is a lab report; a paper with a claim and no method is an opinion.

## 2. Section jobs

| Section | Job | Common failure |
|---|---|---|
| Title | Name the claim, not the topic | "A Study of X" says nothing |
| Abstract | Claim, method, result, limit in 150-300 words | Results without numbers; citations |
| Introduction | Problem, gap, question, contribution | Literature dump with no gap |
| Related work | Position the contribution against the strongest alternative | Annotated bibliography |
| Method | Enough detail to repeat the study | Missing sample, instrument, or analysis |
| Results | Report what happened, including nulls | Interpretation smuggled in |
| Discussion | Explain, compare, bound | Repeating Results |
| Conclusion | Answer the introduction's question | New claims |
| Limitations | Specific threats to validity | "Small sample" boilerplate |
| Appendix | Material a replicator needs | Dumping ground |

One paragraph, one job. If a paragraph does two, split it.

## 3. Introduction

Four moves, in order:

1. **Territory.** What is established and why it matters.
2. **Gap.** What is missing, contradicted, or untested. Cite the evidence for the gap.
3. **Question.** One question or hypothesis, falsifiable.
4. **Contribution.** What this paper adds, stated before the reader has to infer it.

The gap must be real. "Few studies have examined X" is a gap only if you show the search and the stakes.

## 4. Method

A replicator with the paper and the data should get the same result. Include:

- Design and its justification.
- Participants or materials: inclusion, exclusion, n at each stage.
- Instruments, with version and reliability.
- Procedure, in order, with timing.
- Variables and how each was measured.
- Analysis: test or model, assumptions, software and version, alpha, corrections for multiple comparisons.
- Ethics approval or consent, when human subjects are involved.
- Data and code availability, with a durable locator.

Report the analysis you ran, not the one that would have been ideal. If you changed the plan, say when and why.

## 5. Literature

- Synthesize by debate or finding, not by author. "Three studies find X (A, 2020; B, 2021; C, 2022), but all use self-report" is synthesis; three paragraphs summarizing three papers is not.
- Every citation supports the sentence it sits in. Check both directions: the sentence needs the citation, and the citation says what the sentence claims.
- No orphan citations: a reference that appears in the list but not in the text, or the reverse.
- Prefer primary sources. If you cite a review, say so.
- Record the search: databases, query, dates, inclusion criteria. `references/academic/literature-review.md` has the protocol.
- Never invent a page, volume, DOI, or author. If the metadata is incomplete, find it or drop the citation.

## 6. Numbers and statistics

- Report n, the effect size, and a confidence interval. A p-value alone is not a result.
- Name the test and check its assumptions; if violated, say what you did.
- Distinguish statistical from practical significance.
- Round consistently and state units in the table header.
- Report exclusions and missing data; do not let the analysed n appear from nowhere.
- Recompute the headline number from the data before submission.

## 7. Figures and tables

- Self-contained: the caption states what is shown, the n, and the source.
- The reader should not need the text to read the table.
- One message per figure; the title states it.
- Consistent axis scales, colors, and labels across figures.
- Bar charts start at zero; line charts may use a non-zero baseline when the variation is the point, and the axis says so.
- Alt text for every figure in a digital submission.

## 8. Abstract and title

- Abstract: context in one sentence, gap in one, method in one or two, result with a number, limit in one.
- Structured abstracts follow the venue's headings exactly.
- No citations, no undefined abbreviations, no "this paper" filler.
- Title: the claim or the question, under the venue's limit. A subtitle may carry the method.

## 9. Limitations

Name the threat and its direction:

- Selection: who is missing, and how that biases the estimate.
- Measurement: what the instrument cannot see.
- Design: what causal claim is not licensed.
- Analysis: assumptions violated, alternatives not run.
- Generalization: the population and setting where it holds.

"We acknowledge limitations" is not a limitation. One specific sentence beats a paragraph of hedging.

## 10. Revision checklist

- [ ] The claim appears in the title, abstract, introduction, and conclusion, worded consistently.
- [ ] Every section has one job and does it.
- [ ] Every citation resolves and supports its sentence.
- [ ] Every number traces to a table, figure, or dataset.
- [ ] The method is reproducible without the authors.
- [ ] Limitations are specific and directional.
- [ ] The abstract's numbers match the results.
- [ ] References match the in-text citations in both directions.
- [ ] The venue's length, format, and style rules are met.

## 11. Failure modes

| Failure | Symptom |
|---|---|
| Gap by assertion | "Little research exists" with no search |
| Method as recipe | Steps listed without justification |
| Results as discussion | Interpretation in the results section |
| Conclusion with new claims | A finding appears only at the end |
| Citation carpet | Twenty citations for one uncontested sentence |
| HARKing | Hypothesis presented after the result was known |
| p-hacking | Many tests, one significant, no correction |
| Overgeneralization | One sample, a claim about everyone |
| Orphan reference | List and text disagree |

## 12. Delivery checks

- The venue's template, not a close approximation.
- Anonymised if blind review requires it; check metadata and file properties.
- Line numbers, page numbers, and a clean PDF.
- A cover letter that states the contribution and the fit.
- A data and code statement with a durable locator.
