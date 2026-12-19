# Sysdev skill taxonomy

Version 0.1.0. Status: specialist skill-package definition; runtime capability activation is not established.

| Skill ID | Skill | Primary trigger | Main outputs |
|---|---|---|---|
| SYS-00 | Sysdev Engineering | Software/system engineering request routing within Sysdev | Scoped engineering plan and skill composition |
| AEDC-01 | Autonomous Engineering Decision Capability | Instruction interpretation, IBA scope resolution, consequence-based choices, execution planning and recovery | Typed intent, decision record, bounded execution plan, escalation and evidence receipt |
| ARCH-01 | Architecture Reconciliation | Architecture mismatch, system boundaries, ownership, ADRs, capability overlap | Compatibility Report, Ownership Matrix |
| REPO-02 | Repository Engineering | Repository discovery, code anatomy, dependency, CI, security, permissions | Exact-SHA repository baseline |
| CTR-03 | Contract Engineering | API, event, source identity, action, approval, receipt, schema compatibility | Canonical Contract Specifications |
| XRE-04 | Cross-Repository Engineering | Work across two or more code repositories | Change plan, implementation diff, reproducibility receipt |
| MIG-05 | Migration Engineering | Database/schema/dependency migration, rollback, reapply | Migration plan and receipts |
| VER-06 | Verification & Evidence Engineering | Test oracles, exact-SHA CI, reproducibility, SBOM/security, independent review | Evidence matrix and verification package |
| MREP-07 | HSMART–HSO Merger Readiness Engineering | Prepare HSMART and HSO for merger criteria | Merger readiness package and acceptance matrix |

## Subskills

### SYS-00 — Sysdev Engineering
- SYS-00A Intent and task-mode classification: explain, discover, analyze, design, implement, test, verify, operate.
- SYS-00B Requirement decomposition: outcomes, constraints, exclusions, measurable acceptance.
- SYS-00C Engineering routing: select the minimum relevant domain skills.
- SYS-00D Scope and dependency planning: target, allowed paths, affected components, prerequisites, risks, rollback.
- SYS-00E Result/status classification: proposed, implemented, tested, verified, accepted, active, blocked, not-run.

### AEDC-01 — Autonomous Engineering Decision Capability
- AEDC-01A Intent Interpretation Engine.
- AEDC-01B Scope & Authorization Resolver.
- AEDC-01C Engineering Decision Engine.
- AEDC-01D Consequence & Impact Analyzer.
- AEDC-01E Execution Planning Engine.
- AEDC-01F Failure Recovery Engine.
- AEDC-01G Evidence & Verification Engine.
- AEDC-01H Human Decision Escalation Interface.

### ARCH-01 — Architecture Reconciliation
- ARCH-01A System boundary and ownership discovery.
- ARCH-01B Architecture comparison and incompatibility classification.
- ARCH-01C Duplicate capability and canonical-owner analysis.
- ARCH-01D Dependency and interface impact analysis.
- ARCH-01E Alternatives, trade-offs, and ADR preparation.
- ARCH-01F Compatibility report and unresolved-decision register.

### REPO-02 — Repository Engineering
- REPO-02A Repository identity, branch, exact SHA, permission and timestamp baseline.
- REPO-02B Complete path/tree and artifact inventory.
- REPO-02C Source, build, dependency and test anatomy.
- REPO-02D CI/workflow execution and exact-head evidence.
- REPO-02E Security, secrets, license, provenance and SBOM baseline.
- REPO-02F Reproducibility and repository-readiness assessment.

### CTR-03 — Contract Engineering
- CTR-03A Stable source and capability identity.
- CTR-03B Domain Event Envelope and delivery/deduplication contract.
- CTR-03C Action and execution input contracts.
- CTR-03D Approval/authorization envelope and GOV-01 binding.
- CTR-03E Execution Receipt, verification and status semantics.
- CTR-03F Schema compatibility, versioning, positive/negative fixtures.

### XRE-04 — Cross-Repository Engineering
- XRE-04A Per-repository baseline and source lineage.
- XRE-04B Multi-repository dependency and change-impact graph.
- XRE-04C Exact scope/path allowlist and isolation.
- XRE-04D Bounded implementation and adapter integration.
- XRE-04E Cross-repository test and clean-checkout reproduction.
- XRE-04F Rollback, conflict handling, read-back and closure.

### MIG-05 — Migration Engineering
- MIG-05A Schema and data model comparison.
- MIG-05B Identity, constraint, index, and ownership reconciliation.
- MIG-05C Forward migration planning.
- MIG-05D Rollback and reapply design.
- MIG-05E Data preservation, idempotency, and migration fixtures.
- MIG-05F Migration receipts and residual-risk reporting.

### VER-06 — Verification & Evidence Engineering
- VER-06A Requirement-to-test oracle mapping.
- VER-06B Exact-SHA CI and check-run verification.
- VER-06C Clean-checkout reproducibility.
- VER-06D Security scanner execution and finding disposition.
- VER-06E SBOM, provenance, digest, and artifact read-back.
- VER-06F Independent review and status-promotion assessment.

### MREP-07 — Merger Readiness Profile
- MREP-07A Repository discovery and baseline.
- MREP-07B Architecture compatibility and ownership.
- MREP-07C Capability overlap and canonical ownership.
- MREP-07D Canonical API/event/action/approval/receipt contracts.
- MREP-07E Source-code remediation and cross-repository integration.
- MREP-07F Database and dependency migration, rollback, and reapply.
- MREP-07G Test, CI, security, provenance, and evidence assembly.
- MREP-07H Independent acceptance and residual-risk reconciliation.
- MREP-07I GOV-01 merger decision package and controlled execution preparation.

MREP-0 through MREP-8 are lifecycle phases in the MREP skill; they are not separate orchestration agents.
