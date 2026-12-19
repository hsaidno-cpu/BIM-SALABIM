# BIM-SALABIM Sysdev Canonical Skill Taxonomy

**Package:** `bim-salabim-sysdev`  
**Version:** 0.2.0  
**Active inventory:** 12 skills / 77 subskills  
**Identity status:** Canonical distribution; source package migration is recorded in ADR-SYSDEV-001.

Sysdev owns Software Engineering (SWE) and Systems Engineering (SYS). AIE remains cross-cutting; ECO remains controlled interoperability. Archi retains AEC/BIM semantics and its own reconstruction and acceptance engines.

## Active skill inventory

| Skill family | Skill | Responsibility | Subskills |
|---|---|---|---:|
| BSO-00 | Sysdev Master Orchestrator | Product-local routing, source-aware planning, gates and handoffs | 5 |
| SRC-01 | Source Intelligence / AUT-01 | Notion/GitHub inventory, pagination, provenance, coverage | 6 |
| ENG-02 | Engineering Foundation / AUT-02 | Repository anatomy, CI, security, licenses and supply chain | 6 |
| CTR-03 | Integration Contract / AUT-03 | Events, sources, tasks, authorization, receipts and reliability | 6 |
| REQ-04 | Requirement & Task Intelligence | Requirements, dependencies, eligibility and work proposals | 6 |
| SYSDEV-05 | Software & Systems Development | Software/system architecture and specialist engineering | 7 |
| FLO-06 | FLOSS Reuse Intelligence | Reuse/adapt/build decisions with rights and provenance | 6 |
| EXE-07 | Bounded Engineering Execution | Exact-scope preflight, authorized change and recovery | 6 |
| VER-08 | Verification & Evidence Assurance | SWE/SYS oracles, exact-SHA validation and independent review | 6 |
| SYN-09 | Knowledge Reconciliation | Authority, lineage, drift, preservation and read-back | 6 |
| AEDC-01 | Autonomous Engineering Decision Capability | In-task instruction interpretation, IBA, consequences, planning and escalation | 8 |
| MREP-07 | HSMART–HSO Merger Readiness Engineering | Specialist merger-readiness requirements, phases and acceptance | 9 |

## BSO-00 — Sysdev Master Orchestrator

- **BSO-01:** Classify discover/explain/inventory/research/decide/design/plan/implement/test/verify/reconcile/operate; route SWE, SYS, AIE and ECO.
- **BSO-02:** Resolve live Notion authority and exact GitHub state before status claims.
- **BSO-03:** Plan dependencies, invalidation edges, critical path and G0–G9 gates.
- **BSO-04:** Compose the minimum relevant skills with explicit input/output handoffs.
- **BSO-05:** Separate observed, declared, approved, proposed, inferred, unknown, implemented, tested, verified and accepted.

## SRC-01 — Source Intelligence

- **SRC-01A:** Recursive Notion/GitHub traversal with stable IDs and relation edges.
- **SRC-01B:** Pagination proof: page size, cursors, counts, `has_more` and end receipt.
- **SRC-01C:** Files, attachments, folders, comments, discussions and embedded databases.
- **SRC-01D:** Authority, owner, revision, retrieval, permission and provenance.
- **SRC-01E:** Normalized digest/version, freshness and source drift.
- **SRC-01F:** Missing, inaccessible, incomplete, restricted, stale, conflicted and excluded gaps.

## ENG-02 — Engineering Foundation

- **ENG-02A:** Exact repository identity, branch/ref, commit SHA, tree and permissions.
- **ENG-02B:** Code/module/service/worker/artifact anatomy, APIs, schemas, dependencies and migrations.
- **ENG-02C:** CI triggers, permissions, pinned actions, exact-SHA jobs/steps, logs and artifacts.
- **ENG-02D:** Secrets, trust boundaries, licenses, provenance, SBOM and supply-chain risks.
- **ENG-02E:** Accepted stack/build/test readiness, fixtures and missing oracles.
- **ENG-02F:** Least privilege, CODEOWNERS, branch and required-check recommendations only.

## CTR-03 — Integration Contract

