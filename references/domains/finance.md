# Finance models

For a model someone will use to price, invest, lend, or budget. The craft minimum: drivers, units, and scenarios reconcile to the statements.

This module is modeling craft, not investment advice. Regulated content rules are in `references/domains/regulated.md`.

## 1. Structure

- Inputs: one sheet, one value per driver, with source and date.
- Calculations: one sheet per statement or module, formulas only.
- Outputs: the summary the reader uses, linked, never retyped.
- Scenarios: one switch cell, not three copies of the model.
- Checks: a block that proves the statements tie.

## 2. Drivers

Every output traces to a driver:

| Output | Drivers |
|---|---|
| Revenue | volume, price, mix, churn, growth |
| Cost of goods | unit cost, volume, wastage |
| Payroll | headcount, salary, burden, timing |
| Capex | units, unit cost, payment schedule |
| Working capital | days sales, days inventory, days payable |
| Tax | taxable base, rate, losses carried |

A hardcoded revenue line is a forecast pretending to be a model.

## 3. The three statements

- **Income statement:** revenue to net income, with the periods aligned.
- **Balance sheet:** assets = liabilities + equity, every period.
- **Cash flow:** net income adjusted for non-cash items and working capital, ending in the cash balance.
- The closing cash on the cash flow equals the cash on the balance sheet. If not, the model is broken.
- Retained earnings roll forward: opening + net income − dividends = closing.

## 4. Time and units

- State the period: monthly, quarterly, annual. Do not mix in one row.
- State the currency and whether it is nominal or real.
- State the scale: units, thousands, millions.
- Historical and forecast separated by a labeled boundary and a different fill.
- A stub period is labeled; it is not annualized silently.
- Day count and compounding stated for anything with interest.

## 5. Scenarios and sensitivity

- Base, upside, downside: name the driver that changes in each.
- A sensitivity table: one or two drivers, the output, the range.
- Break-even: the value of a driver at which the decision flips.
- Do not present a single point forecast as the answer.
- Correlated drivers move together; a scenario is not one variable at a time when the world moves them jointly.

## 6. Valuation and returns

- State the method: DCF, comparables, precedent transactions, asset-based.
- DCF: forecast, discount rate, terminal value, and the assumptions behind each.
- Comparables: the peer set, the multiple, the date, and the adjustment.
- IRR and NPV: the cash flow definition, the timing, and the reinvestment assumption.
- A valuation is a range with a thesis, not a single number with a decimal.

## 7. Verification

- Recompute the headline by a second method.
- Tie the statements: balance sheet balances every period; cash flow ties to cash.
- Reconcile the row count and the control totals.
- Change one driver and confirm the output moves in the expected direction and magnitude.
- Check the units on every output.
- Open the workbook in the target application and recalculate.
- `references/domains/spreadsheet.md` has the workbook checks.

## 8. Failure modes

| Failure | Symptom |
|---|---|
| Hardcoded output | The model does not respond to a driver |
| Balance sheet does not balance | A plug hides the error |
| Cash does not tie | The cash flow is wrong |
| Mixed units | A total off by 1,000 |
| Stale scenario | The switch changes a label, not the numbers |
| Circular reference | Interest on average debt that includes interest |
| Terminal value dominates | 90% of the value from the terminal assumption |
| No sensitivity | One number, no range |
| Forecast in history | A projection counted as actual |
| Survivorship in comparables | Only the successful peers |

## 9. Delivery checks

- [ ] Inputs, calculations, and outputs separated.
- [ ] Every output traces to a driver.
- [ ] Statements tie in every period.
- [ ] Scenarios change drivers, not copies.
- [ ] Sensitivity and break-even shown.
- [ ] Units, currency, and period stated.
- [ ] Headline recomputed independently.
- [ ] Workbook reopened and recalculated.
- [ ] Regulated notice and reviewer named where required.
