# AUT-01–AUT-03 Contract & G0–G9 Gates

**Status:** derived from Notion Smart Automation Architecture & Engineering Execution Contract v0.1 (DRAFT / PROPOSAL / NOT APPROVED FOR RUNTIME IMPLEMENTATION). AUT identifiers here are plugin-local labels, not Delivery Register IDs.

## AUT-01 — Source inventory
Record stable source ID/system/object type, authority, parent/relations, revision, retrieval, permissions, classification, pagination, normalized digest, attachments and gaps. Sequence: DISCOVERED → FETCHED → PAGINATION_COMPLETE → DIGESTED → RECONCILED. Webhooks are change signals, not content authority. No completeness claim while cursors/material access gaps remain.

## AUT-02 — Engineering foundation
Inspect exact repository SHA/tree, paths, dependencies, build/test manifests, ownership, workflows, logs, artifacts, licenses, security, SBOM needs and rollback. A workflow file or green unrelated status is not product validation. Bind checks to exact SHA/run/job/step, environment and readable result.

## AUT-03 — Contracts
**Event Envelope:** provider identity/type, source revision, received time, correlation, signature state, payload digest, dedup/retrieval state and attempt. Event ≠ permission to execute.  
**Task Contract:** contract ID/version, Action ID, source/work-item identity, objective, target/operation, base SHA, allowlist, dependencies, scope digest, oracle, acceptance, risk, rollback, budget and expiry. Reuse canonical 27-field Execution Input Contract; never invent IDs.  
**Authorization Envelope:** exact Action ID, target/operation, base SHA, expected head SHA, scope digest, CI/test digest or NOT_RUN, authority, issued/expiry, single-use nonce and receipt locator. Any mismatch/expiry/reuse invalidates approval.  
**Execution Receipt:** executor/adapter/runtime, operation, digests, base/candidate/actual SHA, commit/PR, time/attempt, CI exact tested SHA, job/step, artifacts, reviewer, errors and recovery. No secrets in receipts.

## Gates
| Gate | Proof | Failure |
|---|---|---|
| G0 | Source authority, identity, revision and permissions | HOLD |
| G1 | Typed scope/allowlist and acceptance | HOLD |
| G2 | Dependencies evidenced satisfied/accepted | BLOCKED |
| G3 | Exact target and base SHA reread | Replan |
| G4 | Valid exact authorization/expiry/nonce | HOLD |
| G5 | Only approved operation/paths | Deny |
| G6 | Required checks on exact head SHA | No promotion |
| G7 | Independent/domain review | Wait |
| G8 | Authorized human acceptance | No self-accept |
| G9 | Readable receipt/history/read-back | Do not close |

Fail closed for source gaps, digest drift, blocked dependencies, wrong SHA/scope, stale approval, failed/missing CI or missing receipt. Retry only classified transient failures. Never create a second master orchestrator or canonical Action Ledger. Merge/release/deploy/credentials/permissions/ruleset/autonomy changes require separate explicit GOV-01 approval.
