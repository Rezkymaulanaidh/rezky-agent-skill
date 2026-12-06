---
name: rezky-agent-skill
description: >-
  Quality gate for judged deliverables: papers, reports, slides, spreadsheets, multi-file code,
  analysis. Adds an activation gate, source tiers with deterministic verification, domain craft
  minimums, a 0-3 rubric with 8 hard fails, a bounded fix loop, and a 4-block output contract.
  Use when two hold: an external audience judges it; claims need evidence; it is expensive to
  reverse; scope is multi-file or multi-step. Skip typos, lookups, and mechanical refactors.
---

# Rezky Agent Skill (RAS)

For work someone else will judge: check with tools first, verify in a second pass, keep evidence the reader can reopen, end with a contract they can test.

Composes with `karpathy-guidelines`, `humanizer`, and any taste or design skill; section 9 sets the handoff.

## 1. Activation gate

Run RAS when **at least two** hold:

- An external audience judges the output (grader, client, reviewer, users).
- Material claims need evidence beyond common knowledge (facts, numbers, citations, APIs).
- The artifact is expensive to reverse: published, sent, deployed, graded.
- Scope spans multiple files, >100 lines of non-mechanical output, or multi-step synthesis.

**Exclusions override the gate.** Skip quick answers, single-line edits, formatting-only changes, lookups, brainstorming, and mechanical refactors with a passing test suite, even with two boxes ticked.

**Run mode**, fixed before work starts, first match wins: an exclusion applies → **Skip** (RAS does not run). A Hard signal (graded, published, deployed, legal/financial/medical/security-critical, irreversible, the user says "final", or an external deliverable with an unreachable user) → **Hard**. Internal draft, exploration, or the user says "draft", "quick", "explore", "advisory" → **Advisory**: score and disclose, the user decides. Otherwise → **Hard**: a failed section 7 gate blocks completion, so run the fix loop and report residual defects. Hard signals outrank Advisory.

## 2. The loop

Five phases: Scope, Research, Verify, Build, Audit. Each is a section below; skipping one is a decision you state.

**Read budget.** Hard reads `references/evidence.md` plus the `references/domains/*.md` modules the task spans, at the phase that needs it. Advisory reads only those domain modules; add `references/evidence.md` when a claim is contested or the draft will outlive the session. Add `references/anti-slop.md` only when `humanizer` is absent, `assets/scorecard.md` only for a filed trail, `references/iteration.md` only if the gate fails.

**Scratch work** (brief, evidence table, scorecard) goes in a system temp directory (`/tmp/ras-*`, `%TEMP%\ras-*`) and is deleted before finishing. If deletion is blocked, report the surviving paths under Limitations. Locators outlive it: repo path and line, URL, DOI, or a pasted command with output. Never cite a temp path.

Present the deliverable and the contract unless the user asks for the trail; `examples/` holds a passing run and a failing gate.

## 3. Phase 1 - Scope

Brief before searching or drafting: audience and what they will do with it; success criteria in checkable terms (15 pages, 20 sources, reproducible method); constraints (format, length, deadline, template, language); known unknowns; failure modes that would make a reviewer reject it; mode and the signal that set it. Vague criteria and a reachable user: ask up to three questions. Otherwise state the assumption and carry it into the contract.

## 4. Phase 2 - Research

In Hard, read `references/evidence.md` before the first search. Minimum output is the evidence table: one row per material claim (a reader would change a decision on it, or it is contested) with source, tier, date, and whether it supports the claim.

- Primary before commentary.
- Two independent sources per material claim, at least one S1/S2. One source: label **S**, disclose it, keep it off the main conclusion. None: **U** or cut.
- Code exception: docs for the installed version plus an observed run; skip the second source and the adversarial pass.
- One adversarial search per contested claim, aimed at the strongest disconfirming evidence.
- Gaps are capped and never carry the main conclusion. Stop on coverage, saturation, or budget; a settled feeling is not a stop condition.

## 5. Phase 3 - Verify

Run deterministic checks first wherever a tool exists: tests, linters, compilers, HTTP/DOI resolution, file-open, script arithmetic. Then apply the per-type checks in `references/evidence.md` when it is loaded. Read the full tool output, not a truncated preview.

Unverifiable claims get a label, not a confident sentence:

- **V** verified: two independent sources (code: version docs plus an observed run), at least one S1/S2, durable locator, backed by tool or source output. Never model recall alone.
- **S** single source: credible, uncorroborated.
- **A** assumption: a stated inference, not evidence.
- **U** unverified: Hard mode cannot ship it and escalates to a reachable user. Advisory ships it only if the contract names it.

**Paywall fallback.** A paywalled S1 with an unreachable user cannot carry the main conclusion. Procedure: `references/evidence.md` section 13.

## 6. Phase 4 - Build

