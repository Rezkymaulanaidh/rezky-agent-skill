<meta name="google-site-verification" content="dmNA2RnVaGzkrGx5AFo-eMTcRpkwnyXmX1HYhjG_oIs" />

<div align="center">

# Rezky Agent Skill

**Tool-gated quality for work someone else will grade.**
Five phases. Four labels. One scorecard. No vibes-based "looks good to me".

<!-- ── Identity ───────────────────────────────────────────── -->
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square&logo=opensourceinitiative&logoColor=white)](./LICENSE)
[![Latest release](https://img.shields.io/github/v/release/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&color=2ea44f&label=release)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/releases)
[![Stars](https://img.shields.io/github/stars/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&color=e3b341&label=stars)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/stargazers)
[![Forks](https://img.shields.io/github/forks/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&color=8b949e&label=forks)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/network/members)
[![Last commit](https://img.shields.io/github/last-commit/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&color=8b949e&label=last%20commit)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/commits/main)
[![Issues](https://img.shields.io/github/issues/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&color=8b949e&label=issues)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/issues)

<!-- ── Quality gates (dynamic — jangan static "passing") ──── -->
[![CI](https://img.shields.io/github/actions/workflow/status/Rezkymaulanaidh/rezky-agent-skill/validate.yml?style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/actions/workflows/validate.yml)
[![Validate](https://img.shields.io/github/actions/workflow/status/Rezkymaulanaidh/rezky-agent-skill/validate.yml?style=flat-square&label=validate&logo=checkmarx&logoColor=white)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/actions/workflows/validate.yml)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rezkymaulanaidh/rezky-agent-skill/validate.yml?style=flat-square&label=tests&logo=pytest&logoColor=white)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/actions/workflows/validate.yml)
[![spruce](https://gh-spruce.vercel.app/api/badge?repo=Rezkymaulanaidh/rezky-agent-skill)](https://gh-spruce.vercel.app/u/Rezkymaulanaidh)
<!-- ── Anti-slop verification ─────────────────────────────── -->
[![AI slop score](https://badges.scanaislop.com/score/Rezkymaulanaidh/rezky-agent-skill.svg)](https://scanaislop.com/Rezkymaulanaidh/rezky-agent-skill)
[![Anti-slop enforced](https://img.shields.io/badge/anti--slop-enforced-6e40c9?style=flat-square&logo=probot&logoColor=white)](./references/anti-slop.md)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Node](https://img.shields.io/badge/node-22.20%2B-339933?style=flat-square&logo=nodedotjs&logoColor=white)](https://nodejs.org/)

<!-- ── Runtime compatibility ──────────────────────────────── -->
[![Agent Skill](https://img.shields.io/badge/format-SKILL.md-6e40c9?style=flat-square&logo=markdown&logoColor=white)](./SKILL.md)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-compatible-d97757?style=flat-square&logo=anthropic&logoColor=white)](#-kompatibilitas-runtime)
[![OpenCode](https://img.shields.io/badge/OpenCode-compatible-1f6feb?style=flat-square&logo=terminal&logoColor=white)](#-kompatibilitas-runtime)
[![Codex](https://img.shields.io/badge/Codex-compatible-412991?style=flat-square&logo=openai&logoColor=white)](#-kompatibilitas-runtime)
[![Cursor](https://img.shields.io/badge/Cursor-compatible-000000?style=flat-square&logo=cursor&logoColor=white)](#-kompatibilitas-runtime)

<!-- ── Community & governance ─────────────────────────────── -->
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-2ea44f?style=flat-square&logo=git&logoColor=white)](./CONTRIBUTING.md)
[![Contributing](https://img.shields.io/badge/contributing-guide-2ea44f?style=flat-square&logo=readthedocs&logoColor=white)](./CONTRIBUTING.md)
[![Code of Conduct](https://img.shields.io/badge/code%20of%20conduct-2ea44f?style=flat-square&logo=contributorcovenant&logoColor=white)](./CODE_OF_CONDUCT.md)
[![Security](https://img.shields.io/badge/security-policy-2ea44f?style=flat-square&logo=shieldsdotio&logoColor=white)](./SECURITY.md)

</div>

An agent skill (formerly Deep Craft Studio) for work that will be judged: research papers, reports, articles, slide decks, spreadsheets, multi-file code, and data analysis. It turns "be thorough" into tool-based checks on the deliverable, second-pass review hooks, and gates that can fail. The repository's own CI adds structural checks on the skill package (`scripts/validate.py`).

RAS follows the Agent Skills format (a folder with `SKILL.md`). Claude Code, OpenCode, Codex, and Cursor each read it from the paths in the install table below. Paths were checked against the [Claude Code](https://code.claude.com/docs/en/skills), [OpenCode](https://opencode.ai/docs/skills), [Codex](https://developers.openai.com/codex/skills), and [Cursor](https://cursor.com/docs/skills) docs in December 2026; re-check them if an install does not show up.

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

Exclusions override the gate: quick factual answers, single-line edits, formatting changes, lookups, brainstorming, and mechanical refactors with a passing test suite. The run mode is chosen before work starts; `SKILL.md` section 1 is the definition. Rules run in order, first match wins:

- An exclusion applies: **Skip**. RAS does not run.
- A Hard signal: graded, published, deployed, legal/financial/medical/security-critical, irreversible, the user says "final", or an external deliverable with an unreachable user. **Hard**: a failed gate blocks completion, so the fix loop runs and residual defects are reported.
- Internal draft, exploration, or the user says "draft", "quick", "explore", "advisory": **Advisory**. Score and disclose; the user decides.
- Otherwise: **Hard**. The gate already required two boxes, and a failed gate blocks completion, so the fix loop runs and residual defects are reported.

Hard signals outrank Advisory, so a legal memo marked "draft" still runs Hard.

## Install

Pick one. The manual install works on any runtime; the Skills CLI needs Node 22.20 or newer.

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

Restart the agent if the skill does not appear. If you download a ZIP from GitHub instead of cloning, rename the extracted `rezky-agent-skill-main` folder to `rezky-agent-skill`: the folder name is the skill ID in OpenCode and Cursor, and the validator also checks that the frontmatter `name` matches it.

### Skills CLI

Check `node -v` first. On 22.20 or newer:

```bash
npx skills add Rezkymaulanaidh/rezky-agent-skill
```

On Node 18-21, current releases warn `EBADENGINE`, install, and then fail at runtime on `Map.groupBy`. Run the pinned CLI instead:

```bash
npx skills@1.4.0 add Rezkymaulanaidh/rezky-agent-skill
```

Add `-g` to install for every project, or `-a claude-code -a opencode` to target specific agents.

## How it runs

Five phases, each with an artifact. Working copies (Brief, Evidence table, Scorecard) live in temp so project roots stay clean; the deliverable goes where the user asked:

| Phase | Question | Artifact |
|---|---|---|
| 1. Scope | What does good mean, and what would fail? | Brief: audience, success criteria, constraints, unknowns, failure modes, mode |
| 2. Research | What do we need, and where? | Evidence table (`assets/evidence-table.md`) |
| 3. Verify | Is each material claim true, current, supported? | Verification notes with deterministic checks and V/S/A/U labels |
| 4. Build | What is the craft minimum? | The deliverable |
| 5. Audit | Does it pass, and what is broken? | Inline scorecard plus output contract (a filed `assets/scorecard.md` only when requested) |

Load only the active task's references, at the phase that needs them: `references/evidence.md` plus the domain modules the task spans for a Hard run; for Advisory, the domain modules alone, adding `references/evidence.md` only when a claim is contested. `references/anti-slop.md` loads only when `humanizer` is absent, and `references/iteration.md` only after a failed gate. `SKILL.md` holds the full workflow. Domain modules stack, and `references/domains/regulated.md` and `references/domains/security.md` outrank the technical modules when a task spans several. `examples/api-migration-note.md` is a passing worked example, and `examples/gate-fail-note.md` shows a failing gate and the fix loop.

## Composing with other skills

RAS owns evidence, the gate, and the contract. A craft skill owns its craft, and one owner per dimension keeps the two from fighting.

| Skill | Owner of | RAS adds |
|---|---|---|
| `humanizer` | The prose rewrite | Labels and locators before the rewrite; restores any claim it drops |
| `karpathy-guidelines` | Code change discipline: smallest diff, no speculative abstraction | The audit gate on top; the 1/2/3-use rule in `references/domains/code.md` refines its no-abstraction-for-single-use-code rule |
| A taste or design skill | Aesthetic and UX judgement | Claim and hard-fail checks after; taste cannot overrule a hard fail |

When they disagree, the narrower skill wins for its artifact, RAS keeps the gate, and the output contract names the conflict.

Where RAS and `karpathy-guidelines` overlap (smallest change, verify by running) they agree in spirit, and `references/domains/code.md` is the stricter version.

## What counts as done

Five dimensions, scored 0-3: accuracy, completeness, domain craft, structure, traceability. The gate requires no zero and at least 12/15. An accuracy score of 3 needs every material claim to be `V`. A material `S` or `A` caps it at 2 (bounded, disclosed, off the main conclusion), and one that carries the main conclusion caps it at 1. Assumptions about the request itself go in the contract and do not cap it.

Eight hard fails block completion regardless of score: an unresolvable citation, a number with no source, an API absent from the claimed version, a missing or mismatched file/line/figure reference, a generated file that will not open (or leftover temp artifacts), an unmet requirement, placeholder text, and a material U claim in hard mode or a hidden limitation.

To reduce self-verification bias, run deterministic checks (tests, linters, HTTP/file checks, script calculations) before scoring, and delegate Phase 5 Audit + the 3-claim hard-mode spot check to a fresh verifier subagent when the runtime supports it. With no subagent, at least one deterministic check must run before scoring; with no runnable check, Accuracy cannot reach 3 and the contract says the audit was self-assessed.

If the gate fails, `references/iteration.md` fixes blockers first and stops on pass, oscillation/zero net progress, or after at most 3 rounds. Scores are never raised to close a gap.

## Repository layout

```
rezky-agent-skill/
  SKILL.md                       # entry point: workflow, rubric, hard fails
  README.md                      # this file
  LICENSE                        # MIT License
  CONTRIBUTING.md                # local validation and pull request checklist
  CODE_OF_CONDUCT.md             # Contributor Covenant 2.1
  SECURITY.md                    # private vulnerability reporting
  .gitignore                     # local artifacts and agent installs
  .github/                       # CI workflow, issue and pull request templates
  scripts/validate.py            # structure, links, parity, budgets, examples, evals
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
      security.md                # security reviews and reports
      regulated.md               # legal, medical, financial work
  assets/
    evidence-table.md            # one row per claim
    scorecard.md                 # five-dimension 0-3 scoring
```

## Limits and design tradeoffs

- Self-audit is not independent proof. An LLM checking its own prose in the same context shares correlated errors and tends to rate its own output higher. RAS mitigates this with deterministic tool checks first and verifier subagent delegation where available, but cannot eliminate model error when running single-agent without tools.
- Process is not substance. RAS produces an inspectable audit trail and surfaces gaps; it does not replace the reader's judgment, so for high-stakes decisions run the `Next check` yourself.
- Paywalled S1 sources. Never trade a paywalled S1 paper for a low-tier open blog just because it is crawlable; the rule is in `SKILL.md` section 5 and the mechanics in `references/evidence.md` section 13.
- Prompt budget and latency. `SKILL.md` is capped at 10.5 KB and its description at 600 characters, both enforced by the validator, so the always-loaded cost cannot creep back. A Hard run reads two or more reference files; Advisory reads only the domain modules and adds `references/evidence.md` when a claim is contested. The rest load only at the phase that needs them.
- Validation vs live LLM evals. CI runs deterministic structural, parity, budget, and orphan checks (`scripts/validate.py`, `tests/test_validate.py`) with zero external API keys; behavioral LLM compliance cases live in `evals/` for local runs.

## Validation

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

The validator checks the MIT header, permission grant, warranty disclaimer, and copyright line; frontmatter (quoted values, comments, CRLF); the skill name and folder match; description length; links and backticked paths outside code blocks, including links that escape the repository; heading sequence; the gate value and rubric dimensions; hard-fail wording parity between `SKILL.md` and the scorecard; the `SKILL.md` size and description budgets; orphaned reference files; the section 9 handoff (both skills, a taste/design owner, the narrower-skill rule, and the hard-fail limit); the section 6 domain precedence and the section 7 no-subagent fallback; stale run modes; example output contracts (final fenced block, in order, no temp-path locators); and eval case fields and run modes. `python3 scripts/validate.py --root <dir>` validates another folder. CI runs both commands on every push and pull request.

## Contributing

Contributions are welcome. Open an issue for a bug or a proposed change, or send a focused pull request. [CONTRIBUTING.md](CONTRIBUTING.md) covers the local validation commands, the validator-enforced constraints, the pull request checklist, and the license terms for contributions.

## Disclosure and license

This repository (its rules, documentation, examples, and helper scripts) was designed, written, and refined with AI assistance under the direction of `Rezkymaulanaidh`.

It is licensed under the MIT License (`LICENSE`). You may use, copy, modify, merge, publish, distribute, sublicense, or sell it for any purpose, provided you keep the copyright notice and the license text in all copies or substantial portions. The MIT License sets no other condition.

The project is provided "as is", without warranty of any kind. You use and adapt it at your own risk; `Rezkymaulanaidh` is not liable for any bugs, data loss, financial loss, or other damage resulting from using these skills or scripts.

## Author

Rezkymaulanaidh

## Idk
View the source repository on [GitHub (Rezkymaulanaidh/rezky-agent-skill)](https://github.com).
