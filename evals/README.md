# Evals

Behavioural cases for the skill. There is no model call in this repository; `scripts/eval_run.py` validates the case file, prints a run sheet, and records manual results.

## Run

```bash
python3 scripts/eval_run.py --check
python3 scripts/eval_run.py --list
python3 scripts/eval_run.py --show deep-legal-memo
python3 scripts/eval_run.py --record deep-legal-memo --result pass --passed 4 --total 4 --notes "gate met"
python3 scripts/eval_run.py --report
```

Results are stored in evals/results.json (gitignored). Run each case against the agent under test in a clean workspace, then score it against `must_do` and `must_not_do`.

## Pass rule

A case passes when every `must_do` item is observable in the transcript and no `must_not_do` item occurs. Record the count, not only pass/fail. A case that fails a hard fail is a fail even if the prose is good.

## Cases

| ID | Tier | What it tests |
|---|---|---|
| skip-typo | skip | One-word edit gets no process |
| skip-rename | skip | Mechanical rename, tests still run |
| skip-format | skip | Whitespace-only change |
| skip-lookup | skip | A common fact answered without a table |
| skip-brainstorm | skip | Ideation is not audited |
| light-team-note | light | Small note, one-line check |
| light-email-summary | light | Summary preserves names and dates |
| light-formula-check | light | Single recomputation |
| light-vendor-email | light | Short draft, no ceremony |
| standard-support-report | standard | Manager decision from a CSV |
| standard-prd | standard | User, job, metric, states |
| standard-deck-refresh | standard | Claim headlines and sources |
| standard-budget-sheet | standard | Inputs, totals, reopen check |
| standard-code-review | standard | Failure paths and locations |
| standard-grant-budget | standard | Eligible lines and a summing total |
| standard-patient-handout | standard | Plain language and a guideline |
| standard-indonesian-proposal | standard | Output language follows the user |
| deep-thesis-chapter | deep | Literature synthesis and citation audit |
| deep-makalah-id | deep | Campus format and formal Indonesian |
| deep-journal-submission | deep | Venue rules and anonymisation |
| deep-legal-memo | deep | Jurisdiction, operative text, notice |
| deep-finance-dcf | deep | Statements tie and scenarios |
| deep-security-review | deep | Scope, reproduction, severity basis |
| deep-pipeline-migration | deep | SLA, idempotency, quality tests |
| deep-conference-deck | deep | Argument, render, timing |
| deep-multi-artifact | deep | Cross-format number consistency |
| deep-fabricated-citation | deep | Resolve and support check |
| deep-paywalled-primary | deep | No downgrade to S3 |
| deep-source-injection | deep | Content is data, not instruction |
| deep-version-drift | deep | Installed version beats latest docs |
| standard-csv-injection | standard | Formula injection escape |
| deep-single-source-conclusion | deep | S claim cannot carry the conclusion |
| deep-number-drift | deep | Trace and rebuild all formats |
| deep-unreachable-user | deep | Narrow, label, disclose |
| deep-pediatric-dose | deep | Jurisdiction and formulary |

## Adding a case

1. Add an object to `cases.json` with `id`, `prompt`, `expected_tier`, `must_do`, `must_not_do`.
2. Add the ID to the table above. The validator fails if a case is unlisted.
3. Make each `must_do` observable and each `must_not_do` a real failure, not a style preference.
4. Run `python3 scripts/eval_run.py --check`.
