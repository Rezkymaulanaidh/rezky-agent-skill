# Worked Example: Gate Fails, Fix Loop Runs (Hard Gate)

Fictional scenario (invented product names, no real sources) showing a failed audit, the fix loop in `references/iteration.md`, and an honest final verdict.

Request: "Write a one-page note for the platform team recommending FooDB over BarDB, citing the 2024 benchmark."

## Round 0: first draft

The draft states "FooDB is 3x faster on writes" and cites a DOI-like string that returned HTTP 404 when resolved. No benchmark conditions are recorded. Mode: hard (three boxes: the platform team's decision is expensive to reverse, every claim needs evidence, and the note is multi-step synthesis).

## Round 1: audit

| Dimension | Score | Evidence / locator | Note |
|---|---|---|---|
| Accuracy | 0 | Resolver returned 404 for the DOI; "3x" appears nowhere else | Blocker |
| Completeness | 2 | Brief criteria 1 to 3 met | Cost not covered |
| Domain craft | 1 | No baseline or hardware stated | Benchmark rule in `references/evidence.md` |
| Structure | 3 | Headline claims match body | |
| Traceability | 1 | 1 of 4 numbers has any locator | |

Total 7 / 15. Hard fails triggered: unresolvable citation; number with no source.

| ID | Dimension | Severity | Location | Defect | Fix | Status |
|---|---|---|---|---|---|---|
| D1 | Accuracy | blocker | p.1, para 1 | DOI does not resolve, so the claim has no support | Search Crossref and the publisher; if not found, drop the citation | open |
| D2 | Accuracy | blocker | p.1, para 1 | "3x" has no source | Trace to the benchmark tables or cut | open |
| D3 | Domain craft | major | p.1, para 2 | No hardware, dataset, or baseline parity | Record conditions or state they are unknown | open |

## Round 1: fixes

Searching the DOI registry and the publisher found no matching paper. The only remaining source is a vendor blog (S3, one origin). Per `references/evidence.md` an S3 source cannot end the search, and the claim cannot be labeled S. Fixes: D1 and D2 resolved by cutting "3x" and the citation; D3 resolved by stating that conditions are unknown. The note now recommends a local benchmark instead of asserting a ratio. That is a scope change, so it is disclosed in the contract, not hidden.

## Round 2: re-audit

Deterministic checks re-run first (resolver on every remaining link, search for every remaining number). Accuracy 2 (the two remaining factual claims, supported client libraries and replication mode, were checked against each product's docs and are V; the team-size sizing assumption is A and does not carry the conclusion), Completeness 2, Domain craft 2, Structure 3, Traceability 3. Total 12 / 15, no zero, zero hard fails. Gate passes. Net progress was positive in each round, so the 3-round cap was never reached.

## Final contract

```text
Assumptions: The 2024 benchmark exists as the requester described; it could not be located.
Verification: 2 V, 0 S, 1 A (team-size sizing), 0 U. The "3x faster" claim and its citation were removed after the DOI failed to resolve (D1, D2).
Limitations: The note no longer states a performance ratio; the recommendation rests on operational criteria only. Scope narrowed from the request.
Next check: Obtain the benchmark from the requester, or run the local write-throughput test described in the note, before relying on any speed claim.
```
