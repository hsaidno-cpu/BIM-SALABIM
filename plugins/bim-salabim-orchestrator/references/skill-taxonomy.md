# Skill taxonomy and subskill map

Version: 0.1.0. Status: plugin package design; not a BIM-SALABIM runtime implementation.

The plugin contains one master orchestrator and nine domain skills. The codes below are plugin-local routing identifiers. They do not create Notion work items, replace program IDs, or claim existing runtime agents.

| Skill ID | Skill | Primary trigger | Depends on |
|---|---|---|---|
| BSO-00 | BIM Master Orchestrator | Any cross-domain BIM-SALABIM request, multi-step task, routing, status assessment, or work handoff | Current source context; selects smallest domain set |
| SRC-01 | Source Intelligence / AUT-01 | Notion or repository source inventory, pagination, lineage, attachment/reference coverage, source drift | BSO-00; read access |
| ENG-02 | Engineering Foundation / AUT-02 | GitHub baseline, repository anatomy, CI/workflow/security/license readiness | BSO-00; SRC-01 where source lineage matters |
| CTR-03 | Integration Contract / AUT-03 | Event/task/auth/receipt schemas, authorization binding, idempotency, retry, concurrency, status gates | SRC-01 + ENG-02 |
| REQ-04 | Requirement & Task Intelligence | Convert intent and product knowledge into requirements, dependencies, task candidates, readiness and prioritization | SRC-01; CTR-03 for execution-bound tasks |
| BIM-05 | BIM Lifecycle & AIIL | WT-01 domain workflows, multimodal interaction, BIM-IR, AI capability routing, engineering boundaries | REQ-04; authoritative domain sources |
| FLO-06 | FLOSS Reuse Intelligence | Candidate repository/library/engine research, license/provenance, integration mode, reuse-vs-build decisions | SRC-01; ENG-02; REQ-04 |
| EXE-07 | Bounded Engineering Execution | Prepare or perform explicitly authorized changes in the exact repository/scope | CTR-03 + ENG-02 + REQ-04 + valid approval |
| VER-08 | Verification & Evidence Assurance | Test design, exact-SHA CI/evidence verification, independent review, acceptance evidence | ENG-02 + CTR-03; designated reviewer when required |
| SYN-09 | Knowledge Reconciliation | Reconcile Notion authority and GitHub implementation/evidence without losing history | SRC-01 + ENG-02 + VER-08 |

## Subskills

### BSO-00 — BIM Master Orchestrator
- BSO-01 Intent and domain router: classify request as discover, explain, inventory, research, decide, design, implement, test, verify, reconcile, or operate.
- BSO-02 Source-context resolver: retrieve the current Notion authority and exact GitHub state before making project-state claims.
- BSO-03 Dependency/gate planner: model prerequisites and G0–G9 conditions; identify blockers and critical path.
- BSO-04 Skill composition and handoff: invoke only the minimum domain skills, in dependency order, with explicit input/output contracts.
- BSO-05 Claim/status classifier: separate observed, source-declared, proposed, inferred, unknown, implemented, tested, verified, and accepted states.

### SRC-01 — Source Intelligence / AUT-01
- SRC-01A Recursive source traversal: pages, child pages, databases, data sources, views, records, linked records, and internal references.
- SRC-01B Pagination proof: page size, cursors, counts, `has_more`, continuation, and end-of-scan receipts.
- SRC-01C File and discussion inventory: attachment/file references, folders, comments, discussions, embedded databases, and permission limitations.
- SRC-01D Authority and provenance classification: CANONICAL, SNAPSHOT, REFERENCE, UNKNOWN; source identity, revision, retrieval time, and lineage.
- SRC-01E Digest and change detection: normalized content digest, digest algorithm/version, source freshness, and stale-plan detection.
- SRC-01F Coverage and gap accounting: explicit missing, inaccessible, incomplete, restricted, stale, conflicted, and out-of-scope findings.

### ENG-02 — Engineering Foundation / AUT-02
- ENG-02A Exact repository baseline: repository identity, default branch, current commit SHA, refs, tree, and permissions.
- ENG-02B Artifact anatomy: tracked paths, manifests, contracts, schemas, docs, dependencies, test assets, generated files, and ownership clues.
- ENG-02C CI/workflow forensics: triggers, permissions, action pinning, run/job/step outcomes, checkout/build/test evidence, and actual coverage.
- ENG-02D Security and supply-chain baseline: secret exposure, license declarations, dependency provenance, SBOM needs, and trust boundaries.
- ENG-02E Build/test readiness: establish what can be validated today and identify missing product stack, build system, and test oracle.
- ENG-02F Repository control recommendations: least privilege, branch protections, CODEOWNERS and required checks; recommendations only unless separately authorized.

### CTR-03 — Integration Contract / AUT-03
- CTR-03A Event Envelope: provider event identity, signature state, payload digest, correlation, retrieval and deduplication state.
- CTR-03B Source Manifest: stable source identity, authority, revision, digest, permissions, pagination and completeness.
- CTR-03C Task Contract: Action ID, objective, source set, task mode, target, exact baseline, allowed/excluded paths, dependencies, acceptance, test oracle, risk, rollback, budget and expiry.
- CTR-03D Authorization Envelope: approval authority/status, target operation, base SHA, exact expected head SHA, scope digest, CI evidence disposition/digest, expiry and single-use nonce.
- CTR-03E Execution and Inventory Receipts: tool/runtime identity, operation, timestamps, attempts, exact SHAs, CI/review references, errors, rollback and read-back.
- CTR-03F Reliability and state controls: idempotency, deduplication, leases, fencing, concurrency, retry/dead-letter and status mapping.

