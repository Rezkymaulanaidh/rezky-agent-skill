# Contributing to Rezky Agent Skill (RAS)

Thank you for your interest in contributing to **Rezky Agent Skill (RAS)**.
Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md) when
participating in this repository.

## How to Contribute

- **Report bugs or gaps:** Open an issue using the Bug Report template and
  include reproduction steps or failing validator output.
- **Propose improvements:** Open an issue using the Feature Request template to
  discuss changes to workflow rules, domain modules, or validator checks before
  sending a large pull request.
- **Submit a pull request:** Keep each pull request focused on a single change
  and clearly state what it fixes or improves.

## Local Setup & Validation

This repository uses Python (tested in CI on Python 3.12 via
[`.github/workflows/validate.yml`](.github/workflows/validate.yml)) with no
external API keys required for structural validation.

Before opening a pull request, run both commands from the repository root and
confirm they pass:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

## Repository Guidelines

When editing skill files, references, examples, or evals, keep the following
validator-enforced constraints in mind:

- **Prompt budgets:** [`SKILL.md`](SKILL.md) is capped at 10.5 KB and its
  frontmatter `description` is capped at 600 characters.
- **Parity:** Hard-fail wording and rubric dimensions must stay aligned between
  [`SKILL.md`](SKILL.md) and [`assets/scorecard.md`](assets/scorecard.md).
- **Links & orphans:** Every markdown link and backticked repository path
  outside code blocks must resolve, and reference files must not be orphaned.
- **Examples & evals:** Example output contracts must appear in the final fenced
  block in order with no temp-path locators, and eval cases must match the
  expected schema and run modes.
- **Tests:** Add or update deterministic unit tests in
  [`tests/test_validate.py`](tests/test_validate.py) when modifying
  [`scripts/validate.py`](scripts/validate.py).

## Pull Request Process

1. Fork the repository and create a branch for your change.
2. Make focused, minimal edits and update relevant documentation or tests.
3. Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v`.
4. Open a pull request and complete the PR checklist.

## License

By contributing, you agree that your contributions will be licensed under the
[MIT License](LICENSE).
