# Spreadsheets and models

For a workbook someone will open, edit, or audit. The craft minimum: inputs, calculations, and outputs are separated, and every total traces to cells.

## 1. Layout

Three zones, visible and labeled:

- **Inputs:** the only hardcoded numbers. One value per cell, with unit, source, and date in the header.
- **Calculations:** formulas only. No typed numbers except structural constants such as 0 or 1, and those get a note.
- **Outputs:** the tables and charts the reader uses. Values may be linked, never retyped.

Put the zones on separate sheets when the model is more than a screen. A reader should find the inputs in under ten seconds.

## 2. Inputs

- One row per record; one column per field. No merged cells in data ranges.
- A header row with name, unit, and source.
- Data validation on categorical fields and bounded numbers.
- No blank rows inside a table; they break sorting and formulas.
- Dates are real dates, not text. Numbers are numbers, not text with a comma.
- Use named ranges for inputs other sheets reference (`tax_rate`, not `Inputs!$C$7`).

## 3. Formulas

- One formula pattern per column; fill down, do not retype.
- Explicit ranges (`SUM(B2:B101)`), not whole columns (`SUM(B:B)`), which pick up headers and totals.
- No magic numbers inside formulas. A rate belongs in an input cell with a name.
- Guard division by zero: `IFERROR` or an explicit `IF(denominator=0,...)`.
- Guard text-that-looks-numeric and blanks at the boundary.
- Keep the calculation chain visible: one step per column where practical.
- Use `ROUND` at the presentation boundary, not in the middle of the chain.

## 4. Totals and checks

- Every total points at a range the reader can see.
- A control total reconciles to the source: row count, sum, or a hash.
- A checks block at the top or bottom: `Assets - Liabilities - Equity = 0`, `Rows in = rows out`, `Sum of parts = total`.
- Conditional formatting marks a failed check, and the label says what failed.
- No hidden rows or sheets in a delivered model unless the contract names them.

## 5. Model design

For a financial or operational model:

- Drivers first: volume, price, rate, churn. Every output is a formula of drivers.
- Units in every header. A column that mixes thousands and millions is a defect.
- Time axis consistent: monthly or annual, not both in one row.
- Scenarios as a switch, not three copies of the model. One input cell changes the case.
- Historical and forecast separated by a labeled boundary and a different fill.
- Circular references are a design error, not a feature; break them with a stated assumption.

## 6. Build and verify

```bash
soffice --headless --convert-to csv --outdir build/check model.xlsx
```

- Recompute the headline by a second method: a hand calculation, a pivot, or a separate script.
- Reconcile the row count and the control total.
- Spot-check five rows against the source.
- Check hidden rows, hidden sheets, filters, and stale cached values.
- Recalculate after any edit; a cached value can be wrong.
- Open in the target application, not only in the generator.

## 7. Presentation

- Freeze the header row and the first column.
- Set column widths and number formats; no `####`.
- A dashboard sheet with the three numbers that matter, each with its unit and date.
- Charts: bar starts at zero, line may not, source line with period and n.
- Print area and page setup if it will be printed.
- Protect formula cells if the workbook is for a non-technical user; leave inputs unlocked.

## 8. Security

- A cell beginning with `=`, `+`, `-`, or `@` from an untrusted source can execute on open. Escape it or import as text.
- No macros in a deliverable unless declared and necessary.
- No personal data in hidden columns; hiding is not redaction.
- External links and queries: declare the source and what happens when it is offline.

## 9. Failure modes

| Failure | Symptom |
|---|---|
| Hardcoded total | The total does not move when an input changes |
| Mixed units | A total off by a factor of 1,000 |
| Whole-column sum | The header or a subtotal is counted twice |
| Text number | `SUM` ignores a column |
| Merged cells | Sorting breaks |
| Stale cache | The file shows an old value |
| Hidden sheet | A number in the summary cannot be traced |
| Circular reference | The model converges to a wrong value |
| No checks block | An imbalance ships unnoticed |
| Formula injection | A pasted value executes |

## 10. Delivery checks

- [ ] Inputs, calculations, and outputs separated and labeled.
- [ ] Only inputs are hardcoded.
- [ ] Every total traces to a visible range.
- [ ] Control totals and checks pass after recalculation.
- [ ] Five rows spot-checked against the source.
- [ ] Hidden rows and sheets reviewed.
- [ ] Reopened in the target application; no `####`, no broken chart.
- [ ] Units, dates, and sources in the headers.
