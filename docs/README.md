# Documentation map

This directory contains the Git-backed engineering reference derived from the current Notion source set.

| Area | Purpose |
|---|---|
| [Governance](governance/source-of-truth.md) | Source ownership, traceability, approvals, synchronization |
| [Roadmap](roadmap/baseline.md) | P0-P7 phases, dependencies, stop gates |
| [WT-01 workflow](workflows/WT-01.md) | End-to-end project lifecycle |
| [Architecture](architecture/status-baseline.md) | Status and lineage of proposed architecture workstreams |
| [PBPI architecture and implementation contract](architecture/project-brief-planning-intelligence-v0.1.md) | PBPD, BPPE, schedule/resource/cost intelligence, BIM-IR and Planning-to-BIM reference prototype |
| [PBPI reference prototype](../prototypes/project-planning-intelligence/README.md) | Executable Python standard-library reference implementation and tests |
| [Assurance](assurance/9E.md) | 9E evidence baseline and evidence-depth limitations |
| [Source registry](source-registry/notion-source-registry.md) | Notion source pages, IDs, and inventory gaps |
| [Recursive inventory snapshot](source-registry/recursive-inventory-snapshot.md) | Reachable Notion graph, complete active database views, external locators, and P0 evidence disposition |
| [Delivery Register snapshot](source-registry/delivery-register-snapshot.md) | Read-only snapshot of 32 Notion work items and milestones |
| [Operational asset inventory](source-registry/operational-asset-inventory.md) | Additional Notion source pages, databases, and synchronization gaps |
| [Execution Input Contract](contracts/execution-input-contract.md) | 27 typed input-variable definitions, validation and sensitivity declarations |
| [Smart Automation Architecture & Execution Contract](automation/smart-automation-architecture-and-execution-contract-v0.1.md) | AUT-01 source inventory, AUT-02 GitHub foundation, AUT-03 integration and execution contracts |
| [Automation JSON Schema](contracts/automation/automation-contract.schema.json) | Machine-readable draft schemas for source manifest, event, task, authorization, receipt, and inventory run |
| [ARCHI Technology Stack ADR](adr/ADR-ARCHI-001-TECHNOLOGY-STACK-BENCHMARK-BASELINE.md) | Preferred Rust/shared-core, Slint desktop, React web, persistence and geometry benchmark baseline |
| [ARCHI Native BIM Domain Model](architecture/bim-domain-model-v0.1.md) | Native semantic model, identity, relationships, units, coordinates, geometry and IFC-loss boundaries |
| [Native BIM Domain Contracts](contracts/bim-domain/README.md) | Machine-readable project-model schema and semantic validation tests |
| [UMMA geometry architecture](architecture/universal-modeling-mode-architecture-v0.1.md) | Nine-mode modeling architecture, precision, provider contracts, adaptive selection and future mode adoption |
| [UMMA machine-readable geometry contracts](contracts/geometry/README.md) | Mode/provider manifests, provider candidate assessment, registry/resolver reference prototype and tests |
| [UMMA FLOSS provider evaluation](research/umma-floss-provider-evaluation-v0.1.md) | Preliminary FLOSS licence, precision, scope and adoption assessment for geometry providers |
| [UMMA geometry runtime reference prototype](../prototypes/geometry-mode-runtime/README.md) | Registry, fail-closed resolver and BIM identity/representation lineage reference implementation |
| [Architecture Intelligence assessor](contracts/architecture-intelligence/README.md) | Executable graph assessment, source evidence verification, bounded change-impact analysis and ownership/domain-oracle checks |
| [Architecture Intelligence capability lifecycle](architecture/architecture-intelligence-lifecycle.v0.1.0.json) | Stage-I TESTED / TEST_VERIFIED lifecycle state, isolated validation scope and explicit unaccepted boundaries |
| [Canonical SYSDEV Package Architecture](orchestrator/sysdev-plugin-architecture.md) | Canonical SYSDEV package and identity migration |
| [SYSDEV Package Identity ADR](adr/ADR-SYSDEV-001-CANONICAL-PACKAGE-IDENTITY.md) | Decision, compatibility, release path and legacy package disposition |
| [Adaptive Cross-Synch ARCHI ↔ SYSDEV](architecture/adaptive-cross-synch-archi-sysdev.md) | Reciprocal pattern transfers, shared learning contract and recipient-domain validation |
| [Project Brief & Planning Intelligence](architecture/project-brief-planning-intelligence.md) | PBPD, BPPE, schedule/resource/cost intelligence |
| [Project Planning contracts](contracts/project-planning/README.md) | Project/planning/BIM schemas and deterministic kernels |
| [Collective Intelligence contracts](contracts/collective-intelligence/) | Draft engineering-experience and cross-domain-transfer JSON Schemas, with positive and negative contract tests |

## Document authority

These are traceable engineering snapshots and do not silently supersede Notion source documents. Changes to source revision or decisions require explicit reconciliation and Git history.
