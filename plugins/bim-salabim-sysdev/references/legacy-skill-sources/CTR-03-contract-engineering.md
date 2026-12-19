---
name: contract-engineering
description: Use for API, event, identity, capability, Action, Approval, Execution Receipt, state-transition, schema-versioning, idempotency, retry, and cross-system contract engineering.
---

# Contract Engineering

## Procedure
1. Identify the owner and authoritative source of every field, object, event, and state.
2. Define stable identity, schema version, producer/consumer, required/optional fields, nullability, constraints, and compatibility policy.
3. Define Domain Event Envelope, delivery identity, payload digest, correlation, deduplication, signature verification, and retry semantics.
4. Define Action ID and execution contract, target, operation, source revisions, scope, dependencies, acceptance, test oracle, expiry, and rollback.
5. Define Approval Envelope bound to GOV-01, action, repository/operation, base SHA, exact expected head SHA, scope digest, evidence disposition, expiry, nonce, and originating instruction.
6. Define Execution Receipt with runtime/tool identity, operation, timestamps, attempts, exact SHAs, CI/test results, logs, artifacts, digests, errors, rollback/read-back.
7. Define status transitions. Do not conflate implemented, tested, verified, accepted, and active.
8. Add positive, negative, compatibility, replay, conflict, stale-SHA, and idempotency fixtures.
9. Avoid creating a competing global contract owner, ledger, or registry.

## Output
Canonical Contract Specification, machine-readable schema, compatibility matrix, fixtures, contract-test receipts.
