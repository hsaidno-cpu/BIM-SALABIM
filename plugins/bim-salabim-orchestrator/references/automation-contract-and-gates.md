# AUT-01–AUT-03 contract reference

**Authority status:** derived from `BSB-AUTO-ARCH-001 v0.1.0-draft`. This is a plugin reference, not acceptance or authorization of the proposed runtime.

## AUT-01 — Complete Source Inventory & Reconciliation

Goal: preserve a traceable inventory of the reachable Notion source graph and detect changes without claiming more coverage than the receipts prove.

Inventory node types include page, database, data source, view, record, child page, file reference, decision and relevant external locator. Capture stable identity, parent/child relationship, relation type, source authority, revision, retrieval time, normalized content digest, permission state, data classification, pagination state, attachment references and unresolved gaps.

Inventory sequence:
`DISCOVERED → FETCHED → PAGINATION_COMPLETE → DIGESTED → RECONCILED`.

Additional states: `ACCESS_DENIED`, `INCOMPLETE`, `SOURCE_MISSING`, `STALE`, `CONFLICTED`, `NOT_APPLICABLE`. Do not report COMPLETE while a cursor remains, permission is unknown, or a material declared gap is unresolved. Use `COMPLETE_WITH_DECLARED_LIMITS` only when limits are concrete, quantified and accepted by an authorized reviewer.

Webhook/event payloads are change signals, not complete source copies. Re-fetch through the provider API, validate identity and permissions, compare revision and normalized digest, and reconcile with periodic scans. Preserve cursor receipts and prove `has_more=false` for every claimed-complete view.

## AUT-02 — GitHub Engineering Foundation

Goal: establish repository inspectability, reproducible validation and safe change conditions before enabling coding-agent write access.

Inventory repository identity, exact default-branch SHA, tree and path inventory, manifests, license state, dependency manifests, test/build manifests, ownership, workflow files, branch/ruleset state, commits, PRs, CI runs, logs, artifacts, security configuration and rollback capability.

Distinguish generic workflow templates from real product CI. A workflow file, green status unrelated to build/test, or skipped job is not validation. Any test result must be tied to the exact commit SHA tested.

Documentation/contract validation candidates include Markdown structure/lint, JSON and JSON Schema parsing, schema fixtures, internal path/reference checks, link validation, secret scanning and workflow YAML structural checks. These remain proposals until implemented and run successfully on an exact SHA.

Branch protection, rulesets, permission changes, CI secret changes and workflow administration are separate governed operations. Recommend but do not apply them without exact GOV-01 approval.

## AUT-03 — Notion/GitHub Integration & Execution Contract

### Event Envelope

Minimum attributes: `event_id`, provider, `event_type`, `source_object_id`, source/provider revision/timestamp when available, `received_at`, `correlation_id`, signature-verification state, payload digest, deduplication state, retrieval state, processing attempt and linked inventory-run ID. Invalid signature, unknown identity, duplicate or irreconcilable event is rejected or quarantined. Receiving an event never authorizes a task.

### Task Contract

Minimum fields: contract ID/version, stable Action ID, work-item/source-record ID, program ID and roadmap revision, source set/revisions/digests, objective/expected outcome, task mode, repository target, base ref and exact base SHA, allowed/excluded paths, dependencies, scope digest, required tests/test oracle, acceptance criteria, risk/data classification, rollback/recovery, execution budget/retry policy, approval requirement, expiry and contract status.

If a formal work-item ID is absent, use the actual source page ID or an explicit draft-proposal ID. Never invent a `FBIM-WI-*` or silently convert provisional AUT labels into Delivery Register records.

### Authorization Envelope

Every governed authorization binds:
- exact Action ID;
- repository and exact operation;
- base commit SHA and exact expected head SHA;
- scope digest including changed paths/content;
- CI/test evidence digest or explicit `NOT_RUN` disposition;
- approving authority and decision;
- issued/expiry timestamps;
- single-use nonce and decision/receipt locator.

