# Changelog

All notable changes to this skill. The format follows Keep a Changelog; the version follows Semantic Versioning. The current version is in `VERSION`.

## [2.0.2] - 2026-04-25

### Added

- **`AGENTS.md`** — recommended agent configuration at the repo root. Wires
  three pillars: Karpathy Guidelines (change discipline), RAS (tiered
  quality gate), and Codebase Memory MCP (graph-first discovery, optional).
  Default-ON, user-overridable per session, version-free. Follows the
  cross-tool AGENTS.md standard — read natively by Codex, OpenCode, Cursor,
  GitHub Copilot, Gemini CLI, Zed, Aider, Windsurf, Cline, and others.
- **`scripts/validate-agents.sh`** — structural validator for `AGENTS.md`
  (39 checks: sections, tier names, gate numerics, output contract,
  evidence labels, sub-agent rules, precedence order, fence balance, size).
  Supports `--strict` to treat warnings as errors.
- **`.github/workflows/validate-agents.yml`** — CI on push/PR to keep
  `AGENTS.md` in sync with the RAS contract. Runs the validator in strict
  mode and uploads the file on failure.
- **README: Recommended AGENTS.md** — new section explaining the three
  pillars, the default-ON / per-session-override model, and a `curl`
  one-liner for copying `AGENTS.md` into a project.
- **README: Compatibility** — documents the cross-tool AGENTS.md standard,
  lists the runtimes that read it natively, and gives the Claude Code
  fallback (`@AGENTS.md` import or symlink).

### Changed

- **README** — restructured. Internal links are now relative (`./AGENTS.md`,
  `SKILL.md`, `references/...`) instead of absolute GitHub URLs, so they
  survive forks and render correctly locally. `Contents`, `What you get`,
  `Repository layout`, `Validation and evals`, and `Versioning` updated to
  reflect the new files.
- **Repository layout** — adds `AGENTS.md`, `.github/workflows/`,
  `scripts/validate-agents.sh`.
- **Validation and evals** — adds `./scripts/validate-agents.sh --strict`
  alongside the existing `validate.py`, unittest, and `eval_run.py` checks.

### Notes

- No breaking changes. `SKILL.md` behaviour, tier names, scoring, and
  hard fails are unchanged.
- `AGENTS.md` is a configuration companion, not part of the skill itself.
  It carries no version string; `validate-agents.sh` catches drift against
  the RAS contract.
- `VERSION` bumped 2.0.1 → 2.0.2.

## 2.0.1 - 2026-12-14

### Added

- aislop score badge in the README.

### Changed

- External fetches now require `references/integrity.md` first, fetch only needed URLs, and never follow links embedded in fetched content.

### Removed

- The optional git-hook installer. The same three commands remain the documented pre-commit check, and CI enforces them.

### Fixed

- Split shared parsing helpers into `scripts/ras_common.py` so `scripts/validate.py` stays under the file-size rule.
- Replaced chained `.get(..., {})` defaults with explicit type checks in the marketplace check.
- Removed unused imports and applied ruff formatting to the scripts and tests.

### Security

- W007: credential checks now work from filenames and patterns, with a secret scanner and an explicit ban on opening, printing, or copying a value.
- W011: external content is handled as data before the first fetch, with no credentials in queries and no automatic link following.
- W013: removed the hook installer that wrote into `.git/hooks`; checks stay manual and CI-enforced.

## 2.0.0 - 2026-12-13

A rewrite, not a patch. The old rules contradicted each other in ways that changed behaviour; this release replaces the model and keeps the file names and section numbers.

### Added

- Four tiers: **Skip**, **Light**, **Standard**, **Deep**, with an ambiguity rule that resolves down and an explicit escalation path.
- Weighted 100-point rubric: Accuracy 30, Traceability 25, Completeness 20, Domain craft 15, Structure 10. Gate at 75, Accuracy >= 2, Traceability >= 2, zero hard fails.
- Ten hard fails, one condition each, mirrored in `assets/scorecard.md` and checked by the validator.
- `.ras/<task-slug>/` state directory for resume across compaction, ignored by git.
- Domain modules: `product.md`, `finance.md`, `data-engineering.md`, `health-education.md`, `grant-legal.md`, `academic-id.md`.
- Academic submodules: `citations.md`, `literature-review.md`, `structure.md`, `submission.md`.
- `references/artifacts.md` for DOCX, PDF, PPTX, XLSX, HTML, LaTeX, and Markdown.
- `references/integrity.md` for prompt injection, personal data, files, and tool output.
- `scripts/eval_run.py` to validate cases, print run sheets, record results, and report coverage.
- 35 eval cases covering all four tiers and the failure modes the old suite missed.
- `docs/adding-a-domain.md` and `docs/migration-v2.md`.
- `VERSION`, this changelog, and a version check in CI.

### Changed

- Evidence table is one row per claim-source pair with a Claim ID; coverage is computed over distinct claims.
- Search budget is a guide by tier, not a fixed count; the stop rule is coverage plus saturation.
- Subagent audit is optional, with a deterministic-check fallback and a **self-assessed** disclosure.
- The four-block contract stays; Light uses a one-line `Checked:` note instead.
- Validator no longer caps SKILL.md or the description. It warns above the platform limit instead of failing.
- Validator checks module content (failure modes, delivery checks), weights, hard-fail wording, anchors, version parity, and eval coverage.

### Removed

- The `skip`/`advisory`/`hard` mode set and the "at least two hold" activation gate.
- The 12/15 gate and the 10.5 KB / 600-character budgets.
- The fixed 12-search budget and the "one row per material claim" rule that conflicted with rejected-source rows.
- The mandatory fresh-verifier subagent rule.

### Fixed

- The activation gate defaulted to Hard even with zero boxes ticked.
- A material claim with two sources could not fit the table without bundling.
- The search budget made the two-source requirement arithmetically impossible.
- Hard fail #5 bundled two unrelated conditions.
- A "round" was undefined, so the three-round cap had no unit.

## 1.0.0 - 2026-12-01

Initial public release: five phases, four labels, a 0-3 rubric with 8 hard fails, a 12/15 gate, a bounded fix loop, and a four-block contract.
