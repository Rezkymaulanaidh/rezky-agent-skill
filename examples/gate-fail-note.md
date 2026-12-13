# Worked example: gate fails, fix loop runs (Deep)

Fictional scenario with invented product names and no real sources. It shows a failed audit, one bounded round from [`iteration.md`](../references/iteration.md), and an honest verdict.

Request: "Write a one-page note for the platform team recommending FooDB over BarDB, citing the 2024 benchmark."

## Activation

The platform team's decision is expensive to reverse, the note turns on a benchmark claim, and the requester supplied a citation that must be checked. Deep. One artifact does not lower the tier when the decision is irreversible and the evidence is contested.

## Round 1, audit

The draft says "FooDB is 3x faster on writes" and cites a DOI-like string that returned HTTP 404. No benchmark conditions are recorded.

| Dimension | Score | Points | Evidence / locator | Note |
| --- | --- | --- | --- | --- |
| Accuracy | 0 | 0.0 | Resolver returned 404 for the DOI; "3x" appears nowhere else | Blocker |
| Completeness | 2 | 13.3 | Brief criteria 1-3 met | Cost not covered |
| Domain craft | 1 | 5.0 | No baseline, hardware, or dataset stated | Benchmark rule in `references/evidence.md` |
| Structure | 3 | 10.0 | Headline claims match the body | |
| Traceability | 1 | 8.3 | 1 of 4 numbers has a locator | |
| **Total** |  | **36.6 / 100** | Gate 75 | Fail |

Hard fails: an unresolvable citation, and a number with no source.

| ID | Dimension | Severity | Location | Defect | Fix | Verified |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | Accuracy | blocker | p.1, para 1 | DOI does not resolve, so the claim has no support | Search Crossref and the publisher; if not found, drop the citation | yes |
| D2 | Accuracy | blocker | p.1, para 1 | "3x" has no source | Trace to benchmark tables or cut | yes |
| D3 | Domain craft | major | p.1, para 2 | No hardware, dataset, or baseline parity | Record conditions or state they are unknown | yes |

## Round 1, fixes

The DOI registry and the publisher both returned nothing. The only surviving source is a vendor blog: S3, one origin. Per [`evidence.md`](../references/evidence.md), an S3 source cannot end the search and the claim cannot be labelled `S`.

D1 and D2 are resolved by cutting the "3x" claim and its citation. D3 is resolved by stating that the conditions are unknown. The note now recommends a local benchmark instead of asserting a ratio. That is a scope change, so it appears in the contract rather than being hidden.

## Round 1, re-audit

Deterministic checks re-run first: every remaining link resolved, every remaining number traced.

| Dimension | Score | Points | Evidence / locator | Note |
| --- | --- | --- | --- | --- |
| Accuracy | 2 | 20.0 | Two remaining factual claims checked against each product's docs and `V`; the team-size assumption is `A` and does not carry the conclusion | Capped at 2 by the `A` claim |
| Traceability | 3 | 25.0 | Both claims and the local test procedure have locators | |
| Completeness | 2 | 13.3 | Requested comparison covered; cost still not covered | Declined in contract |
| Domain craft | 2 | 10.0 | Conditions stated as unknown; no invented parity | |
| Structure | 3 | 10.0 | Headline, evidence, recommendation, test | |
| **Total** |  | **78.3 / 100** | Gate 75, Accuracy >= 2, Traceability >= 2, zero hard fails | Pass |

Open blockers and majors fell from three to zero, the score rose, and no checked item regressed. The round is closed after one audit-fix-re-audit cycle; the three-round cap is not reached.

## Final contract

```text
Assumptions: The 2024 benchmark exists as the requester described; it could not be located.
Verification: 2 V, 0 S, 1 A (team-size sizing), 0 U. The "3x faster" claim and its citation were removed after the DOI failed to resolve (D1, D2). Audit is self-assessed; no independent verifier was available.
Limitations: The note no longer states a performance ratio; the recommendation rests on operational criteria only. Scope narrowed from the request.
Next check: Obtain the benchmark from the requester, or run the local write-throughput test in the note, before relying on any speed claim.
```
