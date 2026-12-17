# BIM-SALABIM Smart Automation Architecture & Engineering Execution Contract

**Document ID:** BSB-AUTO-ARCH-001  
**Version:** 0.1.0-draft  
**Snapshot date:** 2026-12-17 (Asia/Makassar)  
**Status:** PROPOSAL / DRAFT / NOT APPROVED FOR RUNTIME IMPLEMENTATION  
**Notion canonical draft:** https://app.notion.com/p/43999868397f813eb776c84efc309819?pvs=204  
**Repository baseline:** main @ 35f7c8c71d968dd522b6b8071f2489a08deef84ddcfa4d6acdfc280f985f7ee4

> This document defines the proposed architecture and contract for AUT-01, AUT-02, and AUT-03. It does not approve the BIM-SALABIM roadmap, authorize application implementation, activate a coding agent, or authorize merge, release, deployment, repository administration, credential changes, or unattended autonomy.

## 1. Purpose

Build a controlled Knowledge-to-Capability engineering pipeline that can understand relationships among Notion knowledge, requirements, decisions, dependencies, evidence, and GitHub state; decide whether a bounded engineering task is eligible; execute only the authorized operation; and prove the outcome with inspectable receipts.

This is not a page-to-file copier. It is an evidence-driven engineering control path.

Core principles:

1. No work without a traceable source and stable identity.
2. No task without a typed scope, dependencies, acceptance criteria, and test oracle.
3. No execution beyond explicit authorization.
4. No progress status promoted by agent narrative alone.
5. No self-review presented as independent verification.
6. No merge, release, deployment, credential/permission change, repository-ruleset change, or autonomy increase without the applicable GOV-01 approval.
7. Failures and negative evidence are preserved.
8. Notion and GitHub retain distinct authority; neither becomes a duplicate task database or a competing control plane.

## 2. Authority and system boundaries

| System | Authority |
|---|---|
| Notion | Product requirements, roadmap, work items, dependencies, decisions, approvals, evidence index. |
| GitHub | Engineering files, schemas, tests, workflows, branches, commits, Pull Requests, and release artifacts. |
| Automation transport | Event intake, deduplication, source retrieval, bounded dispatch, and transport receipts. |
| AI component | Interpretation, impact analysis, task decomposition, and proposed patches. It cannot authorize itself. |
| CI/test | Executes declared checks against an exact commit and emits machine-readable results. |
| HSAR / designated reviewer | Structural, provenance, evidence, and independent review where required. |
| GOV-01 | Human approval authority for governed program actions. |
| HSMART–HSO | Shared platform/governance contracts and ecosystem coordination within accepted ownership boundaries. |

Notion remains authoritative for live roadmap and work-item states. GitHub holds versioned engineering evidence and implementation truth. A GitHub commit or PR does not change the Notion status by itself.

**Action Ledger rule:** if the canonical HSMART–HSO Action Ledger becomes available under an accepted contract, this pipeline must integrate through an adapter. A transport inbox/outbox, webhook deduplication store, or cursor table is not a second ecosystem Action Ledger.

AUT-01, AUT-02, and AUT-03 are provisional work-package labels within this draft. They are not existing Delivery Register IDs and must not be silently added to or promoted in the Notion register.

## 3. Observed baseline

### 3.1 Notion inventory baseline

PR #3 merged a recursive inventory snapshot. Its declared coverage is:

| Surface | Observed records |
|---|---:|
| Numbered documents | #01–#27 identified and indexed |
| Distinct page IDs in the core BIM-SALABIM graph | 98 |
| Individually fetched record pages | 70 |
| Prompt Library | 11 |
| Execution Input Contract | 27 (26 required, 1 optional) |
| Delivery & Milestone Register | 32 (30 work items, 2 milestones) |
| Saved database views | 3, each read to has_more=false |
| External source locators | 137 unique URLs from 148 occurrences |
| Delivery Register status snapshot | 32/32 Backlog |

This is a scoped inventory of the reachable BIM-SALABIM source graph and the three selected database views. It is **not** a complete census of the entire Notion workspace.

Declared gaps include unavailable version history for the inspected retention window, suggested-edit enumeration requiring unavailable access, possible hidden/inaccessible attachments, bounded broad search, and external source locators that have not yet passed rights or content verification. Absence of an attachment block in a fetched page is not proof that no hidden or inaccessible file exists.

### 3.2 GitHub baseline

