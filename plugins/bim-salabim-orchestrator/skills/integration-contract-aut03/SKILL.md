---
name: integration-contract-aut03
description: Use when designing or reviewing BIM-SALABIM Notion/GitHub automation contracts, Event Envelopes, Source Manifests, Task Contracts, GOV-01 authorization binding, Execution Receipts, idempotency, retries, fencing, state mapping, or AUT-03 gates.
---

# Integration Contract — AUT-03

## Objective

Define the exact data, identity, permission, state and evidence contracts between source intelligence and bounded engineering execution. Reuse the existing BIM-SALABIM Execution Input Contract; do not create a competing input dictionary.

## Subskills

- `CTR-03A` Event Envelope.
- `CTR-03B` Source Manifest.
- `CTR-03C` Task Contract.
- `CTR-03D` Authorization Envelope.
- `CTR-03E` execution/inventory receipts.
- `CTR-03F` idempotency, retry, concurrency and state controls.

## Contract construction

### 1. Event Envelope

Require event identity/provider/type/source object, source revision or provider timestamp where available, received time, correlation ID, signature-verification state, payload digest, deduplication state, retrieval state, processing attempt and linked inventory run. Treat an event as a change signal, not a page copy or execution permission. Reject/quarantine invalid signatures, unknown identities, duplicate side effects and irreconcilable events.

### 2. Source Manifest

Require stable source system/ID/canonical URL/object type, parent and relation, authority class, source revision, retrieval time/actor, normalized content digest/algorithm, pagination cursor state, permission/retrieval state, data classification, file references and declared limitations.

### 3. Task Contract

Require contract ID/version, unique Action ID, existing work-item ID or source-record ID, project/program ID, roadmap revision, source set with revisions/digests, objective/expected result, task mode, target repository/operation, base ref and exact base SHA, allowed and excluded paths, dependency states/evidence, scope digest, required tests/test oracle, acceptance criteria, risk/data classification, rollback/recovery, execution budget/retry policy, approval requirement and expiry.

Use the existing 27-variable execution input dictionary. Do not fabricate `FBIM-WI-*` IDs; use the real source page/record identity or a clearly labelled proposal ID.

### 4. Authorization Envelope

Before a governed write, validate all of the following as one inseparable scope:
- Action ID;
- target repository and exact operation;
- base SHA;
- exact expected head SHA;
- scope digest including allowed paths and content;
- CI/test evidence digest or explicit `NOT_RUN` disposition;
- approving authority and explicit decision;
- issued/expiry time;
- one-time nonce;
- decision and approval receipt locator.

Any target/base/head/scope/evidence change, expiry, nonce reuse or authority mismatch makes the approval STALE/INVALID. A branch/PR preparation approval does not authorize merge, release, deployment, permission/credential change, repository-ruleset change or autonomy increase.

### 5. Execution and inventory receipts

Capture action/contract/event/correlation identifiers, executor/adapter/runtime identity, operation/target, input/source/scope digests, base/candidate/actual head SHA, commit/PR, times/attempt, safe tool invocation reference, CI run and exact tested SHA, job/step results, artifact digests, reviewer/disposition, error/recovery/rollback and final state. Secrets never belong in receipts. Read back receipts and compare to exact artifacts; no status promotion without qualifying evidence.

## Reliability controls

- Idempotency key includes stable work item/source digest/target/operation/scope digest.
- Deduplicate events by provider event identity and detect duplicate side effects.
- Persist per-source cursor and processing attempts.
- Use a lease plus fencing token so a stale worker cannot write after handoff.
- Lock conflicting path sets/targets; recheck source digest, base SHA, PR head and approval immediately before mutation.
- Retry only classified transient failure while preserving Action ID/scope; permanent permission, validation, signature, scope and stale-approval failures stop without automatic retry.
- Preserve all negative results and retry attempts.

## Gate evaluation

Apply G0 source authority; G1 typed scope/acceptance; G2 dependencies; G3 exact baseline; G4 authorization; G5 bounded operation; G6 exact-SHA validation; G7 independent review; G8 authorized acceptance; G9 audit/closure. Gate details and fail behavior are in `references/automation-contract-and-gates.md`.

## Status semantics

Do not equate `Ready` with permission to write/merge/deploy. `Implemented` requires a known artifact/commit; `Tested` requires actual required tests on exact SHA; `Verified` requires required evidence and independent/designated review; `Accepted` requires an authorized human record. Do not let the executor self-review or self-accept.

## Non-duplication boundary

This plugin does not own a canonical Action Ledger or task database. Transport inbox/outbox, cursors and deduplication state are not substitutes. If the canonical HSMART–HSO Action Ledger is accepted and available, use an adapter under its contract.

## Outputs

Versioned schemas/contracts, field dictionary reuse map, validation fixtures, negative-test matrix, state-transition table, threat/permission boundary, and a clear `DRAFT`/`PROPOSED` status until independently accepted and authorized.