- **CTR-03A:** Event Envelope: provider identity, signature state, payload digest, correlation and deduplication.
- **CTR-03B:** Source Manifest: stable identity, authority, revision, digest, permission and pagination.
- **CTR-03C:** Task Contract: Action ID, objective, target, baseline, allowlist, dependencies, oracle and rollback.
- **CTR-03D:** Authorization binding: exact target/operation/base/head/scope/evidence/expiry/nonce/authority.
- **CTR-03E:** Execution/inventory receipts: executor, timestamps, attempts, SHAs, CI/review, errors, recovery and read-back.
- **CTR-03F:** Idempotency, deduplication, leases, fencing, concurrency, retry/dead-letter and state controls.

Reuse the canonical 27-field Execution Input Contract. Events are change signals, not execution permissions. Never create another Action Ledger.

## REQ-04 — Requirement & Task Intelligence

- **REQ-04A:** Intent extraction: problem, outcome, context, constraints, scope and exclusions.
- **REQ-04B:** Atomic requirements, source links, rationale, measurable acceptance and test oracles.
- **REQ-04C:** Component/service/data/API dependency and change-impact graph.
- **REQ-04D:** Task eligibility across authority, completeness, dependencies, rights, resources and recovery.
- **REQ-04E:** Prioritize impact, urgency, risk, reversibility, effort and dependency centrality.
- **REQ-04F:** Non-mutating work proposal using canonical records, never invented IDs.

## SYSDEV-05 — Software & Systems Development

- **SYSDEV-05A:** Software/system architecture and decomposition: context, bounded contexts, components, ownership, interfaces, NFRs and ADR alternatives.
- **SYSDEV-05B:** Code/repository/API/component engineering: modules, schemas, versioning, compatibility, refactoring and maintainability.
- **SYSDEV-05C:** Service/event/workflow engineering: services, workers, queues, state machines, delivery, idempotency, replay, leases and fencing.
- **SYSDEV-05D:** Data/storage/migration engineering: schemas, transactions, consistency, lineage, retention, backup/restore and recovery.
- **SYSDEV-05E:** Infrastructure/network/security: topology, ingress/egress, identity, authn/authz, trust zones and threat modeling.
- **SYSDEV-05F:** Reliability/performance/resources: SLI/SLO, load/capacity, budgets, fault injection, timeout/retry and observability.
- **SYSDEV-05G:** Lifecycle/release/recovery: build/test/release, upgrade/deprecation, rollback/forward recovery, runbooks and DR.

## FLO-06 — FLOSS Reuse Intelligence

- **FLO-06A:** Discover official candidates for a defined capability/workload.
- **FLO-06B:** Verify upstream owner/release, root/component/transitive licenses, provenance and advisories.
- **FLO-06C:** Compare API/data model/runtime/performance/resource/security/failure behavior.
- **FLO-06D:** Select REUSE_LIBRARY, ADAPTER, WORKER_SERVICE, OPTIONAL_PLUGIN, DATA_STANDARD, REFERENCE_ONLY, FORK, DEFER or REJECT.
- **FLO-06E:** Compare reuse/adapt/build lifecycle cost, integration risk, maintenance, lock-in and exit.
- **FLO-06F:** Prepare ADR, version pinning, migration, rollback, tests and approval gates.

## EXE-07 — Bounded Engineering Execution

- **EXE-07A:** Preflight, exact baseline, permissions, isolation and untrusted-input boundary.
- **EXE-07B:** Lock path/content scope digest, allowlist, exclusions and stop conditions.
- **EXE-07C:** Validate Action/target/operation/base/head/scope/evidence/expiry/nonce/authority.
- **EXE-07D:** Perform exact authorized branch/file/commit/PR or adapter operations only.
- **EXE-07E:** Preserve failure/rollback evidence; recover through authorized idempotent paths.
- **EXE-07F:** Block unauthorized merge/release/deploy/credential/permission/ruleset/autonomy escalation.

## VER-08 — Verification & Evidence Assurance