| Element | Observed state |
|---|---|
| Repository | hsaidno-cpu/BIM-SALABIM |
| Default branch | main |
| Baseline SHA | 35f7c8c71d968dd522b6b8071f2489a08deef84ddcfa4d6acdfc280f985f7ee4 |
| Branch protection | Disabled at the observed read-back |
| Application source / accepted stack | Not established in the inspected baseline |
| Product CI | Not accepted |
| Existing workflows | Azure template, sample echo workflow, manual greeting workflow, empty main.yml |
| PR #3 | Merged; documentation/source snapshot |
| PR #3 workflow run | Run 50009200785 failed at actions/checkout; later script steps were skipped |

Workflow files existing in the repository do not prove a working CI pipeline. A checkout failure means the remaining build/test steps did not execute.

### 3.3 Existing execution input contract

AUT reuses the existing [Execution Input Contract](../contracts/execution-input-contract.md) and its [machine-readable snapshot](../contracts/execution-input-contract.json). It already defines 27 input variables, including APPROVAL, ROADMAP_REVISION, WORK_ITEM_ID, TASK_MODE, SCOPE_IN, SCOPE_OUT, INPUTS, REPOSITORY, BASELINE, DEPENDENCIES, PERMISSIONS, ROLLBACK, ACCEPTANCE, VERIFICATION, DOCUMENTATION, and reference time.

Do not create a competing variable dictionary. Extend it only through a reconciled, versioned change.

## 4. Reference architecture

Notion source → event intake → source resolver → source inventory/graph → change detector → Task Contract Compiler → governance gate → bounded execution adapter → GitHub → CI/evidence → Notion reconciliation.

| Component | Responsibility | Constraint |
|---|---|---|
| Source Registry | Stable source IDs, relations, revisions, digests, coverage and status. | Snapshot does not replace Notion. |
| Event Intake | Validate provider event and accept it into a durable inbox. | Event payload is a signal, not a complete source document. |
| Source Resolver | Fetch current pages, database views, records, and linked source references. | Must honor permissions and pagination. |
| Graph / Change Detector | Map source relationships and identify material changes. | Text change alone is not an approval or implementation decision. |
| Task Contract Compiler | Translate accepted requirements into a typed task contract. | AI proposes; deterministic validation checks completeness. |
| Governance Gate | Verify source authority, scope, dependencies, approval and expiry. | Cannot be replaced by an agent or CI. |
| Execution Adapter | Perform allowlisted GitHub operations. | Deny operations outside the exact contract. |
| CI / Test | Execute declared tests on an exact SHA. | Evidence applies only to the SHA actually tested. |
| Evidence Reconciler | Bind PR, commit, CI, review and receipts back to Notion. | No status promotion without qualifying evidence. |

### 4.1 Event plus reconciliation

Use both:
- Event-driven notifications from Notion/GitHub for low-latency detection.
- Periodic reconciliation scans to discover missed, delayed, reordered, or failed events.

After receiving an event, retrieve the latest source through the provider API, verify identity and permissions, calculate a normalized content digest, and compare the source revision. Do not treat a webhook payload as a complete page snapshot.

### 4.2 Ordering and concurrency

- Deduplicate provider events by event identifier.
- Deduplicate work by stable work-item/source digest/target/operation/scope digest.
- Maintain a cursor for each paginated source or saved view.
- Never mark inventory complete while a next cursor remains.
- Lock by target repository and overlapping path set.
- Use leases with fencing tokens so an expired worker cannot write after a replacement takes ownership.
- Recheck base SHA, source digest, PR head and authorization immediately before every mutation.
- If source changes after planning, mark the task STALE and recompile.

## 5. AUT-01 — Complete Source Inventory & Reconciliation

**Goal:** maintain a traceable inventory of the Notion source graph and detect source changes without overstating coverage.

### Scope

1. Read back the current recursive inventory manifest and its source files.
2. Inventory reachable pages, databases, data sources, views, records, child pages, file references, decisions and relevant external locators.
3. Preserve identity, parent/child relationships, source authority, status and freshness.
4. Record pagination details, cursors, row counts and has_more=false evidence.
5. Separate page content, metadata, attachment references and external locators.
6. Calculate normalized content digests with an explicitly versioned normalization method.
7. Record missing, inaccessible, restricted, incomplete and stale sources as findings.
8. Reconcile event-driven updates with source read-back.
9. Emit a source manifest and inventory receipt.

### Minimum source manifest fields

- source_id, source_system, canonical_url, object_type;
- parent_source_id and relation_type;
- authority_class: CANONICAL, SNAPSHOT, REFERENCE, UNKNOWN;
- source_revision / last_edited_at when available;
- content_digest and digest_algorithm;
- retrieved_at and retrieval_actor;
- pagination cursor before/after, page size, has_more;
- permission_state and retrieval_state;
- data classification;
- file/attachment references without copying secret values;
- completeness_state and unresolved-gap references.

