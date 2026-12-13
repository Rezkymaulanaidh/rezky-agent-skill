<meta name="google-site-verification" content="dmNA2RnVaGzkrGx5AFo-eMTcRpkwnyXmX1HYhjG_oIs" />

# Rezky Agent Skill

A quality gate for work someone else will grade.

Four effort tiers. Thirteen domain modules. A weighted rubric with ten hard fails. The point is not to make the agent slower. It is to make the expensive mistakes visible before someone else finds them.

[![validate](https://github.com/Rezkymaulanaidh/rezky-agent-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/Rezkymaulanaidh/rezky-agent-skill/actions/workflows/validate.yml)
[![version](https://img.shields.io/badge/version-2.0.0-blue)](CHANGELOG.md)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## What it does

Most agent mistakes are not grammatical. They are claims that do not hold, numbers that do not reconcile, files that do not open, and citations that resolve to something that says the opposite. This skill adds five phases, a source hierarchy, domain craft minimums, a weighted scorecard, and a bounded fix loop around work that has a reader.

It is designed for deliverables: papers, theses, reports, slides, spreadsheets, financial models, code, analyses, security reviews, product docs, grant proposals, legal memos, and patient or classroom material.

## Install

The skill follows the Agent Skills layout: a folder with `SKILL.md` and `references/`. Copy or link the repository into the skills directory your runtime reads.

| Runtime | Directory |
| --- | --- |
| Claude Code | `.claude/skills/rezky-agent-skill/` |
| OpenCode | `.opencode/skills/rezky-agent-skill/` |
| Codex | `.agents/skills/rezky-agent-skill/` |
| Cursor | `.cursor/skills/rezky-agent-skill/` |

With the skills CLI:

```bash
npx skills add Rezkymaulanaidh/rezky-agent-skill
```

If `npx` is unavailable, clone into the directory above. A global install works the same way; use the user-level skills directory for your runtime.

To update, replace the folder. Check [`CHANGELOG.md`](CHANGELOG.md) first; 2.0 changed the tier names and the scoring model.

## Tiers

The skill decides how much work a task deserves before it starts. Ambiguity resolves down, not up. A task escalates when a Deep signal appears during scoping.

| Tier | Use when | Reads | Output |
| --- | --- | --- | --- |
| Skip | Typo, rename, format-only, a lookup with one answer, brainstorming | `SKILL.md` only | The answer, no contract |
| Light | Short note, email summary, formula check, vendor reply | + one domain module | One-line `Checked:` note |
| Standard | Memo, report, PRD, deck refresh, budget sheet, code review, grant budget | + `references/evidence.md` when it makes claims, + `references/artifacts.md` when it generates a file | Four-block contract |
| Deep | Thesis chapter, journal submission, legal memo, DCF, security review, pipeline migration, multi-artifact deliverable | + academic or integrity modules, + `references/iteration.md` only after a failed gate | Four-block contract, full scorecard |

The full decision table and the escalation rules are in [`SKILL.md`](SKILL.md) §1.

## How a run works

| Phase | What happens |
| --- | --- |
| 1. Scope | Write a brief: audience, decision, format, constraints. Ask at most three questions, in order: access, shape, style. |
| 2. Research | List material claims, search in a ladder, record one row per claim-source pair, stop on coverage. |
| 3. Verify | Run a deterministic check first. Label each claim `V`, `S`, `A`, or `U`. Paywalled primary sources stay `S`, never downgraded to a weak secondary. |
| 4. Build | Apply the domain module, then the artifact module. Constraint beats craft, craft beats format, format beats style. |
| 5. Audit | Score against the weighted rubric, look for hard fails, spot-check three claims, fix only what the evidence supports. |

A run is bounded by coverage, not by a fixed search count. The guides are Light 0-2 searches, Standard around 6, Deep around 15. Three consecutive null searches mean the question is saturated.

## Evidence

Sources are ranked:

- **S1**: primary. The law, the dataset, the paper, the vendor documentation for the installed version, the repository at the commit under review.
- **S2**: credible secondary. A standards body summary, a reputable outlet quoting the primary, a textbook.
- **S3**: weak. Wikipedia, aggregators, SEO listicles, model output, undated pages.

Each material claim needs two independent sources, at least one of them S1 or S2. A claim supported only by S3, or only by an abstract, is labelled `S` and cannot carry the conclusion. A claim that cannot be checked is narrowed or cut, not asserted with a hedge.

The evidence table has one row per claim-source pair and a Claim ID that groups them. Rejected sources stay in the table as rejected rows. Coverage counts distinct Claim IDs, not rows.

Full procedure: [`references/evidence.md`](references/evidence.md). Fill-in tables: [`assets/evidence-table.md`](assets/evidence-table.md).

## Domains

Each module carries the structure, evidence rules, craft minimums, failure modes, and delivery checks for one field.

| Module | Use for |
| --- | --- |
| [`references/domains/academic.md`](references/domains/academic.md) | Papers, theses, journal articles, literature reviews |
| [`references/domains/academic-id.md`](references/domains/academic-id.md) | Makalah, skripsi, tesis, disertasi, proposal, laporan PKL |
| [`references/domains/slides.md`](references/domains/slides.md) | Decks, conference talks, defense slides |
| [`references/domains/spreadsheet.md`](references/domains/spreadsheet.md) | Budgets, trackers, models, dashboards |
| [`references/domains/code.md`](references/domains/code.md) | Features, fixes, reviews, migrations |
| [`references/domains/analysis.md`](references/domains/analysis.md) | Data analysis, statistics, causal claims |
| [`references/domains/security.md`](references/domains/security.md) | Security reviews, findings, threat models |
| [`references/domains/regulated.md`](references/domains/regulated.md) | Legal, medical, and financial obligations |
| [`references/domains/product.md`](references/domains/product.md) | PRDs, user research, UX flows, marketing claims |
| [`references/domains/finance.md`](references/domains/finance.md) | Financial models, valuation, budgets, unit economics |
| [`references/domains/data-engineering.md`](references/domains/data-engineering.md) | Pipelines, schemas, data quality, orchestration |
| [`references/domains/health-education.md`](references/domains/health-education.md) | Patient material, teaching modules, assessment |
| [`references/domains/grant-legal.md`](references/domains/grant-legal.md) | Grant proposals, contracts, policy briefs |

Academic work also has four process modules: [`citations.md`](references/academic/citations.md), [`literature-review.md`](references/academic/literature-review.md), [`structure.md`](references/academic/structure.md), and [`submission.md`](references/academic/submission.md). The Indonesian academic module is bilingual where the campus format requires it.

When modules conflict, the order is: regulated or security constraint, then the subject module, then the artifact module, then style. A legal deadline beats a slide guideline. A reporting standard beats a template.

## Artifacts

[`references/artifacts.md`](references/artifacts.md) covers generation and reopen checks for DOCX, PDF, PPTX, XLSX, HTML, LaTeX, and Markdown. The rule is the same for all of them: generate, reopen with a tool that did not write the file, and inspect the rendered result. A file that exists is not a file that opens.

## Scoring

Five dimensions, weighted. A score of 0-3 maps to points as `score / 3 * weight`.

| Dimension | Weight | What a 3 requires |
| --- | --- | --- |
| Accuracy | 30 | Every material claim is `V` with tool output; an `S` or `A` claim caps this at 2 |
| Traceability | 25 | Every material claim has a durable locator a reader can follow |
| Completeness | 20 | Every requirement in the brief is met or explicitly declined |
| Domain craft | 15 | The module's minimums are met, not approximated |
| Structure | 10 | The reader can follow the argument in one pass |

Gate: **75/100**, Accuracy at least 2, Traceability at least 2, zero hard fails.

The ten hard fails include an unresolvable citation, a number with no source, a file that does not open, a claim that ignores a contradicting source, and a deliverable that does not answer the brief. The full list is in [`SKILL.md`](SKILL.md) §7 and mirrored in [`assets/scorecard.md`](assets/scorecard.md).

A scorecard needs a verifier. If the runtime has subagents, a fresh one audits the deliverable against the brief and the raw sources. If not, the agent runs a deterministic check; if neither is possible, Accuracy cannot reach 3 and the contract says **self-assessed, no independent verifier**.

## Output contract

Substantial work ends with four blocks:

```text
Assumptions: what was inferred, and what would change it
Verification: what was run, read, or recomputed, with locators
Limitations: what is not checked, and why
Next check: the one thing a reader should do before relying on this
```

Light work uses a single `Checked:` line instead. Only material claims carry a label and a Claim ID; labelling every sentence is noise.

## State

A Standard or Deep run writes its brief, claims, scorecard, and defects to `.ras/<task-slug>/`. The directory survives context compaction, is ignored by git, and is deleted at the end of the run. It is working state, never a citation target.

Add `.ras/` to your project `.gitignore` if it is not already there.

## Composing with other skills

| Skill | Owns | This skill does |
| --- | --- | --- |
| `humanizer` | Prose voice and AI tells | Hands off before final polish, then rechecks claims |
| `karpathy-guidelines` | Code discipline and simplicity | Supplies the domain gate and evidence rules |
| `taste` (or a narrower design skill) | Visual and interaction quality | Supplies the scoring frame |
| Document tools | DOCX, PPTX, XLSX, PDF rendering | Supplies the reopen and consistency checks |

A narrower skill wins on its own subject. This skill wins on evidence, completeness, and the gate.

## Repository layout

```text
.
├── SKILL.md                     entry point and the five phases
├── README.md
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
│   └── hooks/
└── tests/
```

## Validate

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/eval_run.py --check
```

The validator checks structure, section numbering, link targets and anchors, rubric parity, hard-fail wording, module content, eval coverage, and version parity. It does not cap file size; it warns above the platform's practical limit.

The eval runner lists cases, prints a run sheet for one case, records a result, and reports coverage. Cases are judged against `must_do` and `must_not_do`; see [`evals/README.md`](evals/README.md).

To run the same three checks before every commit, install the hook:

```bash
bash scripts/hooks/install.sh
```

## Limits

- **Self-audit bias.** An agent grading its own work is generous. The subagent path exists for that reason; without it, the contract says so.
- **Process is not substance.** The skill can catch a missing source, not a bad idea. A well-sourced argument can still be wrong.
- **Paywalls.** A primary source behind a paywall is labelled `S` from its abstract. The skill will not pretend otherwise.
- **Live evals are manual.** `eval_run.py` checks the suite and records results; it does not call a model. Model behaviour varies by runtime and version.
- **Search coverage.** A null search means the searcher did not find it, not that it does not exist.

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/adding-a-domain.md`](docs/adding-a-domain.md). The short version: one module per subject, numbered sections, failure modes and delivery checks, an eval case that proves the module is needed, and all three checks green.

Upgrading from 1.x: [`docs/migration-v2.md`](docs/migration-v2.md).

## Versioning

Semantic versioning. `VERSION` is the source of truth; `CHANGELOG.md` records what changed; `.claude-plugin/marketplace.json` carries the same version for plugin installs. File names and section numbers are stable within a major version.

## License

MIT. See [`LICENSE`](LICENSE).

Written by Rezky Maulana. The repository was built with AI assistance and reviewed by a human; the disclosure is deliberate.

## Idk

[github.com](https://github.com)
