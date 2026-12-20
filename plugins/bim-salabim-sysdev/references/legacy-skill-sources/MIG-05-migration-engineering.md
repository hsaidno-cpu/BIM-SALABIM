---
name: migration-engineering
description: Use for database, schema, state, API, configuration, dependency, and repository migrations requiring compatibility, data preservation, rollback, and reapply evidence.
---

# Migration Engineering

## Procedure
1. Identify source/target schemas and versions, owners, datasets, constraints, dependencies, and exact revisions.
2. Compare objects, IDs, types, nullability, defaults, indexes, foreign keys, constraints, and lifecycle semantics.
3. Classify changes as additive, compatible, conditionally compatible, breaking, or destructive.
4. Preserve source identity, lineage, timestamps, evidence links, and unknown fields. Never silently discard unrecognized data.
5. Design forward migration, preflight, backup/snapshot, postcondition checks, rollback, and reapply.
6. Build fixtures for empty, typical, edge, malformed, duplicate, stale, and partially migrated data.
7. Test idempotency, interruption, retry, conflict, concurrency, rollback, and reapply.
8. Produce schema diffs, commands, environment versions, logs, row/object counts, digests, and receipts.
9. Escalate only if alternatives carry materially different irreversible data or compatibility consequences.

## Output
Migration Plan, schema compatibility matrix, preservation map, forward/rollback/reapply receipts, integrity diff, residual risks.