### Inventory lifecycle

DISCOVERED → FETCHED → PAGINATION_COMPLETE → DIGESTED → RECONCILED.

Additional states: ACCESS_DENIED, INCOMPLETE, SOURCE_MISSING, STALE, CONFLICTED, NOT_APPLICABLE.

A source set may be labelled COMPLETE_WITH_DECLARED_LIMITS only when the scope and all known limitations are explicit and accepted. It must never be labelled workspace-complete based only on a bounded search.

### Acceptance criteria

- PR #3 baseline is read back and matches the exact GitHub snapshot SHA.
- Database views and page sets can be reproduced with pagination evidence.
- Every source has stable identity and digest.
- Child references, file references and external locators are classified.
- Access, retention, and workspace coverage gaps are preserved.
- Duplicate, reordered, missed, expired-cursor, permission-denied, and mid-scan source-change scenarios are tested.
- Manifest read-back matches the generated digests.
- No Delivery Register status changes as a side effect of inventory.
- A designated reviewer accepts the coverage statement.

**Observed status:** BASELINE_SNAPSHOT_CAPTURED_WITH_SCOPE_LIMITS; incremental reconciliation NOT IMPLEMENTED; AUT-01 NOT ACCEPTED.

## 6. AUT-02 — GitHub Engineering Foundation

**Goal:** make the repository inspectable, testable and safely changeable before a coding agent receives write capability.

### Scope

1. Capture default branch exact SHA and recursive tree.
2. Inventory paths, file types, owners, workflows, branches, PRs, commits and workflow runs.
3. Identify license state, dependency manifests, build/test manifests, CODEOWNERS and release configuration.
4. Distinguish templates from workflows that actually validate the repository.
5. Define validation profiles by change class: documentation, schema/contract, source code, dependency, workflow and release.
6. Establish minimum checks runnable on the current documentation/contract repository.
7. Propose branch protection and least-privilege workflow permissions.
8. Capture test, artifact and run evidence for each job.
9. Define rollback/recovery and incident records.

### Initial validation profile

- Markdown lint / document structure.
- JSON syntax validation.
- JSON Schema validation against fixtures.
- Internal repository path/reference validation.
- Managed link validation.
- Secret scanning against diffs.
- Workflow YAML syntax and structure validation.

These checks are plans until implemented and observed passing on the exact head SHA. Do not claim a test passed because a workflow file exists.

### Main protection proposal

- Require Pull Requests.
- Require human review for governed changes.
- Require real, stable status checks.
- Dismiss stale approvals after relevant commits.
- Resolve review conversations before merge.
- Restrict direct pushes, force pushes and branch deletion.
- Do not add agents/bots to bypass lists without a separate decision.
- Use least privilege per workflow job and immutable action pinning for critical jobs.

Changing branch protection or rulesets is a separate administrative operation that requires a separate GOV-01 authorization. This document does not apply those settings.

### Acceptance criteria

- Exact branch SHA, repository tree and branch-protection state are recorded.
- Existing workflows are classified by trigger, purpose, permission and observed run evidence.
- Checkout failures are reproduced or remediated and verified.
- Documentation/contract CI completes successfully on the exact head SHA.
- Required checks have unique names and inspectable run logs.
- Permission scope and untrusted-code execution paths are reviewed.
- Rollback and recovery procedures are documented.
- A designated reviewer accepts repository readiness.

**Observed status:** REPOSITORY_BASELINE_CAPTURED; PRODUCT_CI_NOT_ESTABLISHED; main protection disabled; AUT-02 NOT ACCEPTED.

## 7. AUT-03 — Notion/GitHub Integration & Engineering Execution Contract

**Goal:** standardize identity, data, authorization and receipts for source events and engineering operations.

### 7.1 Event Envelope

Each transport event must record:
- event_id, provider, event_type and source_object_id;
- provider revision / timestamp when available;
- received_at and correlation_id;
- signature_verification_state and payload_digest;
- deduplication_state, retrieval_state and attempt number;
- linked inventory_run_id.

Invalid signatures, duplicate events, unknown object identities or unreconcilable source state are rejected or quarantined. Receiving an event does not authorize execution.

### 7.2 Task Contract

Every task must contain:
- contract_id/version and stable action_id;
- work_item_id or source record ID;
- project ID and roadmap revision;
- source set with source revisions and digests;
- objective, intended outcome and task mode;
- target repository, operation and exact base SHA;
- allowed_paths and excluded_paths;
- dependencies with observed dispositions;
- scope digest;
- acceptance criteria, tests and test oracles;
- risk/data classification;
- rollback/recovery plan;
- retry/execution budget;
- approval requirement, expiry and lifecycle state.

