# Worked example: budget model (Standard, passes)

A Standard run on a twelve-month operating budget in XLSX. The model has to survive a finance review, not just open.

Request: "Build next year's operating budget for a 12-person team. Headcount plan and vendor quotes are attached."

## Activation

External audience, a generated spreadsheet, and numbers that must reconcile. Standard: `references/domains/spreadsheet.md`, `references/domains/finance.md`, `references/artifacts.md`.

## Phase 1: Brief

1. Audience: finance partner and department head.
2. Decision: approve the budget, or cut one line.
3. Shape: one workbook, three zones (Inputs, Calculations, Output), monthly columns.
4. Constraints: USD, calendar year, no macros.
5. Unknowns: whether contractor spend is inside or outside headcount. Asked once; answer: outside.

## Phase 2 and 3: Claims and inputs

| CID | Claim | Material | Source | Tier | Source date | Locator | Supports | Label | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Fully loaded cost per engineer is $14,200 per month | yes | HR compensation memo | S1 | 2026-11-15 | Memo §2, line 4; Inputs!C5 | yes | V | Includes benefits and payroll tax |
| C2 | Contractor rate is $95 per hour, capped at 400 hours per year | yes | Signed SOW | S1 | 2026-10-02 | SOW §3; Inputs!C9 | yes | V | Cap is a contractual maximum |
| C3 | Software renewals rise 8% in March | yes | Vendor renewal notice | S1 | 2026-11-20 | Notice PDF, p.1; Inputs!C14 | yes | V | One vendor, one date |
| C4 | Travel will be 10% above last year | no | Manager estimate | S3 | n/a | Inputs!C18 | no | A | Flagged as an assumption, not sourced |

C4 is an assumption about the plan, not a fact about the world. It stays in the model, labelled `A`, and is listed in the contract.

## Phase 4: Deliverable structure

| Zone | Sheet | Contents | Rule |
| --- | --- | --- | --- |
| Input | Inputs | Rates, dates, headcount start months | Blue font, one value per cell, no formulas |
| Calc | Calc | Monthly cost by person, contractor hours, renewals | Every formula references a named range |
| Output | Summary | Monthly and annual totals, variance vs prior year | No hardcoded numbers |

Checks built into the workbook:

- `SUM` of monthly totals equals the annual total on every row.
- Headcount cost divided by headcount equals the per-person input.
- Contractor cost is `MIN(hours, 400) * rate`; the cap is visible, not buried.
- The three largest line items sum to less than the total.
- No `#DIV/0!`, `#N/A`, or text-formatted numbers.

Verification run: recalculated with LibreOffice, exported to CSV, and recomputed independently in Python. Annual total matched to the cent. Spot check of five rows matched the source memos.

## Phase 5: Scorecard

Tier: Standard. Verifier: deterministic recalculation and CSV recompute; **self-assessed**, no subagent.

| Dimension | Score | Points | Evidence / locator | Note |
| --- | --- | --- | --- | --- |
| Accuracy | 3 | 30.0 | C1-C3 `V`; C4 `A` and disclosed | No unsourced number in the total |
| Traceability | 3 | 25.0 | Every input row maps to a memo, SOW, or notice | Named ranges point back |
| Completeness | 2 | 13.3 | Twelve months, all cost lines | No contingency line, declined in contract |
| Domain craft | 3 | 15.0 | `spreadsheet.md` §2-§4; `finance.md` §4-§6 | Zones separated, cap explicit |
| Structure | 3 | 10.0 | Reviewer opens Summary, then Inputs, then Calc | |
| **Total** |  | **93.3 / 100** | Gate 75 | Pass |

Hard fails: none. Spot check 3/3: per-person cost, contractor cap, annual total.

## Output contract

```text
Assumptions: Contractor spend sits outside headcount; travel is a manager estimate (A), not a quote; the plan starts in January with all 12 roles filled.
Verification: C1-C3 checked against the memo, SOW, and renewal notice. Workbook recalculated in LibreOffice, exported to CSV, and recomputed in Python; totals matched. Audit is self-assessed.
Limitations: No contingency or FX line. The 8% renewal increase applies to one vendor only. The model does not forecast revenue.
Next check: Finance should confirm the loaded-cost rate before the review, and the owner should sign off on the travel assumption.
```
