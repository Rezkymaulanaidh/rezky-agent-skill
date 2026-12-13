# Iteration

What to do when the gate fails. Load only after a failed audit; a passing run does not need this file.

## 1. When to iterate

Run the loop when any of these is true:

- Weighted total is below 75.
- Accuracy or Traceability is below 2.
- A hard fail is present.
- A spot check failed.
- The user rejected the deliverable for a stated quality reason.

Do not iterate because the draft "could be better". That is polish, and it is how a three-hour task becomes three days.

## 2. Defect record

Every defect gets a row. No defect, no fix.

| ID | Dimension | Severity | Location | Defect | Fix | Verified |
|---|---|---|---|---|---|---|

- **Location** is precise: file and line, slide number, cell, claim ID, section.
- **Defect** states what is wrong, not what to do.
- **Fix** states the change in one line.
- **Verified** is `yes/no` plus the check that proved it.

The record is the audit trail. A fix without a verified row is a claim, not a repair.

## 3. Severity

| Severity | Definition | Examples |
|---|---|---|
| **Blocker** | Ships a false or unsafe claim, or breaks the artifact | Unresolvable citation, wrong number, file will not open, secret exposed |
| **Major** | A reader would reject or misread the work | Missing requirement, S claim carrying the conclusion, broken structure |
| **Minor** | Quality, not correctness | Awkward transition, inconsistent capitalization, tight margin |

A minor is never fixed before a blocker. A blocker is never deferred because the fix is large; narrow the deliverable instead.

## 4. Fix order

1. Blockers, cheapest first. A one-line removal beats a rewrite.
2. Majors that share a root cause, fixed together.
3. Majors that are independent, highest impact first.
4. Minors only after the gate passes.

A fix that creates a new defect is not a fix. Re-run the deterministic check that covers both.

## 5. Rounds and progress

A **round** is one audit, the fixes it produced, and a re-audit with fresh checks. Not a fix, not a draft, not a reread.

Track two numbers per round:

- Open blockers and majors.
- Weighted score.

Progress means the count of open blockers and majors went down, and the score did not fall. Fixing three majors while adding one blocker is not progress; it is churn.

The hard cap is three rounds. The cap exists because the fourth round rarely changes the verdict and always costs context. If the cap is reached, ship the best version with a residual report, or escalate with a specific blocker.

## 6. Stop conditions

Stop on the first that applies:

- Gate passes with zero hard fails.
- Zero net progress across a round.
- Oscillation: two rounds undo each other.
- Three rounds used.
- A blocker needs access or a decision only the user can provide.
- The remaining defects are all minor and the user accepts them.

Stopping is a decision to report, not a failure. Say what remains and why.

## 7. Re-audit

- Use fresh tool calls. Do not trust the previous run's output.
- Re-check the fixed claims against the raw source, not against your fix note.
- Re-run the whole hard-fail list; a fix in one place can break another.
- If a subagent is available and the tier is Deep, the re-audit may use a new one. Otherwise state **self-assessed**.
- A score may fall after a fix. Report it; do not massage it back up.

## 8. Score discipline

- Score the dimension, not the effort.
- Every score has a locator: a claim ID, a file line, a slide, a test.
- Do not raise Accuracy because the prose improved.
- Do not lower Structure because the topic is hard.
- A hard fail blocks regardless of score; a 95/100 with a fabricated citation is a fail.
- When two auditors disagree, the stricter verdict stands until evidence resolves it.

## 9. Residual report

When stopping before a pass, end with:

```text
Verdict: Fail (or Advisory pass)
Rounds used: N of 3
Resolved: blockers X, majors Y, minors Z
Remaining:
- [ID] severity - location - what is still wrong - why it was not fixed
Residual risk: what a reader should not rely on
Next action: the one thing that would unblock the rest
```

Keep it short enough to act on.

## 10. Anti-patterns

| Anti-pattern | What it looks like | Guard |
|---|---|---|
| Score inflation | Raising a number to clear the gate | Score from evidence only |
| Cosmetic loop | Rewording instead of fixing the defect | Fix the row, verify the row |
| Infinite polish | Round four, five, six with no blocker | Three-round cap |
| Silent downgrade | Cutting a claim and hiding the cut | Disclose the scope change |
| Audit theater | Filling a scorecard nobody reads | Locator per score |
| Premature done | "Looks good" without a check | Deterministic check first |
| Fix cascade | One change breaks three others | Re-run the full hard-fail list |
| Blame shifting | "The source was wrong" | The deliverable is still yours |
