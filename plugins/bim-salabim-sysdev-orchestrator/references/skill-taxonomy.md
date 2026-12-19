# BIM-SALABIM SYSDEV Skill Taxonomy

**Version:** 0.1.0 · **10 Skills / 60 Subskills** · package-local routing IDs only.

Sysdev owns SWE + SYS. AIE is cross-cutting, ECO is controlled interoperability, and Archi remains a separate AEC product line.

## Skill inventory

| Skill | Responsibility | Subskill family | Count |
|---|---|---|---:|
| BSO-00 | Sysdev Master Orchestrator | BSO-01–05 | 5 |
| SRC-01 | Source Intelligence / AUT-01 | SRC-01A–F | 6 |
| ENG-02 | Engineering Foundation / AUT-02 | ENG-02A–F | 6 |
| CTR-03 | Integration Contract / AUT-03 | CTR-03A–F | 6 |
| REQ-04 | Requirement & Task Intelligence | REQ-04A–F | 6 |
| SYSDEV-05 | Software & Systems Development | SYSDEV-05A–G | 7 |
| FLO-06 | FLOSS Reuse Intelligence | FLO-06A–F | 6 |
| EXE-07 | Bounded Engineering Execution | EXE-07A–F | 6 |
| VER-08 | Verification & Evidence Assurance | VER-08A–F | 6 |
| SYN-09 | Knowledge Reconciliation | SYN-09A–F | 6 |

## BSO-00 — Master Orchestrator

- **BSO-01:** Intent/domain routing across SWE, SYS, AIE and ECO without collapsing correctness models.
- **BSO-02:** Resolve current Notion authority and exact GitHub state before status claims.
- **BSO-03:** Plan dependencies, G0–G9 gates, invalidation edges and blockers.
- **BSO-04:** Compose minimum required skills and explicit input/output handoffs.
- **BSO-05:** Classify observed, declared, approved, proposed, inferred, unknown, implemented, tested, verified and accepted claims.

## SRC-01 — Source Intelligence

- **SRC-01A:** Recursive Notion/GitHub source traversal, preserving IDs and relation edges.
- **SRC-01B:** Pagination proof: page size, cursors, counts, has_more and end-of-scan receipt.
- **SRC-01C:** Inventory attachments, folders, files, comments, discussions and embedded data sources.
- **SRC-01D:** Authority/provenance, stable identity, owner, revision, retrieval, permissions and lineage.
- **SRC-01E:** Normalized digest, algorithm/version, source freshness and stale-plan detection.
- **SRC-01F:** Explicit missing, inaccessible, incomplete, restricted, stale, conflicted and out-of-scope gaps.

## ENG-02 — Engineering Foundation

- **ENG-02A:** Exact repository identity, branch/ref, commit SHA, tree and permissions.
- **ENG-02B:** Code/module/service/worker/artifact anatomy, APIs, schemas, dependencies, migrations and tests.
- **ENG-02C:** CI triggers, permissions, pinned actions, exact-SHA jobs/steps, logs and artifacts.
- **ENG-02D:** Secrets, threat boundaries, dependency license/provenance, SBOM and supply-chain baseline.
- **ENG-02E:** Accepted stack/build/test readiness, fixtures and missing acceptance oracles.
- **ENG-02F:** Least-privilege, CODEOWNERS, branch-protection and required-check recommendations only.

## CTR-03 — Integration Contract

- **CTR-03A:** Event Envelope: provider identity, signature state, payload digest, correlation and deduplication.
- **CTR-03B:** Source Manifest: stable ID, authority, revision, digest, permission, pagination and completeness.
- **CTR-03C:** Task Contract: Action ID, objective, target, baseline, allowlist, dependencies, oracle, risk, rollback and expiry.
- **CTR-03D:** Authorization Envelope: exact target/operation/base/head/scope/evidence/expiry/nonce/authority.
- **CTR-03E:** Execution/inventory receipts: executor, timestamps, attempts, SHAs, CI/review refs, errors, recovery and read-back.
- **CTR-03F:** Idempotency, deduplication, leases, fencing, concurrency, retry/dead-letter and state controls.

## REQ-04 — Requirement & Task Intelligence

- **REQ-04A:** Intent extraction: problem, outcome, context, constraints, scope and exclusions.
- **REQ-04B:** Atomic requirements, source links, rationale, measurable acceptance and test oracles.
- **REQ-04C:** Component/service/data/API dependency and change-impact graph.
- **REQ-04D:** Task eligibility across authority, completeness, dependencies, rights, resources and recovery.
- **REQ-04E:** Priority by impact, urgency, risk, reversibility, effort and dependency centrality.
- **REQ-04F:** Non-mutating work proposal using canonical records, never invented IDs.

## SYSDEV-05 — Software & Systems Development

- **SYSDEV-05A:** Software/system architecture and decomposition: context, bounded contexts, components, ownership, interfaces, NFRs, ADR alternatives.
- **SYSDEV-05B:** Code/repository/API/component engineering: modules, schemas, versioning, compatibility, refactoring, testability and maintainability.
- **SYSDEV-05C:** Service/event/workflow engineering: services, workers, queues, state machines, delivery semantics, idempotency, replay, leases and fencing.
- **SYSDEV-05D:** Data/storage/migration engineering: schemas, transactions, consistency, lineage, retention, backup/restore and recovery.
- **SYSDEV-05E:** Infrastructure/network/security engineering: topology, ingress/egress, identity, authn/authz, trust zones, least privilege and threat modeling.
- **SYSDEV-05F:** Reliability/performance/resource engineering: SLI/SLO, capacity/load, budgets, fault injection, timeout/retry, backpressure and observability.
- **SYSDEV-05G:** Lifecycle/release/recovery engineering: build/test/release, deployment preparation, upgrade/deprecation, rollback/forward recovery, runbooks and DR.

## FLO-06 — FLOSS Reuse Intelligence

- **FLO-06A:** Discover official candidates for a defined capability/workload.
- **FLO-06B:** Verify upstream owner/release, root/component/transitive license, provenance and advisories.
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
- **SYN-09D:** Evidence-backed status proposal; mutations need authority.
- **SYN-09E:** Continuous Value Regeneration/value preservation of deferred/rejected/failed knowledge.
- **SYN-09F:** Read back both sides and compare IDs, digests, relations, status and coverage.

## Mandatory composition

Inventory before completeness claims; requirements/dependencies before technology choice; distinct SWE/SYS/AIE/AEC/ECO oracles; exact authorization before execution; independent verification before acceptance; recipient-domain validation before cross-product knowledge promotion; preserve negative evidence; no second master orchestrator or Action Ledger.
