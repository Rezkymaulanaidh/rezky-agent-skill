# Scorecard

Fill during Phase 5 (in a fresh verifier subagent when supported, or after running deterministic checks and re-reading raw sources fresh). Every score needs a durable locator (page, slide, path:line, or command output); a score without evidence is invalid. Score one dimension across the whole artifact before moving to the next; item-by-item scoring inflates the halo effect.

Task:
Mode: hard / advisory
Verifier: subagent / single-agent-clean-reread
Date:

## Scale

0 broken (auto-fail), 1 weak, 2 acceptable, 3 strong and verified. Per-dimension definitions: SKILL.md section 7.

## Dimensions

| Dimension | Score (0-3) | Evidence / locator / tool output | Note |
|---|---|---|---|
| Accuracy | | | |
| Completeness | | | |
| Domain craft | | | |
| Structure | | | |
| Traceability | | | |

Total: __ / 15
Gate: no zero, total >= 12/15, and zero hard fails. Pass / Fail

## Hard fails (mirror of SKILL.md section 7; SKILL.md wins if they differ)

- [ ] Unresolvable citation, or a citation that does not support the claim
- [ ] Number with no source, or a source that does not support it
- [ ] API, function, or flag absent from the claimed version
- [ ] Missing or mismatched file, line, or figure reference
- [ ] Generated file will not open, or temporary artifacts remain
- [ ] Explicit user requirement unmet
- [ ] Placeholder, TODO, or lorem ipsum in the deliverable
- [ ] Material U claim in hard mode, or a known limitation hidden from the reader

Any checked box is a fail, regardless of total.

Spot check (hard mode, 3 claims): re-verify three material claims (prioritizing numbers, citations, and API behavior) from raw sources or fresh tool runs without consulting notes. Record which three and the coverage (3/N). A failed spot check reopens the audit.

## Defects

| ID | Dimension | Severity | Location | Defect | Fix | Status |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verdict

Pass / Advisory pass / Fail
Residual defects: (list, or "none")
