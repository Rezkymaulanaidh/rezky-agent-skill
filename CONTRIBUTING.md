# Contributing to Rezky Agent Skill (RAS)

Thanks for helping. This repository is a quality gate, so the contribution rules are stricter than usual. Read the [Code of Conduct](CODE_OF_CONDUCT.md) first.

## Ways to contribute

- **Bug or gap:** open an issue with the failing validator output or a minimal reproduction. If an eval case should have caught it, say which one.
- **Rule change:** open an issue before a large pull request. Rule changes alter behaviour for every user, and the maintainers will ask what failure the change prevents.
- **New domain:** follow [`docs/adding-a-domain.md`](docs/adding-a-domain.md). A module without an eval case will not be merged.
- **New eval case:** add it to [`evals/cases.json`](evals/cases.json), list it in [`evals/README.md`](evals/README.md), and explain what failure it detects.
- **Validator or tooling:** add a unit test in [`tests/test_validate.py`](tests/test_validate.py) with the change.

## Local setup

Python 3.10 or newer. CI runs 3.10 through 3.13. No API keys and no network access are needed for validation.

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/eval_run.py --check
```

All three must pass before a pull request. To run them automatically:

```bash
bash scripts/hooks/install.sh
```

The hook runs the same three commands on every commit.

## What the validator enforces

- **Structure:** required files, frontmatter, folder/name match, a description that states `Use` and `Skip`, all four tiers defined in §1.
- **Numbering:** `## 1.` through `## N.` with no gaps, and section references that point inside the file.
- **Parity:** rubric weights identical in [`SKILL.md`](SKILL.md) and [`assets/scorecard.md`](assets/scorecard.md); hard-fail wording identical in both; gate `75` present in [`README.md`](README.md).
- **Links:** inline and reference links resolve relative to their file; backticked repository paths resolve from the root; anchors exist; no link escapes the repository.
- **Coverage:** every file under `references/`, `assets/`, `examples/`, and `docs/` is named by path or by an explicitly named parent directory.
- **Modules:** each domain has `## 1.`, `Failure modes`, `Delivery checks`, and at least 1500 bytes.
- **Examples:** no scratch paths, final fenced block is the contract, labels in order, nothing after it.
- **Evals:** at least 24 cases, unique IDs, valid tiers, all four tiers covered, non-empty `must_do` and `must_not_do`, every ID listed in `evals/README.md`.
- **Version:** `VERSION` is semver, appears in `CHANGELOG.md`, and matches `metadata.version` and the plugin license in [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json).
- **Repo:** `.gitignore` contains `.ras/`; the workflow runs the validator, the tests, and the eval check.

There is no hard size cap. `SKILL.md` warns above 40 KB and the description warns above 1024 characters, because most runtimes truncate there. Move detail into a reference instead of trimming meaning.

## Style

- Rules in the imperative. "Name the locator", not "locators should be named".
- One decision per section. If a section needs two, split it.
- Tables for comparisons, prose for reasons. A table of adjectives is not a rule.
- Every claim in a reference needs a reason. If the reason is "it is best practice", cut the claim or name the practice.
- No copied text from a source whose license forbids it. Ideas are fine. This repository is MIT; CC BY-NC material must be rewritten.
- Match the surrounding voice. The README is explanatory; the references are operational.

## Pull request process

1. Fork and branch.
2. Make focused changes. Do not reformat unrelated files.
3. Update the affected reference, example, and eval together. A rule without a test is a suggestion.
4. Run the three checks.
5. Update `VERSION` and `CHANGELOG.md` for any behaviour change: patch for a fix, minor for a new module or check, major for a renamed rule or section.
6. Open the pull request and complete the checklist.

## Review

A reviewer will ask:

- Which failure does this prevent, and can an eval case reproduce it?
- Does the new text contradict an existing rule? Search the other references before adding.
- Is every new file named where an agent will find it?
- Does the change keep the contract and labels stable for 2.x?

## License

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
