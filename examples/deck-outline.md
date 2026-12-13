# Worked example: findings deck (Standard, passes)

A Standard run on a ten-slide deck for a decision meeting. The deck is the deliverable, not a summary of one.

Request: "Turn this support-ticket analysis into ten slides for the Tuesday ops review. We need a decision on whether to add a second shift."

## Activation

External audience, a decision, and a generated artifact. Standard: `references/domains/slides.md`, `references/domains/analysis.md`, `references/artifacts.md`, `references/evidence.md`. Not Deep: one artifact, one meeting, no regulated constraint.

## Phase 1: Brief

1. Audience: ops manager, finance partner, two team leads.
2. Decision: approve a second shift for Q1, defer, or run a pilot.
3. Shape: ten slides, 12 minutes, decision on slide 10.
4. Constraint: 16:9, corporate template, no more than five bullets per slide.
5. Data: `tickets.csv`, 18 months, supplied by the requester.

## Phase 2 and 3: Claims

| CID | Claim | Material | Source | Tier | Source date | Locator | Supports | Label | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Median first response rose from 4.1h to 7.8h over 18 months | yes | `tickets.csv` | S1 | 2026-11-30 | Recompute script, Appendix A1 | yes | V | Excludes 3% missing timestamps |
| C2 | The rise tracks volume, not headcount: tickets per agent rose 41% | yes | `tickets.csv` + roster | S1 | 2026-11-30 | Appendix A1 | yes | V | Roster supplied separately |
| C3 | A second shift would cut median response by roughly 30% | no | Vendor benchmark for a comparable team | S3 | undated | Vendor page, no methodology | no | U | Not used in the recommendation |

C3 is the number everyone wants and the one that cannot be supported. It is cut from the deck. The recommendation rests on C1 and C2 and a local pilot.

## Phase 4: Deliverable outline

| # | Headline (the takeaway) | Evidence | Visual | Notes |
| --- | --- | --- | --- | --- |
| 1 | Response time doubled while headcount stayed flat | C1 | Line, 18 months, zero baseline | Do not open with agenda |
| 2 | Volume grew faster than the team could absorb | C2 | Dual axis or indexed line | Explain indexing |
| 3 | The queue is worst on Monday and Tuesday | C1 | Bar by weekday | Bar starts at zero |
| 4 | Overtime is masking the gap | Roster hours | Bar | |
| 5 | Hiring alone takes two quarters to help | Hiring plan | Timeline | |
| 6 | A second shift changes coverage, not headcount | Model | Diagram | |
| 7 | The 30% figure is a vendor claim, not our data | C3 | Callout | Say it plainly |
| 8 | A four-week pilot tests the assumption | Pilot design | Table | |
| 9 | Pilot cost is bounded; the decision is reversible | Budget | Table | |
| 10 | Approve the pilot, revisit the shift in March | Recommendation | One line | Ask for the decision |

Ten slides for 12 minutes is about 1.2 minutes per slide, inside the 1.5-minute guide. Headlines read in order as the argument. Every chart has a source line and a period.

## Phase 5: Scorecard

Tier: Standard. Verifier: deterministic checks plus a self-audit; no subagent was available, so the contract says **self-assessed**.

| Dimension | Score | Points | Evidence / locator | Note |
| --- | --- | --- | --- | --- |
| Accuracy | 3 | 30.0 | C1 and C2 recomputed; C3 removed | No unsupported number survives |
| Traceability | 3 | 25.0 | Every chart has a source line; appendix has the recompute script | |
| Completeness | 3 | 20.0 | Ten slides, decision on slide 10, pilot cost included | |
| Domain craft | 3 | 15.0 | `slides.md` §2-§5 and `artifacts.md` §5 | Headlines are claims, notes carry detail |
| Structure | 3 | 10.0 | SCQA arc; headlines read as an argument | |
| **Total** |  | **100.0 / 100** | Gate 75 | Pass |

Hard fails: none. Spot check 3/3: C1, C2, and the pilot cost recomputed from the sheet.

## Output contract

```text
Assumptions: Q1 starts in January; the roster file covers the same 18 months as tickets.csv; the corporate template is the 2026 version.
Verification: C1 and C2 recomputed from tickets.csv and the roster; C3 removed as an unsupported vendor claim. Rendered to PDF and inspected at 16:9.
Limitations: The pilot effect is unknown; the deck proposes a test, not a result. Weekday patterns are descriptive, not causal. Audit is self-assessed.
Next check: Have the finance partner confirm the pilot cost line before Tuesday, and run the deck once with the room's projector to check contrast.
```
