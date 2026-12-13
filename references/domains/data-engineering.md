# Data engineering

For a pipeline or dataset someone will depend on. The craft minimum: schema, freshness, and failure behavior are stated and tested.

## 1. Requirements

- Consumers and the decision the data supports.
- Freshness: how stale is too stale.
- Volume: rows and bytes now, and the growth assumption.
- Latency: batch window or streaming.
- Retention and backfill window.
- Correctness: what a wrong row costs.
- SLA and the on-call owner.

A pipeline without a freshness requirement cannot be judged late.

## 2. Architecture

Source → ingest → raw/bronze → cleaned/silver → modeled/gold → serve.

- Raw is immutable and append-only; keep the source payload.
- Each layer has an owner and a contract.
- Transformations are code, not manual steps.
- The serving layer is shaped for the consumer's query, not the source's schema.
- A diagram with the boundaries and the failure points.

## 3. Schema

- Column names, types, nullability, and units.
- Primary key and uniqueness.
- Referential keys and their behavior on delete.
- Timestamps in UTC, with the event time and the ingestion time separated.
- Schema evolution: additive by default; a breaking change gets a version and a migration.
- A data contract between producer and consumer: fields, types, freshness, owner.

## 4. Ingestion

- Batch: idempotent load keyed by a natural or surrogate key.
- Streaming: watermarks for late data, and a stated lateness bound.
- Exactly-once is a property of the whole path, not a connector label; verify the sink.
- Deduplicate on the key, not on the whole row.
- Record the source offset or file so a rerun is possible.
- Fail the load loudly; a partial load marked success is the worst outcome.

## 5. Transformation

- One transformation, one purpose, tested.
- Deterministic: same input, same output; no `now()` in a business rule without a parameter.
- Incremental models declare the unique key and the late-arriving policy.
- Deduplicate before joining, not after.
- Joins are explicit about cardinality; a fan-out is a defect.
- SQL is formatted and reviewed like code.

## 6. Orchestration

- A DAG with dependencies, not a cron pile.
- Retries with backoff, and a dead-letter path.
- Backfills are a first-class operation: parameterized dates, idempotent.
- Alerts route to an owner, not a channel nobody reads.
- Lineage: which source produced which table.
- A runbook for the top three failures.

## 7. Data quality

Test at the boundary:

- Not null on keys.
- Unique on the primary key.
- Accepted values for enums.
- Referential integrity.
- Freshness: max event time within the SLA.
- Row count within an expected band.
- Distribution drift on a key metric.

A test that fires after the dashboard is wrong is a postmortem, not a control. Put the test before the serve layer.

## 8. Observability

- Logs with the run ID, the dataset, and the row count.
- Metrics: rows in, rows out, duration, freshness lag, failures.
- Alerts with a threshold and a runbook link.
- A status page or a table the consumer can check.
- A postmortem for every data incident, with the detection gap.

## 9. Security and privacy

- Least privilege for the pipeline's credentials.
- PII classified at the column level; mask or tokenize before the broad layer.
- No production data in a test environment.
- Row-level and column-level access where the warehouse supports it.
- Retention enforced, not documented.
- An audit trail for access to sensitive tables.

## 10. Failure modes

| Failure | Symptom |
|---|---|
| Silent partial load | Row count drops, job says success |
| Non-idempotent rerun | Duplicates after a retry |
| Fan-out join | Revenue doubles |
| Timezone drift | A daily total splits across two days |
| Late data dropped | Yesterday's numbers change silently |
| Schema break | Downstream nulls |
| Stale cache | Dashboard shows old data |
| Untested SQL | A join key typo ships |
| PII in the wide layer | A column everyone can read |
| No owner | Alerts go nowhere |

## 11. Delivery checks

- [ ] Freshness, volume, and SLA stated.
- [ ] Layers and contracts documented.
- [ ] Schema types, keys, and nullability defined.
- [ ] Loads idempotent; rerun tested.
- [ ] Quality tests run before serve.
- [ ] Alerts have an owner and a runbook.
- [ ] PII classified and masked.
- [ ] Lineage and backfill procedure documented.