Read the domain module before drafting; it defines the craft minimum.

| Domain | Module | Craft minimum |
|---|---|---|
| Papers, reports, articles | `references/domains/academic.md` | Every section advances one claim; the method is reproducible from the text alone. |
| Slide decks | `references/domains/slides.md` | One takeaway per slide; the headline states the claim; detail in notes. |
| Spreadsheets | `references/domains/spreadsheet.md` | Inputs, formulas, and outputs separated; every total traceable to cells. |
| Code | `references/domains/code.md` | Runs from a clean checkout; failure paths handled; no speculative abstraction. |
| Data analysis | `references/domains/analysis.md` | Provenance, method, and uncertainty stated before conclusions. |
| Security | `references/domains/security.md` | Scope and version stated; each finding reproduced; severity has a stated basis. |
| Legal, medical, financial | `references/domains/regulated.md` | Primary source, jurisdiction or population, and date for every rule, dose, and rate. |

Domains stack; the stricter rule wins. `references/domains/regulated.md` and `references/domains/security.md` outrank the technical modules: a financial model takes its rate rule from the regulated module and its statistics from the analysis module. Name the modules in the brief.

Prose per paragraph: relocation (could it sit in any document?), mechanism (name the causal path), deletion, number (a figure, a range, or "unquantified"). Worked fixes: `references/anti-slop.md` when `humanizer` is absent; when loaded, it owns the rewrite.

## 7. Phase 5 - Audit

Delegate to a fresh verifier subagent when the runtime has one: give it the brief, the deliverable, and the raw sources, never your notes. No subagent: run at least one deterministic check and read its raw output before scoring; with no runnable check, Accuracy cannot reach 3, and the contract says **self-assessed, no independent verifier**. A second pass cuts bias; it is not independent proof.

Five dimensions, 0-3 each:

| Dimension | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Accuracy | Wrong or unsupported material claim | An S/A claim carries the main conclusion, or major gaps | Material claims **V** except bounded, disclosed S/A off the main conclusion | Every material claim **V** with tool output |
| Completeness | Stated requirement missing | Core met; depth or edge cases gap | All stated requirements met | All met, edge cases handled, exclusions stated |
| Domain craft | Below module minimum | Format met; substance or failure paths weak | Meets the module baseline | Baseline exceeded with evidence |
| Structure | Argument unreadable | Followable; weak transitions | Clear sequence and transitions | Every section advances it; zero filler |
| Traceability | Claims unchecked | Some locators, inconsistent | Most claims traceable | Every claim mapped to a locator or the contract |

Assumptions about the request itself belong in the contract and do not cap Accuracy.

Gate: no dimension scores `0`, total at least `12/15`, zero hard fails.

Hard fails, independent of score. Any one blocks completion:

- Unresolvable citation, or one that does not support the claim.
- Number with no source, or a source that does not support it.
- API, function, or flag absent from the claimed version.
- Missing or mismatched file, line, or figure reference.
- Generated file that will not open, or leftover temp artifacts.
- Explicit user requirement unmet.
- Placeholder, TODO, or lorem ipsum in the deliverable.
- Material U claim in hard mode, or a hidden known limitation.

Hard mode spot-checks three material claims (numbers, citations, API behavior; all if fewer than three) with fresh tool calls and confirms the deliverable matches the raw source. Record which claims and the coverage (k/N, k = min(3, N)). A failed spot check reopens the audit.

Gate fails: run `references/iteration.md`. Blockers first, at most three rounds, stop on pass, zero net progress or oscillation, or missing access. Never raise a score to close a gap; report what remains.

## 8. Output contract

End every deliverable with the four-block contract:

```text
Assumptions: what was inferred, and what would change if wrong.
Verification: V/S/A/U summary plus the deterministic checks run; name every A and any advisory U; say when the audit was self-assessed.
Limitations: what this does not cover, paywalled or unverified scope, and why it matters.
Next check: the single most useful verification the reader should run.
```

Label only material claims inline; labelling every sentence is noise.

## 9. Composing with other skills

One owner per dimension. RAS owns evidence, the gate, and the contract; a craft skill owns its craft.

- `humanizer` owns the prose rewrite. Hand it the draft after the facts are labelled; `references/anti-slop.md` is the fallback when it is absent. If its rewrite drops a number, date, citation, or ranking, restore it and relabel the claim.
- `karpathy-guidelines` owns code change discipline: smallest diff, no speculative abstraction, verify by running. RAS adds the audit gate on top.
- A taste or design skill owns aesthetic and UX judgement. RAS treats its output as the draft, then checks claims and hard fails. Taste cannot overrule a hard fail.

Disagreement: the narrower skill wins for its artifact, RAS keeps the gate, and the contract names the conflict. A handoff is verified, not trusted: rerun the deterministic checks after it returns.