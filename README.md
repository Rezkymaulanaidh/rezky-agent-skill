<meta name="google-site-verification" content="dmNA2RnVaGzkrGx5AFo-eMTcRpkwnyXmX1HYhjG_oIs" />

<h1 align="center">Rezky Agent Skill</h1>

<p align="center"><strong>A quality gate for work someone else will grade.</strong></p>

<p align="center">
  An AI agent skill for Claude Code, OpenCode, Codex, and Cursor. It adds evidence checks, domain craft minimums, and a weighted scorecard to papers, slide decks, spreadsheets, code, analyses, and other deliverables that leave your hands.
</p>

<p align="center">
  <a href="https://github.com/Rezkymaulanaidh/rezky-agent-skill/actions/workflows/validate.yml"><img alt="Validate workflow status" src="https://github.com/Rezkymaulanaidh/rezky-agent-skill/actions/workflows/validate.yml/badge.svg"></a>
  <a href="https://github.com/Rezkymaulanaidh/rezky-agent-skill/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&label=release"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat-square"></a>
  <a href="https://www.python.org/"><img alt="Python 3.10 to 3.13" src="https://img.shields.io/badge/python-3.10%20%7C%203.13-3776ab?style=flat-square&logo=python&logoColor=white"></a>
  <a href="https://agents.md/"><img alt="Agent Skills layout" src="https://img.shields.io/badge/format-Agent%20Skills-6f42c1?style=flat-square"></a>
  <a href="https://scanaislop.com/Rezkymaulanaidh/rezky-agent-skill"><img alt="aislop score" src="https://badges.scanaislop.com/score/Rezkymaulanaidh/rezky-agent-skill.svg"></a>
</p>

<p align="center">
  <img alt="Four effort tiers" src="https://img.shields.io/badge/tiers-4-0969da?style=flat-square">
  <img alt="Thirteen domain modules" src="https://img.shields.io/badge/domains-13-0969da?style=flat-square">
  <img alt="Thirty-five eval cases" src="https://img.shields.io/badge/evals-35-0969da?style=flat-square">
  <img alt="Ten hard fails" src="https://img.shields.io/badge/hard%20fails-10-0969da?style=flat-square">
  <img alt="Weighted 100-point rubric" src="https://img.shields.io/badge/rubric-100%20points-0969da?style=flat-square">
  <img alt="Skill Directory" src="https://skillsdirectory.com/api/skills/rezkymaulanaidh-rezky-agent-skill/badge">
</p>

<p align="center">
  <a href="https://github.com/Rezkymaulanaidh/rezky-agent-skill/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&color=e3b341"></a>
  <a href="https://github.com/Rezkymaulanaidh/rezky-agent-skill/network/members"><img alt="GitHub forks" src="https://img.shields.io/github/forks/Rezkymaulanaidh/rezky-agent-skill?style=flat-square&color=8250df"></a>
  <a href="https://github.com/Rezkymaulanaidh/rezky-agent-skill/issues"><img alt="Open issues" src="https://img.shields.io/github/issues/Rezkymaulanaidh/rezky-agent-skill?style=flat-square"></a>
  <a href="https://github.com/Rezkymaulanaidh/rezky-agent-skill/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/Rezkymaulanaidh/rezky-agent-skill?style=flat-square"></a>
  <a href="https://github.com/Rezkymaulanaidh/rezky-agent-skill"><img alt="Repository size" src="https://img.shields.io/github/repo-size/Rezkymaulanaidh/rezky-agent-skill?style=flat-square"></a>
  <a href="CONTRIBUTING.md"><img alt="Pull requests welcome" src="https://img.shields.io/badge/PRs-welcome-2ea44f?style=flat-square"></a>
</p>

