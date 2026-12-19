# BIM-SALABIM Sysdev

Specialist software and systems development product-line skill package. Version 0.1.0.

## Purpose
Sysdev provides software/system engineering intelligence for architecture, repository analysis, APIs/contracts, implementation planning, cross-repository changes, migration, build/test, security, reliability, and verification.

This package is a modular skills/workflow layer. It is not a running IDE, execution sandbox, build farm, deployment platform, global orchestrator, canonical Action Ledger, Capability Registry, or approval authority.

## Core decision capability
- autonomous-engineering-decision: interprets instructions, resolves Instruction-Bound Approval (IBA), evaluates technical consequences, plans bounded execution, handles recoverable failures, and escalates only material decisions. It is not a master orchestrator or approval authority.

## Skills
- sysdev-engineering: product-domain entry/router within Sysdev, not an ecosystem master orchestrator.
- architecture-reconciliation: boundaries, ownership, architecture comparison, ADR support.
- repository-engineering: exact repository identity, source anatomy, dependency, CI, security forensics.
- contract-engineering: API, event, Action, Approval, Receipt, and compatibility contracts.
- cross-repository-engineering: bounded multi-repository implementation and reproduction.
- migration-engineering: data/schema/dependency migration, rollback, reapply.
- verification-evidence-engineering: exact-SHA validation, test oracles, security/provenance, independent review.
- merger-readiness-engineering: HSMART–HSO MREP specialist profile that consumes AEDC rather than duplicating its decision/approval/recovery logic.

## AEDC and MREP boundary
AEDC is the shared core engineering decision capability. MREP is a specialist profile that supplies HSMART–HSO merger requirements and gates while consuming AEDC. Neither creates a master orchestrator or canonical global ledger.

## MREP boundary
MREP is a specialist engineering profile, not a master orchestrator. HSMART and HSO retain their own identities and owners until a separately authorized merger.

## Governance
Explicit GOV-01-holder instructions authorize work specifically included in their scope. Routine deterministic subtasks do not trigger repeated approval requests. Material decision branches, scope expansion, and operations not expressly included must be escalated. Work binds to Action ID, exact repository/operation, SHAs, scope digest, evidence, expiry, nonce, and audit record.

## Source of truth
Notion remains authority for requirements, work items, decisions, and approvals. GitHub remains implementation/revision authority. HSO remains owner of canonical global orchestration records. This plugin does not write to HSMART/HSO unless expressly directed and within exact scope.

## Maturity
Presence in this repository means the skill package is version-controlled. It does not mean the Sysdev application, runtime adapters, code execution, cross-repository execution, or merger engineering capability is active or independently verified.