### REQ-04 — Requirement & Task Intelligence
- REQ-04A Intent extraction: desired outcome, user/problem, context, constraints, scope and exclusions.
- REQ-04B Requirement decomposition: atomic requirements, stable source links, acceptance criteria and test oracles.
- REQ-04C Dependency and impact graph: prerequisites, affected artifacts, downstream invalidation and change propagation.
- REQ-04D Task eligibility: readiness, ownership/authority, source confidence, dependencies, implementation feasibility and operational cost.
- REQ-04E Priority and next-action selection: impact, urgency, risk, reversibility, effort, and critical-path value; explain scoring rather than fabricate precision.
- REQ-04F Non-mutating work proposal: propose task decomposition and status transitions; do not mutate Notion or infer approval.

### BIM-05 — BIM Lifecycle & AIIL
- BIM-05A WT-01 lifecycle mapping: S00–S13, stage inputs/outputs, revision identity, evidence, and lifecycle dependencies.
- BIM-05B Multimodal evidence intake: prompt, sketch, image, PDF, drawing, photo and voice interpretation; uncertainty and provenance retention.
- BIM-05C Intent/requirement compiler: translate natural-language and visual evidence into typed, reviewable project intent.
- BIM-05D BIM-IR reasoning: proposed intermediate representation, unresolved questions, assumptions, alternatives, affected object IDs and change sets.
- BIM-05E Capability/model routing: choose capability by task, policy, data boundary, resource budget and evidence; remain model/provider neutral.
- BIM-05F Preview/approval/validation boundary: separate proposal, preview, approval, deterministic computation, validation and acceptance states.
- BIM-05G Professional engineering boundary: distinguish AI observations from verified geometry, structural/MEP calculations, code compliance and qualified review.

### FLO-06 — FLOSS Reuse Intelligence
- FLO-06A Discovery: identify candidates by required capability and authoritative repository/documentation.
- FLO-06B Provenance and license: verify owner, release, license, dependencies, maintenance, security advisories and redistribution conditions.
- FLO-06C Capability and architecture fit: compare API, data model, runtime, performance, resource profile, interoperability and failure behavior.
- FLO-06D Integration-mode selection: REUSE_LIBRARY, ADAPTER, WORKER_SERVICE, OPTIONAL_PLUGIN, DATA_STANDARD, REFERENCE_ONLY, FORK, DEFER or REJECT.
- FLO-06E Reuse/adapt/build analysis: compare verified capability reuse against adaptation and greenfield cost/risk.
- FLO-06F Adoption decision package: evidence-backed ADR proposal, migration, rollback, upstream strategy and approval gates.

### EXE-07 — Bounded Engineering Execution
- EXE-07A Preflight and isolation: verify exact base, permissions, environment, clean workspace and untrusted-input boundaries.
- EXE-07B Scope lock: compute/change scope digest, allowed/excluded paths, dependencies and stop conditions.
- EXE-07C Approval validation: verify exact action/target/operation/base/head/scope/evidence/expiry/nonce binding.
- EXE-07D Bounded GitHub operations: authorized branch, file, commit or draft PR changes only within the approved scope.
- EXE-07E Failure and rollback: stop, preserve failure evidence, recover only through authorized and idempotent paths.
- EXE-07F Authority escalation boundary: never merge, release, deploy, alter secrets/permissions/rulesets, or increase autonomy from an unrelated approval.

### VER-08 — Verification & Evidence Assurance
- VER-08A Acceptance/test-oracle review: check criteria are observable, deterministic where possible, and defined before execution.
- VER-08B Exact-SHA validation: bind each result to the commit actually tested; stale or different SHA invalidates the result.
- VER-08C Reproducibility: environment, tool versions, commands, inputs, outputs and artifacts are recorded.
- VER-08D Independent review: distinguish executor checks from reviewer evidence and required domain/standards review.
- VER-08E Provenance/assurance: digests, SBOM, license/security evidence and source lineage where relevant.
- VER-08F Read-back/closure: verify artifact and receipt retrieval; close only with qualifying evidence and authorized acceptance.

### SYN-09 — Knowledge Reconciliation
- SYN-09A Authority partition: Notion product/roadmap/work-item authority; GitHub implementation/test/release evidence; external source issuer authority.
- SYN-09B Traceability mapping: map source IDs/revisions to repository paths, commits, PRs, CI, artifacts and receipts.
- SYN-09C Drift and conflict resolution: freeze snapshots, identify conflict class, preserve both histories, reconcile explicitly.
- SYN-09D Status/evidence reconciliation: propose only evidence-backed status transitions; perform mutations only when separately authorized.
- SYN-09E Continuous value preservation: preserve deferred/rejected/incomplete/superseded material and its lineage; transform or route it rather than silently discard it.
- SYN-09F Read-back audit: re-fetch the saved source and destination and compare IDs, digests, relationships and declared coverage.

## Mandatory composition rules

1. Source inventory precedes completeness claims.
2. AUT-02 baseline and AUT-03 contract depend on source authority and exact repository evidence.
3. Requirement/task qualification precedes execution planning.
4. Bounded execution requires a valid authorization envelope; verification and acceptance are separate.
5. Reconciliation is downstream of inspectable evidence, not a substitute for evidence.
6. AIIL reasoning must not become the project authority or compute scheduler.
7. No skill in this package acts as GOV-01, an independent human reviewer, or a certified BIM/engineering authority.
