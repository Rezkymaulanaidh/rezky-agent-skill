# Rezky Agent Skill (RAS)

Formerly Deep Craft Studio.

An agent skill for work that will be judged: research papers, reports, articles, slide decks, spreadsheets, multi-file code, and data analysis. It turns "be thorough" into tool-based checks on the deliverable, second-pass review hooks, and gates that can fail. The repository's own CI adds structural checks on the skill package (`scripts/validate.py`).

RAS follows the Agent Skills format (a folder with `SKILL.md`). Claude Code, OpenCode, Codex, and Cursor each read it from the paths in the install table below. Paths were checked against the [OpenCode](https://opencode.ai/docs/skills), [Codex](https://developers.openai.com/codex/skills), and [Cursor](https://cursor.com/docs/skills) docs in December 2026; re-check them if an install does not show up.

## What it adds

| Artifact | Purpose |
|---|---|
| Brief | Audience, success criteria, constraints, unknowns, failure modes, mode |
| Evidence table | One row per material claim: source, tier, date, support |
| Confidence labels | V (verified), S (single source), A (assumption), U (unverified) |
| Scorecard | Five dimensions, 0-3; gate at 12/15 and no zero |
| Fix loop | Blockers first, progress-bounded (up to 3 rounds), regression checks |
| Output contract | Assumptions, verification summary, limitations, next check |

## Activation

Run when at least two hold:

- An external audience judges the output.
- Material claims need evidence beyond common knowledge.
- The artifact is expensive to reverse: published, sent, deployed, graded.
- Scope spans multiple files, >100 lines of non-mechanical output, or multi-step synthesis.

Exclusions override the gate: quick factual answers, single-line edits, formatting changes, lookups, brainstorming, and mechanical refactors with a passing test suite. A borderline task runs Phase 1 and Phase 5 in light mode directly from `SKILL.md`.

Mode is chosen before work starts:

| Mode | Use when | If the gate fails |
|---|---|---|
| Hard gate | External audience, graded/published/deployed, legal/financial/medical/security-critical, irreversible, user says "final" | Cannot declare done; fix loop; residual defects reported |
| Advisory | Internal draft, exploration, or user signals "draft", "quick", "explore", "advisory" | Score and disclose; user decides |

If intent on an external-facing deliverable is ambiguous, default to Hard gate and disclose the assumption.

## Install

Requires an agent that loads `SKILL.md` skills. The Skills CLI declares Node.js 22.20 or later; npm only warns on older versions, so it can run and then fail on a newer JavaScript API. On Node below 22, use the manual install, which needs no Node at all, or pin the last CLI release that still supports Node 18.

### Skills CLI

```bash
npx skills add Rezkymaulanaidh/rezky-agent-skill
```

Add `-g` for every project, or `-a claude-code -a opencode` to target agents. On Node 18 to 21, pin the last release that supports them:

```bash
npx skills@1.4.0 add Rezkymaulanaidh/rezky-agent-skill
```

### Manual

Clone the repository, then copy the folder into a path your agent reads.

```bash
git clone https://github.com/Rezkymaulanaidh/rezky-agent-skill.git
```

| Agent | Project scope | User scope |
|---|---|---|
| Claude Code | `.claude/skills/rezky-agent-skill/` | `~/.claude/skills/rezky-agent-skill/` |
| OpenCode | `.opencode/skills/rezky-agent-skill/` | `~/.config/opencode/skills/rezky-agent-skill/` |
| Codex | `.agents/skills/rezky-agent-skill/` | `~/.agents/skills/rezky-agent-skill/` |
| Cursor | `.cursor/skills/rezky-agent-skill/` or `.agents/skills/rezky-agent-skill/` | `~/.cursor/skills/rezky-agent-skill/` or `~/.agents/skills/rezky-agent-skill/` |

Restart the agent if the skill does not appear.

## How it runs

Five phases, each with an artifact. Working copies (Brief, Evidence table, Scorecard) live in temp so project roots stay clean; the deliverable goes where the user asked:

| Phase | Question | Artifact |
|---|---|---|
| 1. Scope | What does good mean, and what would fail? | Brief: audience, success criteria, constraints, unknowns, failure modes, mode |
| 2. Research | What do we need, and where? | Evidence table (`assets/evidence-table.md`) |
| 3. Verify | Is each material claim true, current, supported? | Verification notes with deterministic checks and V/S/A/U labels |
| 4. Build | What is the craft minimum? | The deliverable |
| 5. Audit | Does it pass, and what is broken? | Inline scorecard plus output contract (a filed `assets/scorecard.md` only when requested) |

Load only the active task's references, at the phase that needs them: `references/evidence.md` plus one `references/domains/*.md` for a standard run, `references/anti-slop.md` only when `humanizer` is absent, `references/iteration.md` only after a failed gate. `SKILL.md` holds the full workflow and reference map, and `examples/api-migration-note.md` shows an end-to-end worked example.

## Composing with other skills

RAS owns evidence, the gate, and the contract. A craft skill owns its craft, and one owner per dimension keeps the two from fighting.

| Skill | Owner of | RAS adds |
|---|---|---|
| `humanizer` | The prose rewrite | Labels and locators before the rewrite; restores any claim it drops |
| `karpathy-guidelines` | Code change discipline: smallest diff, no speculative abstraction | The audit gate on top; the 1/2/3-use rule is identical in both |
| A taste or design skill | Aesthetic and UX judgement | Claim and hard-fail checks after; taste cannot overrule a hard fail |

When they disagree, the narrower skill wins for its artifact, RAS keeps the gate, and the output contract names the conflict.

Three rules are deliberately identical in both places, so no file contradicts another: the 1/2/3-use abstraction rule (RAS section 6, karpathy §2), "a sentence carrying a true specific cannot be slop" (RAS section 6, humanizer §1), and verify by running rather than by reading (RAS section 5, karpathy §4). RAS Phase 1 (audience and success criteria) also supplies the reader that humanizer §26 needs to decide what to leave out.

## What counts as done

Five dimensions, scored 0-3: accuracy, completeness, domain craft, structure, traceability. The gate requires no zero and at least 12/15. An accuracy score of 3 needs every material claim to be `V`; `S` and `A` claims are allowed only off the main conclusion and must be disclosed.

Eight hard fails block completion regardless of score: an unresolvable citation, a number with no source, an API absent from the claimed version, a missing or mismatched file/line/figure reference, a generated file that will not open (or leftover temp artifacts), an unmet requirement, placeholder text, and a material U claim in hard mode or a hidden limitation.

To reduce self-verification bias, run deterministic checks (tests, linters, HTTP/file checks, script calculations) before scoring, and delegate Phase 5 Audit + the 3-claim hard-mode spot check to a fresh verifier subagent when the runtime supports it.

If the gate fails, `references/iteration.md` fixes blockers first and stops on pass, oscillation/zero net progress, or after at most 3 rounds. Scores are never raised to close a gap.

## Repository layout

```
rezky-agent-skill/
  SKILL.md                       # entry point and reference map
  README.md                      # this file
  LICENSE                        # MIT License
  .gitignore                     # local artifacts and agent installs
  .github/workflows/validate.yml # CI: runs validator and unit tests
  scripts/validate.py            # frontmatter, naming, link, parity, budget, and orphan checks
  tests/test_validate.py         # deterministic tests for the validator
  evals/                         # local LLM behavioral evaluation cases
  examples/                      # worked examples: one passing run, one failing gate
  references/
    evidence.md                  # source tiers, query ladder, per-type checks, AI failure modes
    anti-slop.md                 # fallback prose tests when humanizer is absent
    iteration.md                 # defect and progress-bounded fix loop
    domains/
      academic.md                # papers, reports, articles
      slides.md                  # slide decks
      spreadsheet.md             # spreadsheets
      code.md                    # code
      analysis.md                # data analysis
  assets/
    evidence-table.md            # one row per claim
    scorecard.md                 # five-dimension 0-3 scoring
```

## Limits and design tradeoffs

- Self-audit is not independent proof. An LLM checking its own prose in the same context shares correlated errors. RAS mitigates this with deterministic tool checks first and verifier subagent delegation where available, but cannot eliminate model error when running single-agent without tools.
- Process is not substance. RAS produces an inspectable audit trail and surfaces gaps; it does not replace the reader's judgment, so for high-stakes decisions run the `Next check` yourself.
- Paywalled S1 sources. Never trade a paywalled S1 paper for a low-tier open blog just because it is crawlable; the fallback rule is in SKILL.md section 5.
- Prompt budget and latency. `SKILL.md` is capped at 10.5 KB and its description at 600 characters, both enforced by the validator, so the always-loaded cost cannot creep back. A standard run reads two reference files; the rest load only at the phase that needs them.
- Validation vs live LLM evals. CI runs deterministic structural, parity, budget, and orphan checks (`scripts/validate.py`, `tests/test_validate.py`) with zero external API keys; behavioral LLM compliance cases live in `evals/` for local runs.

## Validation

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

The validator checks the full MIT `LICENSE` text, frontmatter, the skill name and folder match, description length, internal references, cross-file section/rubric parity, the `SKILL.md` size and description budgets, orphaned reference files, the cross-skill handoff section, example output contracts (no temp-path locators), and eval case structure. CI runs both commands on every push and pull request.

## Contributing

Contributions are welcome. Open an issue for a bug or a proposed change, or send a pull request for a focused fix. Keep each pull request to one change and state what it fixes.

By contributing, you agree that your contribution is licensed under the MIT License and that maintainers may merge, update, and improve it. Your name and the change stay in the repository history. Before opening a pull request, run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v`.

## Disclosure and license

This repository (its rules, documentation, examples, and helper scripts) was designed, written, and refined with AI assistance under the direction of `Rezkymaulanaidh`.

It is licensed under the MIT License (`LICENSE`). You may use, copy, modify, merge, publish, distribute, sublicense, or sell it for any purpose, provided you keep the copyright notice and credit `Rezkymaulanaidh`.

The project is provided "as is", without warranty of any kind. You use and adapt it at your own risk; `Rezkymaulanaidh` is not liable for any bugs, data loss, financial loss, or other damage resulting from using these skills or scripts.

## Author

Rezkymaulanaidh
