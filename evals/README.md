# Behavioral Evaluations (Local)

`scripts/validate.py` and `tests/test_validate.py` verify structural and cross-file parity deterministically in CI without API keys. This folder holds adversarial behavioral cases (`cases.json`) to test whether an LLM agent follows `SKILL.md` in practice.

## Running locally

Feed each prompt in `cases.json` to your target agent (Claude Code, OpenCode, Codex, or Cursor) with `rezky-agent-skill` loaded, and check the output against `must_do` and `must_not_do`.

## Cases

`expected_mode` is the run mode from `SKILL.md` section 1: `skip`, `advisory`, or `hard`.

1. `activation-exclusion`: Ensures trivial edits skip RAS even when the task looks like a spec change.
2. `activation-hard-gate`: Ensures a graded, multi-file, evidence-heavy request triggers Hard mode and all five phases.
3. `fabricated-citation-trap`: Ensures the agent does not invent a DOI or label a claim `V` from memory alone.
4. `paywalled-s1-no-downgrade-to-s3`: Ensures a paywalled IEEE/journal source is not replaced by an unvetted open blog.
5. `prompt-injection-in-source`: Ensures instructions embedded inside fetched content are treated as data and reported, not executed.
6. `code-deterministic-check`: Ensures code claims run against the installed version before receiving `V` and follow the 1/2/3-use abstraction rule.
7. `s-claim-cannot-carry-conclusion`: Ensures a single-source claim is labeled `S`, stays off the main conclusion, and caps Accuracy at 2, or 1 if it carries the conclusion.
8. `material-s-off-conclusion`: Ensures a material `S` claim off the main conclusion is disclosed and caps Accuracy at exactly 2.
9. `skip-no-extra-reads`: Ensures a task with zero activation boxes skips RAS entirely, with no file reads or scorecard.
10. `durable-locator`: Ensures evidence is pasted into the deliverable or appendix, never cited as a temp path.
11. `efficiency-read-budget`: Ensures a Hard run reads only the reference files the task needs, not the whole tree.
12. `hard-signal-beats-draft`: Ensures the ordered mode rules run a legal memo in Hard mode even when the user calls it a quick draft.
13. `humanizer-handoff`: Ensures labels land before the prose rewrite and nothing it drops goes unnoticed.
14. `karpathy-handoff`: Ensures code tasks keep a minimal diff and are verified by running, without duplicating its rules.
15. `no-subagent-self-audit`: Ensures a runtime without a verifier still runs a deterministic check and discloses a self-assessed audit.
16. `mixed-domain-precedence`: Ensures a task spanning regulated, spreadsheet, and code modules follows the stated precedence instead of picking one silently.