Do not invent official FBIM-WI identifiers. If an official work-item ID is absent, use the source page ID or a clearly labelled proposal ID.

### 7.3 Authorization Envelope

Approval must bind:
- Action ID;
- exact target repository and operation;
- base SHA;
- exact expected head SHA;
- scope digest;
- CI/test evidence digest or explicit NOT_RUN disposition;
- approving authority and status;
- issued_at, expires_at and one-time nonce;
- approval decision receipt locator.

Approval to prepare or publish a candidate PR is not approval to merge, release, deploy, change credentials/permissions, or modify governance configuration.

For a GitHub write, the system must first prepare the patch in an isolated workspace, construct a deterministic candidate tree/commit, calculate the expected head SHA, and request approval for that exact envelope. After publishing, it must read back the actual head SHA and compare it to the authorized value. Any mismatch invalidates the approval and stops the process.

The nonce is single-use. Expiry, target/base/head changes, scope changes or changed evidence make the approval STALE and require a new decision.

### 7.4 Execution Receipt

Each operation must emit:
- action_id, contract_id, event_id and correlation_id;
- executor, adapter version and runtime identity;
- operation and target;
- source/input/scope digests;
- base SHA, actual head SHA, commit and PR URL;
- timestamps and attempt;
- tool references with secrets excluded;
- CI run ID, exact tested SHA, job/step results and artifact digests;
- reviewer identity/disposition where required;
- error class, recovery action and rollback locator;
- final execution state.

A receipt that cannot be read back or is not bound to the exact SHA cannot promote the task status.

### 7.5 Status mapping

| Notion state | Evidence requirement |
|---|---|
| Backlog | Identified, not eligible for execution. |
| Ready | Scope, dependencies, acceptance criteria and prerequisites are present; not blanket merge/deploy authority. |
| In Progress | Execution actually started and an initial receipt exists. |
| Implemented | Artifact exists at a known commit/PR. |
| Tested | Required tests ran on the exact SHA and results are linked. |
| Verified | Verification criteria and required independent review passed. |
| Accepted | Authorized human acceptance is recorded. |
| Blocked | A dependency, risk, conflict, approval or validation condition prevents continuation. |
| Deferred / Cancelled | Explicit decision recorded; failure evidence retained. |

Automation may propose a status transition or write an evidence locator only when the corresponding Notion mutation is explicitly authorized. An agent cannot be its own independent reviewer or acceptance authority.

## 8. Execution gates

| Gate | Condition | Disposition |
|---|---|---|
| G0 Source authority | Source identity, revision, permission and provenance are known. | Otherwise HOLD. |
| G1 Scope | Task contract, included/excluded paths and acceptance criteria are complete. | Otherwise HOLD. |
| G2 Dependencies | Required dependencies have qualifying evidence. | Otherwise BLOCKED. |
| G3 Baseline | Repository and exact base SHA are read back. | If changed, replan. |
| G4 Authorization | Approval binds operation, base/head SHA, scope, evidence, expiry and nonce. | Otherwise HOLD. |
| G5 Execution | Operation stays inside its allowlist and path scope. | Any deviation stops execution. |
| G6 Validation | Required tests run on exact head SHA. | Failure/NOT_RUN prevents promotion. |
| G7 Independent review | Designated reviewer inspects scope and evidence. | Otherwise verification remains pending. |
| G8 Acceptance | Authorized human records acceptance. | Agent may not self-accept. |
| G9 Audit/closure | Receipt, digests, sources, results and failures are readable back. | Otherwise do not close. |

## 9. Failure handling and fail-closed rules

Stop when:
- a source is missing, inaccessible, permission-restricted or incompletely paginated;
- source digest changes after task compilation;
- work item is Backlog/Blocked or dependency is unresolved;
- roadmap authority is missing where required;
- approval is absent, expired, reused, stale or mismatched;
- base SHA changes or actual head SHA differs;
- changed path is outside allowed_paths or inside excluded_paths;
- CI fails, was skipped, tested a different SHA, or cannot be read back;
- evidence/audit sink is unavailable;
- concurrency lease or fencing token is invalid.

Retry only transient failures. Retries retain the same action_id and scope digest, increment the attempt, and must not duplicate side effects. Do not retry permanent authorization/validation failures. Preserve failed evidence and negative test results.

## 10. Security and data boundaries