- **VER-08A:** Testable criteria, domain oracle, workload, fixture and negative cases.
- **VER-08B:** Exact commit/package/schema/config/model version validation.
- **VER-08C:** Reproducibility manifest: environment, versions, commands, fixtures, inputs and outputs.
- **VER-08D:** Independent review separate from executor evidence.
- **VER-08E:** Provenance, digests, SBOM, license/security and assurance evidence.
- **VER-08F:** Read-back and closure with evidence plus authorized acceptance.

## SYN-09 — Knowledge Reconciliation

- **SYN-09A:** Notion/GitHub/external issuer/HSMART–HSO authority partition.
- **SYN-09B:** Map source IDs/revisions to paths, commits, PRs, CI, artifacts and receipts.
- **SYN-09C:** Freeze/classify source drift and conflicts; preserve history.
- **SYN-09D:** Evidence-backed status proposal; mutation requires authority.
- **SYN-09E:** Continuous Value Regeneration/value preservation of deferred/rejected/failed knowledge.
- **SYN-09F:** Read back both sides and compare IDs, digests, relations, status and coverage.

## AEDC-01 — Autonomous Engineering Decision Capability

- **AEDC-01A:** Intent Interpretation Engine.
- **AEDC-01B:** Scope & Authorization Resolver.
- **AEDC-01C:** Engineering Decision Engine.
- **AEDC-01D:** Consequence & Impact Analyzer.
- **AEDC-01E:** Execution Planning Engine.
- **AEDC-01F:** Failure Recovery Engine.
- **AEDC-01G:** Evidence & Verification Engine.
- **AEDC-01H:** Human Decision Escalation Interface.

AEDC is the in-task decision capability. It is not a master router, scheduler, ledger, identity provider or approval authority.

## MREP-07 — HSMART–HSO Merger Readiness Engineering Profile

- **MREP-07A:** Repository discovery and baseline.
- **MREP-07B:** Architecture and ownership reconciliation.
- **MREP-07C:** Capability overlap and canonical ownership.
- **MREP-07D:** Canonical API/event/action/approval/receipt contracts.
- **MREP-07E:** Source remediation and cross-repository integration.
- **MREP-07F:** Database/dependency migration, rollback and reapply.
- **MREP-07G:** Test, CI, security, provenance and evidence assembly.
- **MREP-07H:** Independent acceptance and residual-risk reconciliation.
- **MREP-07I:** GOV-01 merger decision package and controlled execution preparation.

MREP is a specialist profile that consumes AEDC. It does not authorize or force an HSMART–HSO merger.

## Legacy identifier and value-preservation crosswalk

| Previous package-local family | Canonical mapping | Preservation |
|---|---|---|
| SYS-00 — Sysdev Engineering | BSO-00 | Full source retained in `references/legacy-skill-sources/SYS-00-sysdev-engineering.md` |
| ARCH-01 — Architecture Reconciliation | SYSDEV-05A | Full source retained in `references/legacy-skill-sources/ARCH-01-architecture-reconciliation.md` |
| REPO-02 — Repository Engineering | SRC-01 + ENG-02 | Full source retained in `references/legacy-skill-sources/REPO-02-repository-engineering.md` |
| CTR-03 — Contract Engineering (legacy package) | CTR-03 | Full source retained in `references/legacy-skill-sources/CTR-03-contract-engineering.md`; semantics reconciled with canonical CTR-03 |
| XRE-04 — Cross-Repository Engineering | REQ-04C + EXE-07 | Full source retained in `references/legacy-skill-sources/XRE-04-cross-repository-engineering.md` |
| MIG-05 — Migration Engineering | SYSDEV-05D + SYSDEV-05G | Full source retained in `references/legacy-skill-sources/MIG-05-migration-engineering.md` |
| VER-06 — Verification & Evidence Engineering | VER-08 | Full source retained in `references/legacy-skill-sources/VER-06-verification-evidence-engineering.md` |
| AEDC-01 | AEDC-01 | Retained as an active specialist skill |
| MREP-07 | MREP-07 | Retained as an active specialist profile |

Legacy skills are not silently discarded. Their original source text, IDs, and mapping are preserved. Only one active package manifest is exposed for the SYSDEV product line.
