# Migrating from 1.x to 2.0

2.0 is a rewrite. The package name, file names, section numbers, claim labels, and the four-block contract stay the same, so an existing install keeps working. The rules that decide behaviour changed, and three of them changed in ways that produce different output.

If you only used the skill, read [What changes in practice](#what-changes-in-practice). If you forked it or wrote against the validator, read all of this.

## Why

The 1.x rules contradicted each other:

- The activation gate said "at least two hold", then the mode rules defaulted anything not excluded to Hard. The gate never decided anything.
- The evidence table said one row per material claim and also said keep rejected sources as rows. A claim with two sources could not fit without bundling.
- The research budget allowed 12 searches while the coverage rule asked for two independent sources per claim. Ten claims needed twenty sources.
- A "round" in the fix loop had no definition, so the three-round cap had no unit.

2.0 removes the contradictions rather than patching around them.

## Breaking changes

| 1.x | 2.0 | What to do |
| --- | --- | --- |
| `skip` / `advisory` / `hard` modes | `skip` / `light` / `standard` / `deep` tiers | Rename in prompts, evals, and scripts. `advisory` maps to `light`, `hard` maps to `standard` or `deep`. |
| Gate 12/15, unweighted | Gate 75/100, weighted, plus Accuracy >= 2 and Traceability >= 2 | Re-score; old totals do not convert. |
| 8 hard fails | 10 hard fails, one condition each | Re-read the list; #5 was split. |
| Fixed 12-search budget | Tier guide: Light 0-2, Standard ~6, Deep ~15 | Remove the assumption that a run stops at 12. |
| Mandatory fresh verifier subagent | Optional; deterministic fallback with **self-assessed** disclosure | If your runtime has no subagents, record the fallback in the contract. |
| SKILL.md capped at 10.5 KB, description at 600 chars | No hard cap; warnings at 40 KB and 1024 chars | Nothing to do; the validator no longer fails on size. |
| Contract always four blocks | Light uses a one-line `Checked:` note | Update templates that always emit four blocks for small tasks. |
| No state | `.ras/<task-slug>/` | Add `.ras/` to `.gitignore`; delete the directory at the end of a run. |

## Re-scoring

The weighted rubric converts a 0-3 score to points:

| Score | Accuracy (30) | Traceability (25) | Completeness (20) | Domain craft (15) | Structure (10) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 10 | 8.3 | 6.7 | 5 | 3.3 |
| 2 | 20 | 16.7 | 13.3 | 10 | 6.7 |
| 3 | 30 | 25 | 20 | 15 | 10 |

Points are rounded to one decimal before summing; the gate is 75. An old 12/15 was an average of 2.4. If every dimension scored 2.4, the new total is 80, which passes. But a document that reached 12/15 with Accuracy 2 and Structure 3 may now score 20 + 16.7 + 13.3 + 10 + 10 = 70 and fail, because accuracy carries more weight. That is intentional.

Do not convert a recorded 1.x score by arithmetic. Re-run the audit with the new scorecard.

## File map

Kept: `SKILL.md`, `README.md`, `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `references/evidence.md`, `references/anti-slop.md`, `references/iteration.md`, `references/domains/`, `assets/evidence-table.md`, `assets/scorecard.md`, `examples/`, `evals/`, `scripts/validate.py`, `tests/`.

Added: `references/integrity.md`, `references/artifacts.md`, `references/academic/` (citations, literature-review, structure, submission), `references/domains/` (product, finance, data-engineering, health-education, grant-legal, academic-id), `scripts/eval_run.py`, `docs/adding-a-domain.md`, `docs/migration-v2.md`, `VERSION`, `CHANGELOG.md`.

Removed: nothing. The old files are rewritten, not deleted, so links keep resolving.

## What changes in practice

- Small tasks get smaller. A typo, a rename, a lookup, or a formatting fix is Skip and costs one read. A team note or an email summary is Light: one domain read, one-line check, no scorecard.
- A memo or a short report is Standard. It reads `references/evidence.md` only when it makes claims, and `references/artifacts.md` only when it generates a file.
- A thesis chapter, a journal submission, a legal memo, or a multi-artifact deliverable is Deep. It can use a subagent for audit; without one it says **self-assessed** and cannot claim Accuracy 3.
- Evidence rows are per claim-source pair, so a claim with two sources has two rows and one Claim ID. Coverage counts distinct Claim IDs.
- The run writes state to `.ras/` so a compacted context can resume. The directory is ignored by git and deleted at the end.

## If you forked

- The validator is stricter: section-number sequence, weighted parity, hard-fail wording parity between `SKILL.md` §7 and `assets/scorecard.md`, module content checks, anchor checks, version parity, and eval coverage.
- `README.md` must contain `75` and name every module path or its parent directory.
- `VERSION` must be semver, match `CHANGELOG.md`, and match `.claude-plugin/marketplace.json`.
- `.gitignore` must contain `.ras/`.
- The workflow must run `scripts/validate.py`, the unit tests, and `scripts/eval_run.py --check`.

Run this before opening a pull request:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/eval_run.py --check
```

## Rollback

The 1.x release is tagged. `git checkout 1.0.0` restores it. Nothing in 2.0 writes to the old paths, so a rollback only needs the install directory replaced.

## Compatibility promise

Within 2.x, file names and section numbers will not change. New sections are appended. A change that removes or renumbers a section is a major version.