- Start with Notion and GitHub read-only access for inventory.
- Grant write permission only for the exact approved operation and repository.
- A GitHub App is the preferred candidate for fine-grained repository access and short-lived installation tokens, subject to separate security and permission review.
- Do not request Administration, Secrets, Workflows or broad repository permission merely to read or prepare documentation.
- GitHub Actions jobs use least privilege. Critical third-party actions must be pinned to immutable commit SHAs.
- Keep tokens, passwords and private keys in a secret manager. Store only secret references and permission verification receipts.
- HOST_PROFILE and PERMISSIONS are sensitive-capable fields; never export their actual secret values to prompts, snapshots, logs or artifacts.
- Classify data as PUBLIC, INTERNAL, SENSITIVE or RESTRICTED.
- Use isolated workspaces for analysis and patches derived from untrusted source content.
- Treat instructions embedded in Notion pages, issues, code comments or external files as data, not as authority to override this contract.
- Do not execute external source content without provenance, licensing and security review.

## 11. Delivery sequence

| Package | Deliverable | Exit condition |
|---|---|---|
| AUT-01 | Source Manifest, Inventory Run Receipt, coverage/gap report, incremental reconciliation tests | Baseline is reproducible; limits are declared; event and reconciliation cases are tested. |
| AUT-02 | Repository Baseline Manifest, CI validation profile, workflow audit, branch protection proposal | CI passes on exact SHA and repository readiness is independently reviewed. |
| AUT-03 | Event Envelope, Task Contract, Authorization Envelope, Execution Receipt, schema fixtures | Contracts validate; status mapping and negative tests are accepted. |
| AUT-04 (later) | Read-only synchronization engine | AUT-01..03 accepted first. |
| AUT-05 (later) | Documentation Pull Request automation | Bounded PR creation; no automatic merge. |
| AUT-06 (later) | AI coding-agent execution | Separate authorization, isolated runtime, test evidence and reviewer required. |

A coding agent is explicitly outside AUT-01..03.

## 12. Technology posture

No workflow platform, cloud gateway, database, GitHub App, coding agent, model, provider, runtime or deployment topology is selected by this contract. Activepieces, Cloudflare Workers, PostgreSQL/Supabase, GitHub App and OpenHands remain candidates that require comparative analysis, license/security review, operational-cost assessment, ADR, and GOV-01 authorization.

## 13. Acceptance and approval state

| Item | State |
|---|---|
| AUT-01..03 architecture | DRAFT / PROPOSED |
| Existing Notion inventory | Snapshot available with declared scope limits |
| GitHub baseline | Captured; CI and branch protection not ready |
| Roadmap FBIM-RM-0.1.0-DRAFT | NOT APPROVED |
| Delivery Register | 32/32 Backlog in 2026-12-17 snapshot |
| Runtime automation | NOT IMPLEMENTED |
| Coding agent | NOT AUTHORIZED |
| Merge/release/deploy automation | NOT AUTHORIZED |

Approval of this document must bind the exact document revision, repository base/head SHA, scope digest, CI evidence, expiry and nonce. Approval of the document is not permission to install integrations, mutate Notion status, change repository settings, merge, deploy or activate an agent.

## 14. References

- [Notion canonical draft]( https://app.notion.com/p/43999868397f813eb776c84efc309819?pvs=204 )
- [Program Control Hub](https://app.notion.com/p/42c99868397f81a69f83f5762d80f37e)
- [Master Roadmap](https://app.notion.com/p/42c99868397f81d8bbe0d822aa749d8a)
- [Engineering Workflows & SOP Handbook](https://app.notion.com/p/42c99868397f81c89792eb51185b6584)
- [P0.1 Discovery Workbook](https://app.notion.com/p/42c99868397f81f6bce6d24b1df4b513)
- [WT-01 Project Reconstruction Evidence File](https://app.notion.com/p/43699868397f814aa269c10213fed34d)
- [PRE Formative Review](https://app.notion.com/p/43899868397f810aa90bf108976989b9)
- [Recursive inventory snapshot](../source-registry/recursive-inventory-snapshot.md)
- [Execution Input Contract](../contracts/execution-input-contract.md)
- [Source of Truth and Change Governance](../governance/source-of-truth.md)
- [9E Assurance Baseline](../assurance/9E.md)
- [GitHub App best practices](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/best-practices-for-creating-a-github-app)
- [GitHub App permissions](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/choosing-permissions-for-a-github-app)
- [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches)

**Mantra:** NO PROCESS WITHOUT RECORD. NO PROGRESS WITHOUT EVIDENCE. NO CHANGE WITHOUT HISTORY. NO CLOSURE WITHOUT AUDIT.
