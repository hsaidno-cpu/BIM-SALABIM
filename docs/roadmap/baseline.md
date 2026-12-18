# Engineering Roadmap Baseline: P0–P7

## 1. Authority and status

Source: [BIM-SALABIM Master Roadmap, Work Packages & Milestone Gates v0.1](https://app.notion.com/p/42c99868397f81d8bbe0d822aa749d8a).

Roadmap revision: **FBIM-RM-0.1.0-DRAFT**  
Approval: **SCOPE-SPECIFIC GOV-01 AUTHORIZATION RECORDED 2026-12-18 FOR PBPD/BPPE WORK PACKAGE; OVERALL ROADMAP DRAFT / NOT FROZEN**  
Schedule: **not committed**  
Delivery Register: **32 active records, all Backlog in the 2026-12-17 read-back**.

This file is a traceable snapshot of the proposed phase structure. GOV-01 explicitly authorized the PBPD/BPPE work-package scope on 2026-12-18; that authorization is recorded in Notion and does not freeze the entire roadmap. Product-wide P0 evidence gates and other phase work remain distinct. Dedicated PBPD/BPPE sub-work items are tracked in the Notion Delivery Register.

## 2. Phase map

| Phase | Objective | Major scope | Exit dependency |
| --- | --- | --- | --- |
| **P0 — Product discovery, baseline and architecture** | Convert product intent into evidence-backed requirements before stack commitment | P0.1 user/workflow discovery; P0.2 hardware baseline; P0.3 technology/source/license evaluation; P0.4 BIM data architecture; P0.5 standards source/rights research; P0.6 PRD, architecture, ADRs, risks, and acceptance plan | P0.1–P0.6 evidence and exact GOV-01 decision; milestone P0.M0 |
| **P1 — Lightweight application and local BIM foundation** | Prove native local application and deterministic BIM project core | App shell, local project container, stable IDs, object model, units, serialization, journal, transactions, migration, backup, restore, crash recovery | Accepted P0 architecture and license choices |
| **P2 — 2D-first drafting and selective 3D** | Deliver a useful modeling vertical slice while protecting low-spec performance | 2D canvas, parametric elements, constraints, on-demand geometry, selective 3D, views, drawings, instrumentation | P1 local BIM foundation |
| **P3 — OpenBIM interoperability** | Exchange BIM information without silent data loss | Declared IFC schemas, entity/property mapping, geometry tolerance, diagnostics, import/export, round-trip corpus, optional IDS/BCF | Accepted BIM data model and authoring baseline |
| **P4 — Offline reliability and optional synchronization** | Retain local sovereignty while adding safe collaboration | Local journal, event/revision identity, idempotency, recovery, delta transfer, conflict handling, optional backup/collaboration, interruption/replay tests | Local persistence and recovery foundation |
| **P5 — Universal Standards Intelligence Engine** | Make standards discovery, versioning, deterministic checks, and rights traceable | Issuer/source registry, jurisdiction/applicability, editions, rights, Standards Pack, declarative rules, provenance, tests, offline update/rollback | P0.5 source/rights baseline and accepted project/domain contracts |
| **P6 — Quantity, schedules and bounded engineering checks** | Generate model-derived quantities and schedules; add only bounded, testable calculations | Measurement rules, geometry-to-quantity, opening deductions, schedules, BOQ traceability, optional price sources, qualified professional review | Stable model and rule contracts plus ground-truth fixtures |
| **P7 — Product hardening, packaging and ecosystem integration** | Deliver a reproducible, secure, maintainable application with optional HSMART/HSO integration | Threat/security review, reproducible builds, signed artifacts, packaging, compatibility matrix, privacy, backup/support, optional HSMART/HSO adapters, independent acceptance | Prior phase acceptance and separately authorized release decisions |

## 3. P0 critical path

The P0 work is an evidence chain, not a paperwork formality.

1. **P0.1 — User/workflow discovery:** validate target users and priority workflows using actual observation and a real or safely anonymized project case.
2. **P0.2 — Hardware baseline:** nominate actual reference devices and freeze CPU/ISA, RAM, storage, GPU/iGPU, OS, driver, fixture, and measurement evidence.
3. **P0.3 — Technology/source/license evaluation:** compare candidates under equal conditions on the accepted device/fixture baseline; verify source, license, maintenance, dependencies, and integration cost.
4. **P0.4 — BIM domain/data contracts:** define stable identity, spatial hierarchy, elements, properties, relationships, units, coordinates, serialization, and versioning.
5. **P0.5 — Standards source and rights baseline:** identify official sources, jurisdiction, edition/status, applicability, and rights; separate source metadata from executable rules.
6. **P0.6 — PRD/architecture/ADR package:** reconcile evidence and alternatives; include BPPE, deterministic schedule/resource/cost intelligence, feasibility/scenario evaluation, typed Planning-to-BIM handoff and replanning contracts; define test plans, risks and professional review boundaries. The PBPD/BPPE work-package direction was authorized by GOV-01 on 2026-12-18; no duplicate approval is required for that same scope.
7. **P0.M0 — Product/architecture approval:** GOV-01 decides on the exact roadmap and architecture revision.

### Observed P0 state at bootstrap

- P0.1 has a discovery framework and a user-provided WT-01 workflow map; real project/user validation remains pending.
- WT01-CASE-001 has not received its minimum M0 source package: project brief/scope, dimensioned architectural drawing baseline, and BOQ/RAB or quantity takeoff.
- P0.2 has a capture template and benchmark protocol, but no accepted nominated reference device or benchmark receipt.
- P0.3 has preparatory candidate research; stack selection and equal-condition benchmarking remain open and dependent on P0.2.
- P0.4 and P0.5 do not yet have accepted domain or standards source/rights contracts.
- P0.6 and P0.M0 remain pending.

The PBPD/BPPE contract/reference-kernel increment is authorized as a bounded P0 work package. It does not authorize or imply production application implementation, physical database selection, BIM engine selection, or the full P1 application baseline. Other P1 product work remains gated by its existing prerequisites.

## 4. Stop conditions

Stop or return to the relevant evidence owner when:

- project source permissions, source provenance, or rights are unknown;
- hardware or benchmark conditions are not reproducible;
- architecture alternatives have not been compared where the decision materially affects the system;
- BIM identity, units, coordinate, or data ownership contracts are ambiguous;
- standards applicability or redistribution rights are unclear;
- a task's approval, scope, target SHA, or evidence has changed;
- a required test or acceptance oracle is unavailable.

Use UNKNOWN, NOT_RUN, NOT_MEASURED, BLOCKED, or NOT_APPLICABLE rather than fabricating values.

## 5. Milestone semantics

P0.M0 is the product/architecture baseline approval milestone. P1.M1 is the local BIM foundation offline acceptance milestone. A milestone becomes Accepted only after its stated evidence and authorized acceptance decision are recorded in Notion and linked to exact GitHub artifacts.

## 6. No artificial schedule

The Notion roadmap does not commit delivery dates or durations. This GitHub snapshot does not add estimated dates, velocity assumptions, or percentage-complete calculations.


## PBPD/BPPE implementation increment (scope-specific)

GOV-01 authorization: 2026-12-18, explicitly directed scope. Architecture and delivery contract: [Project Brief & Planning Intelligence System](https://app.notion.com/p/43a99868397f812096c3eeec1943cc47).

| Work package | Scope | Initial acceptance evidence |
| --- | --- | --- |
| PBPD-01 / P0.4.1 | Logical project-planning data model and provenance | Versioned JSON Schema contracts, meta-schema validation and negative tests; physical DB remains unselected |
| BPPE-01 / P0.4.2 | Brief-to-plan compiler contract, WT-01 mapping, WBS and dependency graph | Source-bound claims, unknown/contradiction handling and DAG validation fixtures |
| SRCI-01..03 / P0.4.3 | Schedule, resource-capacity and cost reference kernels | Deterministic CPM/resource/cost tests with explicit assumptions and limits |
| P2B-01 / P0.4.4 | Typed Planning-to-BIM work package and execution receipt | Exact revision/digest/idempotency binding and negative tests; actual BIM adapter remains unselected |

The initial repository increment is a provider-neutral contract/reference implementation, not a production PBPD service, fully automatic natural-language planner, production schedule/resource optimizer, market-price feed or BIM authoring integration.
