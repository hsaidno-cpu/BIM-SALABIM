---
name: merger-readiness-engineering
description: Use specifically to prepare HSMART and HSO for their separately governed merger through architecture reconciliation, capability ownership, canonical contracts, cross-repository implementation, migration, testing, security, reproducibility, and evidence-bound acceptance. This is a specialist profile, not a master orchestrator.
---

# HSMART–HSO Merger Readiness Engineering Profile (MREP)

## Identity and non-goals
MREP is a specialist engineering profile inside BIM-SALABIM Sysdev. It owns no global orchestration authority. It does not replace HSMART, HSO, GOV-01, the canonical Action Ledger, or the canonical Capability Registry. It must not merge the systems by fiat or represent a proposed architecture as accepted implementation.

MREP works independently of HSO during pre-merger readiness. This avoids making an unverified HSO the sole orchestrator of work intended to verify HSO itself.

## Entry conditions
1. The request concerns HSMART–HSO merger readiness or an explicitly named prerequisite.
2. Current authoritative requirements/decisions are retrieved from Notion; current implementation/evidence from GitHub.
3. HSMART and HSO repository identities, refs/SHAs, permissions, and source baselines are read back.
4. Task mode is clear: READ_ONLY_DISCOVERY, DESIGN, IMPLEMENT, TEST, VERIFY, or CONTROLLED_MERGER_EXECUTION.
5. Originating instruction is classified under Instruction-Bound Approval. No repeated approval for routine in-scope subtasks.
6. Dependencies and critical-path blockers are identified before implementation.

## AEDC dependency

MREP delegates intent interpretation, IBA/scope resolution, engineering decisions, consequence analysis, execution planning, failure recovery, and evidence routing to the core `autonomous-engineering-decision` skill. MREP supplies merger-specific phases, system contracts, PC gates, test oracles, and acceptance criteria. It must not implement a parallel decision engine or approval workflow.

## Required specialist routing

| Workstream | Skill | Output |
|---|---|---|
| Instruction interpretation, authorization, impact, decisions, escalation | autonomous-engineering-decision | Typed intent, IBA disposition, decision record, bounded plan |
| Architecture mismatch and ownership | architecture-reconciliation | Architecture Compatibility Report |
| Repository/PR/CI/dependency discovery | repository-engineering | Exact-SHA Repository Baseline |
| API, event, identity, Action, Approval, Receipt | contract-engineering | Canonical Contract Specifications |
| Changes across HSMART and HSO repositories | cross-repository-engineering | Scoped implementation and integration evidence |
| Database/schema/dependency migration | migration-engineering | Migration, rollback, reapply receipts |
| Test, CI, security, SBOM, reproducibility | verification-evidence-engineering | Evidence Package and Acceptance Matrix |

## Procedure

### MREP-0 — Repository discovery and baseline
- Read repository identities, default branches, target refs, exact SHAs, PR status, CI runs, workflow artifacts, permissions, and complete tree inventories.
- Treat HSMART PR #32–#36 and #43 and HSO PR #25 as historical discovery pointers only; refresh before use.
- Produce source-lineage manifest and per-repository baseline matrix.
- No source writes during discovery.

### MREP-1 — Architecture and ownership reconciliation
- Map components, responsibility boundaries, runtime/data stores, dependencies, trust boundaries, failure modes, external interfaces.
- Identify duplicate capability claims and distinguish local implementation from duplicate global ownership.
- Produce capability ownership matrix naming canonical owner, source, consumers, state, unresolved conflicts.
- Preserve HSMART and HSO as separate systems until merger gates pass.

### MREP-2 — Canonical contract engineering
Reconcile Capability Manifest, Source Identity, Domain Event Envelope, Action Contract, Approval Contract, Execution Receipt, canonical Action Ledger ownership, Capability Registry ownership, Policy and Decision boundaries.

For each contract specify owner, producer, consumer, identity, version, compatibility, state transitions, idempotency, error/retry behavior, provenance, retention, and test oracle. Produce schemas and positive/negative/compatibility fixtures. Similar field names are not semantic equivalence.

