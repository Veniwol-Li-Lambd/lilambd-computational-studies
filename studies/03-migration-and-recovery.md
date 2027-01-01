# 03 · Verifying a 30,000-row migration and recovery

**Question.** Can a verification workflow distinguish a correct migration and reverse operation from subtle row-level defects and invalid recovery evidence?

A fictional table has integer IDs, names, integer amounts and a department key; the migration adds a constant status field. An actual in-memory SQLite migration creates and populates a new table, then reconstructs the old schema. Its target rows are read back and passed to the integrated verifier.

![Migration round-trip and injected defects](../figures/migration-verification.png)

## Result

| Operation or check | Observed |
|---|---:|
| Source rows | 30,000 |
| Target rows read back from SQLite | 30,000 |
| Recovered rows | 30,000 |
| SQL round-trip differences | 0 |
| Aligned key ranges | 7 |
| Largest source range | 5,000 rows |
| Unchanged correctly migrated rows | 30,000 |

The original single-snapshot limit of 10,000 rows requires subdivision. Both source and target are partitioned on the same integer half-open key ranges. Every row is retained, including repeated IDs. The integrated review checks row equality, uniqueness/references, reversibility, backup inventory, WAL intervals, CDC barriers, lock compatibility, sequence state, replica identity, recovery timing, rollback order, and a separate small SQL rehearsal. The non-row evidence in this experiment is explicitly synthetic.

## Defect injection and independent verification

Four row-level defects were inserted: one missing row, one extra row, one changed value and one duplicated ID (two affected rows). The verifier returned 29,997 unchanged rows, one missing, one extra, one changed and two duplicate-key rows. An independent SQLite grouping and keyed comparison produced the same counts.

The WAL-gap and stale-backup variants were also blocked by the evidence and dependency checks. All three fault experiments produced a blocked review.

The integrated normal-case median runtime was **0.919 s** over three repeats. SQLite row-aggregate reference median was 0.137 s; the actual memory-only SQLite round-trip including target readback was 0.096 s. These measurements reflect the input fixture and local machine.

## Scope

All records and timestamps are fictional. This study demonstrates local SQLite migration and verification behavior. WAL, replication, lock and backup evidence are abstract inputs; a PostgreSQL instance, backup files, WAL bytes and production cutover are outside the test. The range decomposition requires a single integer partition key preserved in reverse mappings, and any declared unique key must contain that partition key.

Run `python reference.py` to reproduce the independent SQL comparisons and round-trip. The [results](../benchmark_results.json) preserve the exact observed counts and per-range diagnostics.