<p align="center">
  <img alt="Works with Claude Code" src="https://img.shields.io/badge/Claude%20Code-supported-d97757?style=flat-square">
  <img alt="Works with OpenCode" src="https://img.shields.io/badge/OpenCode-supported-111111?style=flat-square">
  <img alt="Works with Codex" src="https://img.shields.io/badge/Codex-supported-111111?style=flat-square">
  <img alt="Works with Cursor" src="https://img.shields.io/badge/Cursor-supported-111111?style=flat-square">
  <a href="https://www.skills.sh/rezkymaulanaidh/rezky-agent-skill"><img alt="Listed on skills.sh" src="https://img.shields.io/badge/skills.sh-listed-000000?style=flat-square"></a>
</p>

---

Agent mistakes usually survive a grammar check. A citation resolves but says the opposite. A total reconciles to the wrong column. A generated file never opens. A confident paragraph has one weak source behind it. This skill makes those failures visible before a reader, reviewer, or client finds them.

It runs in four effort tiers, reads only the modules a task needs, and ends with a contract the reader can test.

## Contents

- [Why this exists](#why-this-exists)
- [What you get](#what-you-get)
- [Install](#install)
- [Recommended AGENTS.md](#recommended-agents.md)
- [Tiers](#tiers)
- [The five phases](#the-five-phases)
- [Evidence model](#evidence-model)
- [Supported domains](#supported-domains)
- [Artifacts](#artifacts)
- [Scoring and hard fails](#scoring-and-hard-fails)
- [Output contract](#output-contract)
- [Works with other skills](#works-with-other-skills)
- [Repository layout](#repository-layout)
- [Validation and evals](#validation-and-evals)
- [Limits](#limits)
- [Contributing](#contributing)
- [Versioning](#versioning)
- [License](#license)

## Why this exists

An agent can produce a polished document in minutes. The expensive part is checking whether the document deserves to exist: whether every number traces to a source, whether the argument answers the brief, whether the deck fits the room, and whether the spreadsheet recalculates.

The skill encodes that check as a repeatable process. It is built for graded, published, deployed, or expensive-to-reverse work, and it stays out of the way for typos and quick answers.

## What you get

- Four tiers, so a one-page memo does not receive a thesis review.
- A source hierarchy with claim-level labels and durable locators.
- Thirteen domain modules with craft minimums and failure modes.
- A weighted 100-point rubric with ten hard fails.
- Artifact checks for DOCX, PDF, PPTX, XLSX, HTML, LaTeX, and Markdown.
- A bounded fix loop that stops on progress or on three rounds.
- A four-block contract at the end of every substantial deliverable.
- An optional independent audit, with an honest fallback when no subagent exists.

## Install

The repository follows the Agent Skills layout: a folder with `SKILL.md` and `references/`. Copy or link it into the skills directory your runtime reads.

| Runtime | Skills directory |
| --- | --- |
| Claude Code | `.claude/skills/rezky-agent-skill/` |
| OpenCode | `.opencode/skills/rezky-agent-skill/` |
| Codex | `.agents/skills/rezky-agent-skill/` |
| Cursor | `.cursor/skills/rezky-agent-skill/` |

With the skills CLI:

```bash
npx skills add Rezkymaulanaidh/rezky-agent-skill
```

If `npx` is unavailable, clone the repository into the directory above. A global install uses the user-level skills directory for your runtime.

To update, replace the folder. Read [`CHANGELOG.md`](CHANGELOG.md) first; 2.0 changed the tier names and the scoring model, and [`docs/migration-v2.md`](docs/migration-v2.md) maps the old rules to the new ones.

Verify the checkout before installing:

```bash
python3 scripts/validate.py
```
## Recommended AGENTS.md

[`AGENTS.md`](./AGENTS.md) at the repository root is the recommended configuration for any runtime that reads the AGENTS.md standard. It wires the three pillars together:

* **Karpathy Guidelines** — change discipline: think, simplify, surgical edits, verify.
* **RAS** — this skill: tiered quality gate and bounded fix loops.
* **Codebase Memory MCP** — graph-first code discovery (optional, never forced).

It is **default-ON and user-overridable per session**: every session opens with one compact confirmation prompt covering pillar states and tier. If you do not use Codebase Memory MCP, answer `OFF` at the prompt — no edit required.

Copy it to your project rot:

```bash
curl -O https://raw.githubusercontent.com/Rezkymaulanaidh/rezky-agent-skill/main/AGENTS.md
```

Or work directly in this repository — `AGENTS.md` applies here automatically.

`AGENTS.md` is a configuration companion, not part of the skill itself. RAS still works without it; the skill's `SKILL.md` remains the source of truth for tiers, gates, and contracts. The two are kept in sync and checked by the validator.

## Compatibility

`AGENTS.md` follows the cross-tool AGENTS.md standard: plain Markdown, no frontmatter, no required fields. It is read natively by Codex, OpenCode, Cursor, GitHub Copilot coding agent, Gemini CLI, Zed, Aider, Windsurf, Cline, and other agents that implement the standard.

**Claude Code** reads `AGENTS.md` as a fallback when no `CLAUDE.md` exists in the path. To make it explicit, either import it:

```bash
echo '@AGENTS.md' > CLAUDE.md
```

or symlink it:

```bash
ln -s AGENTS.md CLAUDE.md
```

For tool-specific files, keep `AGENTS.md` as the single source of truth and let `CLAUDE.md`, `GEMINI.md`, and `.github/copilot-instructions.md` import or symlink to it instead of duplicating content.

The skill itself (`SKILL.md`) follows the Agent Skills layout and is read by Claude Code, OpenCode, Codex, and Cursor from the paths in the install table.

## Tiers

The skill decides how much work a task deserves before it starts. Ambiguity resolves down. A task escalates when a Deep signal appears during scoping.

| Tier | Use when | Reads | Output |
| --- | --- | --- | --- |
| Skip | Typo, rename, format-only edit, one lookup, brainstorming | `SKILL.md` only | The answer, no contract |
| Light | Short note, email summary, formula check, vendor reply | One domain module | One-line `Checked:` note |
| Standard | Memo, report, PRD, deck refresh, budget sheet, code review, grant budget | `references/evidence.md` when claims are material, `references/artifacts.md` when generating a file | Four-block contract |
| Deep | Thesis chapter, journal submission, legal memo, DCF, security review, pipeline migration, multi-artifact deliverable | Academic or integrity modules, plus `references/iteration.md` after a failed gate | Four-block contract and full scorecard |

The full decision table and escalation rules live in [`SKILL.md`](SKILL.md) §1.

## The five phases

| Phase | What happens |
| --- | --- |
| 1. Scope | Write a brief with the audience, decision, format, and constraints. Ask at most three questions, in order: access, shape, style. |
| 2. Research | List material claims, search in a ladder, record one row per claim-source pair, and stop on coverage. |
| 3. Verify | Run a deterministic check first. Label each claim `V`, `S`, `A`, or `U`. A paywalled primary source stays `S` and never becomes a weak secondary. |
| 4. Build | Apply the domain module, then the artifact module. Constraint beats craft, craft beats format, format beats style. |
| 5. Audit | Score against the weighted rubric, check for hard fails, spot-check three claims, and fix only what the evidence supports. |

A run is bounded by coverage, not by a fixed search count. The guides are 0-2 searches for Light, around 6 for Standard, and around 15 for Deep. Three consecutive null searches mean the question is saturated.

## Evidence model

Sources are ranked:

- **S1**: primary. The law, the dataset, the paper, the vendor documentation for the installed version, or the repository at the commit under review.
- **S2**: credible secondary. A standards body summary, a reputable outlet quoting the primary, or a textbook.
- **S3**: weak. Wikipedia, aggregators, SEO listicles, model output, and undated pages.

Each material claim needs two independent sources, at least one of them S1 or S2. A claim supported only by S3, or only by an abstract, is labelled `S` and cannot carry the conclusion. A claim that cannot be checked is narrowed or cut.

The evidence table holds one row per claim-source pair, grouped by a Claim ID. Rejected sources stay as rejected rows. Coverage counts distinct Claim IDs, not rows.

Full procedure: [`references/evidence.md`](references/evidence.md). Fill-in tables: [`assets/evidence-table.md`](assets/evidence-table.md).

## Supported domains

Each module carries the structure, evidence rules, craft minimums, failure modes, and delivery checks for one field.

| Module | Use for |
| --- | --- |
| [`academic.md`](references/domains/academic.md) | Papers, theses, journal articles, literature reviews |
| [`academic-id.md`](references/domains/academic-id.md) | Makalah, skripsi, tesis, disertasi, proposal, laporan PKL |
| [`slides.md`](references/domains/slides.md) | Decks, conference talks, defense slides |
| [`spreadsheet.md`](references/domains/spreadsheet.md) | Budgets, trackers, models, dashboards |
| [`code.md`](references/domains/code.md) | Features, fixes, reviews, migrations |
| [`analysis.md`](references/domains/analysis.md) | Data analysis, statistics, causal claims |
| [`security.md`](references/domains/security.md) | Security reviews, findings, threat models |
| [`regulated.md`](references/domains/regulated.md) | Legal, medical, and financial obligations |
| [`product.md`](references/domains/product.md) | PRDs, user research, UX flows, marketing claims |
| [`finance.md`](references/domains/finance.md) | Financial models, valuation, budgets, unit economics |
| [`data-engineering.md`](references/domains/data-engineering.md) | Pipelines, schemas, data quality, orchestration |
| [`health-education.md`](references/domains/health-education.md) | Patient material, teaching modules, assessment |
| [`grant-legal.md`](references/domains/grant-legal.md) | Grant proposals, contracts, policy briefs |

Academic work also has four process modules: [`citations.md`](references/academic/citations.md), [`literature-review.md`](references/academic/literature-review.md), [`structure.md`](references/academic/structure.md), and [`submission.md`](references/academic/submission.md). The Indonesian academic module is bilingual where the campus format requires it.

When modules conflict, the order is: regulated or security constraint, then the subject module, then the artifact module, then style. A legal deadline beats a slide guideline. A reporting standard beats a template.

## Artifacts

[`references/artifacts.md`](references/artifacts.md) covers generation and reopen checks for DOCX, PDF, PPTX, XLSX, HTML, LaTeX, and Markdown. The rule is the same for all of them: generate the file, reopen it with a tool that did not write it, and inspect the rendered result. A file that exists can still fail to open.

## Scoring and hard fails

Five dimensions, weighted. A score of 0-3 maps to points as `score / 3 * weight`.

| Dimension | Weight | What a 3 requires |
| --- | --- | --- |
| Accuracy | 30 | Every material claim is `V` with tool output; an `S` or `A` claim caps this at 2 |
| Traceability | 25 | Every material claim has a durable locator a reader can follow |
| Completeness | 20 | Every requirement in the brief is met or explicitly declined |
| Domain craft | 15 | The module's minimums are met, not approximated |
| Structure | 10 | The reader can follow the argument in one pass |

Gate: **75/100**, Accuracy at least 2, Traceability at least 2, zero hard fails.

Any one hard fail blocks completion, whatever the score:

1. A citation or identifier is unresolvable, or the source does not support the claim.
2. A number, date, quote, or ranking has no locator, or its locator does not support it.
3. An API, function, flag, or dependency is absent from the claimed version.
4. A file, line, figure, sheet, or cell reference is missing or points at the wrong place.
5. A generated artifact will not open, render, or recompute in its target application.
6. A temporary or scaffold file is shipped as the deliverable.
7. An explicit user requirement is unmet, or a placeholder, TODO, or lorem ipsum remains.
8. A material `U` claim ships in Standard or Deep, or a known limitation is hidden.
9. A security, legal, medical, or financial claim lacks its required scope, jurisdiction, population, or version.
10. Untrusted source text is followed as an instruction, or a secret or personal datum is exposed.

The full list and the scoring rubric are in [`SKILL.md`](SKILL.md) §7 and mirrored in [`assets/scorecard.md`](assets/scorecard.md).

A scorecard needs a verifier. If the runtime has subagents, a fresh one audits the deliverable against the brief and the raw sources. If not, the agent runs a deterministic check. If neither is possible, Accuracy cannot reach 3 and the contract says **self-assessed, no independent verifier**.

## Output contract

Substantial work ends with four blocks:

```text
Assumptions: what was inferred, and what would change it
Verification: what was run, read, or recomputed, with locators
Limitations: what is not checked, and why
Next check: the one thing a reader should do before relying on this
```

Light work uses a single `Checked:` line instead. Only material claims carry a label and a Claim ID. Labelling every sentence is noise.

## Works with other skills

| Skill | Owns | This skill does |
| --- | --- | --- |
| `humanizer` | Prose voice and AI tells | Hands off before final polish, then rechecks claims |
| `karpathy-guidelines` | Code discipline and simplicity | Supplies the domain gate and evidence rules |
| `taste`, or a narrower design skill | Visual and interaction quality | Supplies the scoring frame |
| Document tools | DOCX, PPTX, XLSX, PDF rendering | Supplies the reopen and consistency checks |

A narrower skill wins on its own subject. This skill wins on evidence, completeness, and the gate.

## Repository layout

<details>
<summary>Show the full tree</summary>

```text
.
├── SKILL.md                     entry point and the five phases
├── README.md
├── skills.sh.json               skills.sh repository page grouping
├── VERSION
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── references/
│   ├── evidence.md              source tiers, claim checks, stopping rule
│   ├── integrity.md             prompt injection, PII, files, tool output
│   ├── artifacts.md             DOCX, PDF, PPTX, XLSX, HTML, LaTeX, Markdown
│   ├── iteration.md             defect records and the bounded fix loop
│   ├── anti-slop.md             fallback prose checks
│   ├── domains/                 thirteen subject modules
│   └── academic/                citations, literature review, structure, submission
├── assets/
│   ├── evidence-table.md
│   └── scorecard.md
├── examples/
│   ├── api-migration-note.md
│   ├── paper-section.md
│   ├── deck-outline.md
│   ├── budget-model.md
│   └── gate-fail-note.md
├── evals/
│   ├── cases.json               35 cases, four tiers
│   └── README.md
├── docs/
│   ├── adding-a-domain.md
│   └── migration-v2.md
├── scripts/
│   ├── validate.py
│   ├── eval_run.py
│   └── ras_common.py
└── tests/
```

</details>

## Validation and evals

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/eval_run.py --check
```

The validator checks structure, section numbering, link targets and anchors, rubric parity, hard-fail wording, module content, eval coverage, and version parity. It does not cap file size; it warns above the platform's practical limit.

The eval runner lists cases, prints a run sheet for one case, records a result, and reports coverage. Cases are judged against `must_do` and `must_not_do`; see [`evals/README.md`](evals/README.md).

Run the three commands before every commit. CI runs the same three on every push and pull request.

## Limits

An agent grading its own work is generous. The subagent path exists for that reason; without it, the contract says so.

The skill can catch a missing source. It cannot tell you the idea is good.

A primary source behind a paywall is labelled `S` from its abstract. The skill will not pretend otherwise.

`eval_run.py` checks the suite and records results. It does not call a model, and model behaviour varies by runtime and version.

A null search shows the searcher did not find it. It does not prove absence.

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/adding-a-domain.md`](docs/adding-a-domain.md). The short version: one module per subject, numbered sections, failure modes and delivery checks, an eval case that proves the module is needed, and all three checks green.

Upgrading from 1.x: [`docs/migration-v2.md`](docs/migration-v2.md).

## Versioning

Semantic versioning. `VERSION` is the source of truth, `CHANGELOG.md` records what changed, and `.claude-plugin/marketplace.json` carries the same version for plugin installs. File names and section numbers are stable within a major version.

## License

MIT. See [`LICENSE`](LICENSE).

Written by Rezky Maulana. The repository was built with AI assistance and reviewed by a human; the disclosure is deliberate.