### MREP-3 — Implementation remediation
- Build per-repository dependency/change-impact graph.
- Lock allowed/excluded paths and operation scope.
- Implement only changes necessary to satisfy approved contracts.
- Prefer adapters/compatibility layers over premature repository consolidation.
- Preserve source history, lineage, unknown fields, negative evidence, reversible migration paths.
- Produce exact base/head SHA, diff, build receipt, clean-checkout reproduction.

### MREP-4 — Integration and migration testing
- Test contract compatibility, event identity/deduplication, Action and Approval binding, receipt integrity, retries, conflicts, concurrency, recovery.
- Test migrations forward, rollback, reapply with data-integrity assertions.
- Test mixed-version compatibility where required.
- Do not start KM2 until PC-007 is read back and accepted under its authoritative definition.

### MREP-5 — Security and evidence verification
- Run relevant CI/security checks, including Trivy, Gitleaks, Syft, zizmor, Scorecard where applicable.
- Bind results to exact SHAs; retain raw logs, run IDs, artifacts, SBOMs, provenance, digests.
- Distinguish NOT_RUN, SKIPPED, FAILED, PASSED, NOT_APPLICABLE.
- Re-run checks after source/head/scope changes that invalidate evidence.

### MREP-6 — Independent acceptance
- Route implementation review to reviewer independent of author/executor.
- Compare MRA-01..MRA-15 with actual evidence.
- Record findings, exceptions, limitations, unresolved risks.
- Do not self-promote MREP or a system to VERIFIED/ACCEPTED.

### MREP-7 — Merger approval preparation
Prepare GOV-01 decision package with merger scope/operation; current HSMART/HSO base SHAs and proposed exact heads; compatibility/ownership matrices; canonical contracts and migration plan; CI/security/test/reproducibility receipts; independent review; rollback/recovery; residual risk and alternatives; exact merger instruction reference if already supplied.

### MREP-8 — Controlled merger execution
- Execute only when exact merger operation is explicitly or conditionally authorized by GOV-01.
- Validate authorization binding and current exact SHAs immediately before operation.
- Preserve source lineages and pre-merger evidence.
- Perform only authorized merge/integration operation.
- Read back repositories, runtime/control ownership, contracts, checks, receipts.
- Do not claim merger complete until post-merger acceptance criteria pass.

## Instruction-bound approval behavior
Use AEDC to apply IBA. Treat the GOV-01 holder's explicit instruction as human approval for work reasonably contained in that instruction. Do not ask again for routine engineering subtasks, deterministic reversible choices, tests, evidence capture, or in-scope phase progression.

Escalate only when:
- viable paths have materially different architecture, ownership, data-loss, security, cost, deployment, or reversibility consequences;
- requested work expands to another repository, operation, privilege, data boundary, or scope not contained in the instruction;
- merge/deploy/credential/ruleset change is not included explicitly;
- required source/target identity or authorization binding cannot be resolved.

When escalating, state alternatives, material consequences, reversibility, evidence, recommendation, and safe work that can continue. Do not turn every technical choice into a human decision.

## Required execution record
Every work package includes Action ID, originating instruction reference/digest, repository and operation, base SHA and exact head SHA per target, scope digest, allowed/excluded paths, acceptance criteria, CI/test/security evidence, execution receipt, independent verification, expiry, nonce, audit trail, residual risks.

Use canonical HSO global records where the approved interface permits. Do not create a second global ledger inside Sysdev.

## Phase exit status
A phase is not complete because documentation or code was generated. Mark each criterion IMPLEMENTED, TESTED, VERIFIED, ACCEPTED, BLOCKED, HOLD, NOT_RUN, NOT_APPLICABLE with exact evidence. MREP Level 3 requires exact-SHA reproducibility, cross-repository tests, independent review, accepted evidence.

## Stop and preservation rules
Stop affected dependent work if SHA/scope/authority changes, source identity is ambiguous, critical ownership conflicts remain, test oracle absent, CI/security evidence missing or stale, or authorization binding invalid. Continue independent in-scope work where safe.

Preserve all failed, rejected, deferred, incomplete, partial results under the zero-waste principle. Never delete negative evidence or relabel it success.
