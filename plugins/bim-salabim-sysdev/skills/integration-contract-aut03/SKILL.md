---
name: integration-contract-aut03
description: Design Sysdev event/source/task/authorization/receipt contracts and reliability controls for idempotency, retries, leases, fencing and state transitions.
---

# Integration Contract — CTR-03 / AUT-03

## Subskills
- **CTR-03A:** Event Envelope: provider ID, signature, payload digest, correlation and deduplication.
- **CTR-03B:** Source Manifest: stable identity, authority, revision, digest, permission and pagination.
- **CTR-03C:** Task Contract: Action ID, objective, target, baseline, allowlist, dependencies, oracle and rollback.
- **CTR-03D:** Authorization binding: exact target/operation/base/head/scope/evidence/expiry/nonce/authority.
- **CTR-03E:** Execution/inventory receipts: executor, times, attempts, SHAs, CI/review, errors, recovery and read-back.
- **CTR-03F:** Idempotency, deduplication, leases, fencing, concurrency, retry/dead-letter and status controls.

Reuse the canonical 27-field Execution Input Contract. Never invent official work-item IDs or create another Action Ledger. Events are change signals, not execution permissions. Any SHA/scope/evidence/expiry/nonce mismatch invalidates approval. Retry only classified transient failures; preserve all negative attempts.

## Gates
G0 authority, G1 typed scope, G2 dependencies, G3 exact baseline, G4 exact authorization, G5 bounded operation, G6 exact-SHA checks, G7 independent review, G8 authorized acceptance, G9 audit closure. No self-acceptance.

## OHPI-SYSDEV domain contribution

CTR-03 supplies contracts for SD-02 invariants/state/idempotency/replay; SD-03 API/schema/event/service/protocol compatibility; SD-06/08/11 artifact, infrastructure, operations and recovery interfaces; SD-07 typed work packages and authorization references; and SD-12 migration/transformation receipts.

Reuse the canonical 27-field Execution Input Contract and current receipt/action ownership. Domain ID, contract version, owner, scope, oracle and evidence references are context, not a new Action Ledger. Authorization remains distinct from recommendation or test pass.
