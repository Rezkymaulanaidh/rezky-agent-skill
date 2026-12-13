# Evidence table

Copy this into `.ras/<task-slug>/evidence.md` and fill it. One row per claim-source pair. The format rules are in `references/evidence.md` section 6.

## Claims inventory

| CID | Claim | Material | Type | Needed for V | Label |
|---|---|---|---|---|---|
| C1 |  | yes/no | number | two sources + recomputation |  |

A `no` needs a one-line reason in the last column. Split bundled claims before entering them.

## Sources

| CID | Source (author, title) | Tier | Source date | Locator | Supports | Label | Note |
|---|---|---|---|---|---|---|---|
| C1 |  | S1 |  | DOI / p. / line / cell | yes | V |  |

`Supports` is `yes`, `partial`, or `no`. A rejected source stays as a row. `[S1-abstract only]` marks a paywalled primary read only in abstract.

## Coverage

| Check | Count | Target |
|---|---|---|
| Material claims |  |  |
| With two independent sources, one S1/S2 |  | all material |
| With one source (S, off conclusion) |  |  |
| With none (U, narrowed or cut) |  |  |
| Contested claims with an adversarial search |  |  |
| Rejected sources with a reason |  |  |

Recompute over distinct CIDs, not rows. A claim with two sources has two rows and counts once.

## Searches

| Query | Source tried | Result | Date |
|---|---|---|---|
|  |  | new / repeat / null |  |

Three consecutive `null` rows is saturation. Record the queries; "I searched" is not a record.

## Cross-artifact check

| Key figure | Source value | In text | In table | In chart | Match |
|---|---|---|---|---|---|
|  |  |  |  |  | yes/no |