A permission to prepare a branch or PR is not permission to merge, release, deploy, change credentials/permissions, alter repository rulesets, or increase autonomy. Any target/base/head/scope/evidence change makes the approval stale. A nonce is single-use. Re-read actual head after writes and stop if it does not equal the approved exact SHA.

### Execution Receipt

Record Action ID and contract ID, event/correlation identity, executor/adapter/runtime identity, operation/target, source/scope/input digests, base and candidate/actual head SHA, commit/PR URL, timestamps/attempt number, safe tool invocation reference, CI run ID and exact tested SHA, job/step results/artifact digest, reviewer identity/disposition, error classification, recovery/rollback locator and final execution state.

A receipt that cannot be read back or does not bind to the exact SHA cannot raise task status.

## G0–G9 execution gates

| Gate | Required proof | Fail behavior |
|---|---|---|
| G0 Source authority | Source identity, revision, permission and provenance | HOLD |
| G1 Scope | Typed task contract, included/excluded scope and acceptance | HOLD if ambiguous |
| G2 Dependencies | Required dependencies evidenced satisfied/accepted | BLOCKED |
| G3 Baseline | Repository/target and current base SHA re-read | Replan if changed |
| G4 Authorization | Valid approval bound to action, target, operation, base/head, scope, evidence, expiry and nonce | HOLD |
| G5 Execution | Only approved workspace/branch/path/operation | Deny out-of-scope writes |
| G6 Validation | Required checks run against exact head SHA | No promotion on failure/NOT_RUN |
| G7 Independent review | Designated reviewer checks scope and evidence | Wait for review |
| G8 Acceptance | Authorized human acceptance record | Agent cannot accept itself |
| G9 Audit/closure | Readable receipt, digest, source, results, failures and history | Do not close |

## Failure handling

Fail closed when a source disappears or becomes inaccessible, pagination is incomplete, a source digest changes, dependencies are blocked, roadmap revision conflicts, approval expires or nonce is reused, base/head/scope differs, changed path escapes allowlist, CI fails/is absent/uses a different SHA, receipt cannot be read, or a lease/fencing/concurrency conflict occurs.

Retry only classified transient failures. Preserve Action ID and scope digest; increment attempt and avoid duplicate side effects. Do not automatically retry permission/validation 4xx, invalid signatures, scope mismatches or stale approvals. Preserve failure logs and negative evidence.

## Status mapping

- `Backlog`: source exists but task prerequisites are not met.
- `Ready`: scope, dependencies, acceptance and prerequisites exist; this is not merge/deploy permission.
- `In Progress`: execution actually began and an initial receipt exists.
- `Implemented`: identifiable artifact exists at a commit/PR.
- `Tested`: required tests ran on the exact SHA and results are inspectable.
- `Verified`: required verification and independent review/provenance are satisfied.
- `Accepted`: authorized human authority recorded acceptance.
- `Blocked`: a prerequisite, risk, conflict, approval or check is missing.
- `Deferred` / `Cancelled`: recorded only by an authorized decision; never used to erase technical failure history.

## AUT sequence and non-duplication

1. AUT-01: source manifest, inventory-run receipt, coverage/gap report, reconciliation test plan.
2. AUT-02: repository baseline manifest, validation profile, workflow audit, branch-protection proposal.
3. AUT-03: Event Envelope, Task Contract, Authorization Envelope, Execution Receipt, schemas/fixtures and negative tests.
4. AUT-04 read-only sync engine only after AUT-01..03 are accepted.
5. AUT-05 documentation PR automation only after the prior gates; no automatic merge.
6. AUT-06 AI coding-agent execution only after the contract is accepted, environment isolated, and reviewer/authorization provisioned.

AUT may use transport inbox/outbox, cursors, deduplication keys and delivery receipts, but must not invent a second canonical Action Ledger. Integrate with the accepted HSMART–HSO Action Ledger through an adapter when available.
