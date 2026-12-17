# BIM-SALABIM Delivery Register Snapshot

**Snapshot:** 2026-12-17  
**Canonical source:** [BIM-SALABIM Delivery & Milestone Register](https://app.notion.com/p/42c99868397f81dbb4e1d76f999ef10a)  
**Rows read:** 32; saved view reports `has_more=false`  
**Status counts:** Backlog=32

> This file is a historical, read-only snapshot. Notion remains the live source of truth. Do not update task status from GitHub branches or commits alone.

| ID | Work item | Type | Phase | Priority | Status | Owner | Gate | Depends on |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [P0.1 — Discover target users, constraints and priority workflows](https://app.notion.com/p/42c99868397f813889afe72021758edd) | Work Item | P0 | P0 | Backlog | PRE | G0 | None |
| 3 | [P0.3 — Audit candidate technologies, source provenance and licenses](https://app.notion.com/p/42c99868397f814bae7ceb34f5c3a0d7) | Work Item | P0 | P0 | Backlog | HSAR | G1 | P0.2 |
| 2 | [P0.2 — Define legacy and low-spec reference hardware matrix](https://app.notion.com/p/42c99868397f815b968eeb5f0bd1deb6) | Work Item | P0 | P0 | Backlog | Engineering Executor | G3 | P0.1 |
| 7 | [P0.M0 — Milestone: Product and architecture baseline approved](https://app.notion.com/p/42c99868397f817abe3ed7f7d7c04d09) | Milestone | P0 | P0 | Backlog | GOV-01 | G0 | P0.1 through P0.6 |
| 4 | [P0.4 — Define BIM domain model, object identity and unit contracts](https://app.notion.com/p/42c99868397f817e92a0f7747c02d9b2) | Work Item | P0 | P0 | Backlog | Engineering Executor | G1 | P0.1, P0.3 |
| 6 | [P0.6 — Produce PRD, system architecture and approval package](https://app.notion.com/p/42c99868397f8188adf9d97b78eb0e6e) | Work Item | P0 | P0 | Backlog | PRE | G0 | P0.1, P0.2, P0.3, P0.4, P0.5 |
| 5 | [P0.5 — Build standards authority, edition and rights register](https://app.notion.com/p/42c99868397f81f7ab93eb11b81aa897) | Work Item | P0 | P0 | Backlog | Standards Reviewer | G7 | P0.1 |
| 8 | [P1.1 — Build lightweight desktop shell and environment diagnostics](https://app.notion.com/p/42c99868397f81188a50cf54d39057d5) | Work Item | P1 | P1 | Backlog | Engineering Executor | G2 | P0.M0 |
| 10 | [P1.3 — Implement backup, restore and crash recovery](https://app.notion.com/p/42c99868397f815f82bdf36a3d68ec17) | Work Item | P1 | P1 | Backlog | Engineering Executor | G2 | P1.2 |
| 9 | [P1.2 — Implement local BIM project database, IDs and transactions](https://app.notion.com/p/42c99868397f816f9789f98f1aab89b9) | Work Item | P1 | P1 | Backlog | Engineering Executor | G2 | P0.4, P1.1 |
| 11 | [P1.M1 — Milestone: Local BIM foundation passes offline acceptance](https://app.notion.com/p/42c99868397f8170b698f06440ee7fe6) | Milestone | P1 | P1 | Backlog | HSAR | G2 | P1.1, P1.2, P1.3 |
| 14 | [P2.3 — Implement on-demand geometry and adaptive 3D viewport](https://app.notion.com/p/42c99868397f8138b172dc30e4bd8968) | Work Item | P2 | P1 | Backlog | Engineering Executor | G3 | P2.2, P0.3 |
| 12 | [P2.1 — Implement 2D drafting canvas and navigation](https://app.notion.com/p/42c99868397f81a7a426d17c0a3cbd6e) | Work Item | P2 | P1 | Backlog | Engineering Executor | G4 | P1.M1 |
| 13 | [P2.2 — Implement basic parametric architectural elements](https://app.notion.com/p/42c99868397f81cdae8ad0f358080963) | Work Item | P2 | P1 | Backlog | Engineering Executor | G4 | P1.2, P2.1 |
| 15 | [P2.4 — Generate plan, elevation and section drawing views](https://app.notion.com/p/42c99868397f810f975fd7e93c72ee2f) | Work Item | P2 | P2 | Backlog | Engineering Executor | G4 | P2.1, P2.2, P2.3 |
| 16 | [P3.1 — Define IFC schema support and entity mapping](https://app.notion.com/p/42c99868397f810894cde832735e5636) | Work Item | P3 | P1 | Backlog | Engineering Executor | G5 | P0.4, P1.M1, P2.2 |
| 17 | [P3.2 — Implement IFC import/export and round-trip verification](https://app.notion.com/p/42c99868397f81bf9871c88504f0dd2e) | Work Item | P3 | P1 | Backlog | Engineering Executor | G5 | P3.1, P2.3 |
| 18 | [P3.3 — Add IDS requirements and BCF issue exchange (scope-gated)](https://app.notion.com/p/42c99868397f8166aa7cc658c778d9d6) | Work Item | P3 | P2 | Backlog | Engineering Executor | G5 | P3.1, P3.2 |
| 19 | [P4.1 — Design local revision journal and sync event contract](https://app.notion.com/p/42c99868397f8100a194da8368c4a944) | Work Item | P4 | P1 | Backlog | Engineering Executor | G6 | P1.2, P1.3 |
| 21 | [P4.3 — Run offline sync, interruption and recovery adversarial suite](https://app.notion.com/p/42c99868397f8147a241cbfe3b08efdf) | Work Item | P4 | P1 | Backlog | HSAR | G6 | P4.1, P4.2 |
| 20 | [P4.2 — Implement conflict detection and reconciliation](https://app.notion.com/p/42c99868397f81eb80ece856b83361b8) | Work Item | P4 | P1 | Backlog | Engineering Executor | G6 | P4.1 |
| 23 | [P5.2 — Define constrained deterministic Standards Rule Engine](https://app.notion.com/p/42c99868397f8121ae0fc9c2f973e15b) | Work Item | P5 | P1 | Backlog | Engineering Executor | G7 | P5.1, P1.2 |
| 22 | [P5.1 — Implement standards registry and rights-aware metadata model](https://app.notion.com/p/42c99868397f813d9802ddd39d5bb79d) | Work Item | P5 | P1 | Backlog | Standards Reviewer | G7 | P0.5, P1.2 |
| 24 | [P5.3 — Build Standards Pack verification, offline install and update workflow](https://app.notion.com/p/42c99868397f81cca69acc81b66aa6b4) | Work Item | P5 | P1 | Backlog | HSAR | G7 | P5.1, P5.2 |
| 25 | [P6.1 — Define quantity conventions and ground-truth fixtures](https://app.notion.com/p/42c99868397f8164bda8d5bb91c78201) | Work Item | P6 | P1 | Backlog | Domain Engineer | G8 | P2.2, P2.3, P5.1 |
| 26 | [P6.2 — Implement model-derived quantity takeoff and BOQ export](https://app.notion.com/p/42c99868397f81a68245cdefa55e2ba8) | Work Item | P6 | P2 | Backlog | Engineering Executor | G8 | P6.1, P2.2, P2.3 |
| 27 | [P6.3 — Define bounded engineering checks and professional review boundary](https://app.notion.com/p/42c99868397f81f8a42ff18011cc57ed) | Work Item | P6 | P2 | Backlog | Domain Engineer | G8 | P5.2, P5.3, P6.1 |
| 29 | [P7.2 — Build reproducible packaging and hardware compatibility matrix](https://app.notion.com/p/42c99868397f81988a7ee905169d38e6) | Work Item | P7 | P1 | Backlog | Engineering Executor | G9 | P1.1, P2.3, P7.1 |
| 31 | [P7.4 — Independent acceptance, release readiness and closure pack](https://app.notion.com/p/42c99868397f81da816dcad569bea6ba) | Work Item | P7 | P1 | Backlog | GOV-01 | G9 | P7.1, P7.2, P7.3 and all required phase milestones |
| 28 | [P7.1 — Complete threat model, dependency audit and license compliance](https://app.notion.com/p/42c99868397f81fda9ceda5a29a28777) | Work Item | P7 | P1 | Backlog | HSAR | G9 | P0.3, P1.1, P1.2 |
| 30 | [P7.3 — Implement optional HSMART/HSO integration adapters](https://app.notion.com/p/42c99868397f8109884cf63211cc3da3) | Work Item | P7 | P2 | Backlog | HSO | G9 | P4.1, P5.1, P7.1 |
| 32 | [X.1 — Verify PRE–RPEDS AFSA host adapter and roadmap persistence](https://app.notion.com/p/42c99868397f81f9b6a4d08d35442a98) | Work Item | Cross-cutting | P0 | Backlog | PRE | G0 | P0.M0 |

## Acceptance and evidence coverage

### P0.1 — Discover target users, constraints and priority workflows

- **Status:** Backlog; **PRE stage:** R0 Intake; **Workstream:** Product
- **Acceptance criteria:** User profiles, MVP workflows, non-goals and measurable workflow outcomes are documented and reviewed.
- **Evidence locator:** <mention url="https://app.notion.com/p/42c99868397f81f6bce6d24b1df4b513">11 — P0.1 User, Workflow & Constraint Discovery Workbook v0.1-draft</mention>
- **Blocker / decision:** DISCOVERY\_FRAMEWORK\_READY. Seven candidate segments and eight initial workflow hypotheses are documented. Product owner has now provided WT-01 as the primary end-to-end workflow direction (S00–S13): brainstorming/concept, simple-to-complex modeling, architecture, structural/civil, MEP, interior/exterior, federated coordination, construction drawings, model-linked BOQ/AHSP and dated regional unit prices, standards/QA, delivery, revision and handover. This is USER\_PROVIDED scope mapping, not customer validation. Actual project walkthrough, primary user segment, jurisdiction/authority, standards editions/rights, AHSP/price basis and hardware evidence remain pending. Preserve Status=Backlog.
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f813889afe72021758edd

### P0.3 — Audit candidate technologies, source provenance and licenses

- **Status:** Backlog; **PRE stage:** R1 Baseline; **Workstream:** Architecture
- **Acceptance criteria:** Candidate inventory contains exact repository/version/source, license evidence, dependency notes, maintenance state and open risks.
- **Evidence locator:** <mention url="https://app.notion.com/p/42c99868397f81309abbf69d61cb8c45">09 — P0.3 Technical Candidate & License Reconnaissance v0.1-draft</mention>
- **Blocker / decision:** PREPARATORY\_DESK\_RESEARCH\_CAPTURED. P0.3 completion remains gated by P0.2 hardware baseline and equal-condition benchmark. No stack selected; no source/dependency installed. Preserve Status=Backlog pending roadmap approval and dependency completion.
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f814bae7ceb34f5c3a0d7

### P0.2 — Define legacy and low-spec reference hardware matrix

- **Status:** Backlog; **PRE stage:** R1 Baseline; **Workstream:** Hardware
- **Acceptance criteria:** Named reference devices, OS/driver details, representative workloads and measurement fields are defined; no unsupported compatibility claim.
- **Evidence locator:** <mention url="https://app.notion.com/p/42c99868397f8111a97fdeec02325653">10 — P0.2 Reference Hardware Inventory & Benchmark Protocol v0.1-draft</mention>
- **Blocker / decision:** CAPTURE\_TEMPLATE\_READY. Awaiting P0.1 target-user/workflow baseline and nominated physical/virtual test devices with exact CPU, cores/threads, RAM, storage, GPU/iGPU, OS build and driver evidence. No device has been verified; no benchmark or compatibility claim. Preserve Status=Backlog.
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f815b968eeb5f0bd1deb6

### P0.M0 — Milestone: Product and architecture baseline approved

- **Status:** Backlog; **PRE stage:** R3 Approval; **Workstream:** Governance
- **Acceptance criteria:** GOV-01 explicitly approves the exact roadmap and architecture revision; caveats and stop conditions are recorded.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f817abe3ed7f7d7c04d09

### P0.4 — Define BIM domain model, object identity and unit contracts

- **Status:** Backlog; **PRE stage:** R2 Roadmap Design; **Workstream:** BIM Data
- **Acceptance criteria:** Schema defines stable IDs, spatial hierarchy, element/type/material/property relationships, units, coordinates, serialization and versioning.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f817e92a0f7747c02d9b2

### P0.6 — Produce PRD, system architecture and approval package

- **Status:** Backlog; **PRE stage:** R2 Roadmap Design; **Workstream:** Architecture
- **Acceptance criteria:** PRD, architecture contracts, ADRs, gate plan, risk register and exact GOV-01 approval request are complete.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f8188adf9d97b78eb0e6e

### P0.5 — Build standards authority, edition and rights register

- **Status:** Backlog; **PRE stage:** R1 Baseline; **Workstream:** Standards
- **Acceptance criteria:** Candidate standards have official issuer/source locators, jurisdiction, edition/status verification plan and rights classification; restricted content excluded.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f81f7ab93eb11b81aa897

### P1.1 — Build lightweight desktop shell and environment diagnostics

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Product
- **Acceptance criteria:** Native app launches on named target OS profiles, reports environment limitations and opens a local project shell without network dependency.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f81188a50cf54d39057d5

### P1.3 — Implement backup, restore and crash recovery

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** BIM Data
- **Acceptance criteria:** Isolated backup/restore and forced-termination tests reconcile project integrity, object counts and revision state.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f815f82bdf36a3d68ec17

### P1.2 — Implement local BIM project database, IDs and transactions

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** BIM Data
- **Acceptance criteria:** Project data creates/loads/edits offline with stable IDs, transactional updates, schema versioning and integrity tests.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f816f9789f98f1aab89b9

### P1.M1 — Milestone: Local BIM foundation passes offline acceptance

- **Status:** Backlog; **PRE stage:** R6 Acceptance; **Workstream:** BIM Data
- **Acceptance criteria:** Local-only project can be created, edited, saved, reopened, backed up and restored with reproducible integrity evidence.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f8170b698f06440ee7fe6

### P2.3 — Implement on-demand geometry and adaptive 3D viewport

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Geometry
- **Acceptance criteria:** Geometry is deterministic, selectively regenerated, and 3D viewport has visibility/LOD/culling plus graceful fallback.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f8138b172dc30e4bd8968

### P2.1 — Implement 2D drafting canvas and navigation

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Geometry
- **Acceptance criteria:** 2D canvas supports core navigation, grids, levels, snaps, selection and edit operations with measured responsive interaction.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f81a7a426d17c0a3cbd6e

### P2.2 — Implement basic parametric architectural elements

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** BIM Data
- **Acceptance criteria:** Initial walls, slabs, columns and openings have stable parameters, properties and deterministic update behavior.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f81cdae8ad0f358080963

### P2.4 — Generate plan, elevation and section drawing views

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Geometry
- **Acceptance criteria:** Drawing views derive from a frozen model revision with traceable dimensions, annotations and view settings.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f810f975fd7e93c72ee2f

### P3.1 — Define IFC schema support and entity mapping

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Interoperability
- **Acceptance criteria:** Supported IFC editions/entities and native-to-IFC mappings documented with explicit unsupported-data behavior.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Standard, Advanced
- **Source:** https://app.notion.com/p/42c99868397f810894cde832735e5636

### P3.2 — Implement IFC import/export and round-trip verification

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Interoperability
- **Acceptance criteria:** IFC exchange passes declared fixtures with entity, identity, properties, units, relationships and geometry comparisons.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Standard, Advanced
- **Source:** https://app.notion.com/p/42c99868397f81bf9871c88504f0dd2e

### P3.3 — Add IDS requirements and BCF issue exchange (scope-gated)

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Interoperability
- **Acceptance criteria:** If included in approved scope, IDS checks and BCF exchange pass independent fixtures; otherwise a documented defer decision exists.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Standard, Advanced
- **Source:** https://app.notion.com/p/42c99868397f8166aa7cc658c778d9d6

### P4.1 — Design local revision journal and sync event contract

- **Status:** Backlog; **PRE stage:** R2 Roadmap Design; **Workstream:** Offline Sync
- **Acceptance criteria:** Sync contract defines event identity, revisions, digest, idempotency, cursor, retry and compatibility without requiring a server for local work.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f8100a194da8368c4a944

### P4.3 — Run offline sync, interruption and recovery adversarial suite

- **Status:** Backlog; **PRE stage:** R6 Acceptance; **Workstream:** Offline Sync
- **Acceptance criteria:** Offline and sync suite covers disconnect, duplicate, reorder, partial transfer, restore, replay and conflicting edits with receipts.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f8147a241cbfe3b08efdf

### P4.2 — Implement conflict detection and reconciliation

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Offline Sync
- **Acceptance criteria:** Concurrent edits are detected by object/property scope; safe merges and human-resolved conflicts are distinguished and auditable.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Standard, Advanced
- **Source:** https://app.notion.com/p/42c99868397f81eb80ece856b83361b8

### P5.2 — Define constrained deterministic Standards Rule Engine

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Standards
- **Acceptance criteria:** Rule contract supports applicability, typed inputs, units, deterministic logic, explanations, versioning and resource limits.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f8121ae0fc9c2f973e15b

### P5.1 — Implement standards registry and rights-aware metadata model

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Standards
- **Acceptance criteria:** Registry stores authority, identifier, jurisdiction, edition/status, amendments, official locator, applicability, rights and verification state.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f813d9802ddd39d5bb79d

### P5.3 — Build Standards Pack verification, offline install and update workflow

- **Status:** Backlog; **PRE stage:** R6 Acceptance; **Workstream:** Standards
- **Acceptance criteria:** A rights-cleared test pack installs offline, verifies integrity, executes test vectors, pins to project and supports safe update/rollback.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f81cca69acc81b66aa6b4

### P6.1 — Define quantity conventions and ground-truth fixtures

- **Status:** Backlog; **PRE stage:** R2 Roadmap Design; **Workstream:** Quantity
- **Acceptance criteria:** Measurement conventions, units, opening deductions, tolerances and independent ground-truth cases are approved for pilot scope.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Standard, Advanced
- **Source:** https://app.notion.com/p/42c99868397f8164bda8d5bb91c78201

### P6.2 — Implement model-derived quantity takeoff and BOQ export

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Quantity
- **Acceptance criteria:** Pilot quantities reconcile to independent fixtures within declared tolerances and retain model/rule provenance.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Standard, Advanced
- **Source:** https://app.notion.com/p/42c99868397f81a68245cdefa55e2ba8

### P6.3 — Define bounded engineering checks and professional review boundary

- **Status:** Backlog; **PRE stage:** R2 Roadmap Design; **Workstream:** Quantity
- **Acceptance criteria:** Each proposed engineering check has defined domain, input, formula/source, validity limits, test oracle, reviewer and non-certification wording.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Standard, Advanced
- **Source:** https://app.notion.com/p/42c99868397f81f8a42ff18011cc57ed

### P7.2 — Build reproducible packaging and hardware compatibility matrix

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Release
- **Acceptance criteria:** Install/portable packages are built from exact commit; upgrade/rollback and named hardware/OS compatibility evidence attached.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** Legacy, Low-spec, Standard
- **Source:** https://app.notion.com/p/42c99868397f81988a7ee905169d38e6

### P7.4 — Independent acceptance, release readiness and closure pack

- **Status:** Backlog; **PRE stage:** R6 Acceptance; **Workstream:** Release
- **Acceptance criteria:** Frozen release candidate meets acceptance cases, independent review, security/license gates, recovery and GOV-01 decision.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f81da816dcad569bea6ba

### P7.1 — Complete threat model, dependency audit and license compliance

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Security
- **Acceptance criteria:** Threat model, license inventory, dependency findings, sensitive-data map and remediation dispositions are reviewed against exact candidate.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f81fda9ceda5a29a28777

### P7.3 — Implement optional HSMART/HSO integration adapters

- **Status:** Backlog; **PRE stage:** R4 Execution; **Workstream:** Governance
- **Acceptance criteria:** Optional adapter uses versioned contracts, least privilege, idempotency and host receipts; local BIM remains operational when disconnected.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f8109884cf63211cc3da3

### X.1 — Verify PRE–RPEDS AFSA host adapter and roadmap persistence

- **Status:** Backlog; **PRE stage:** R3 Approval; **Workstream:** Governance
- **Acceptance criteria:** Host identity, kernel/contract, AFSA disposition, authority, data policy, tools, audit sink, rollback and adapter receipt are verified or explicitly blocked.
- **Evidence locator:** EMPTY
- **Blocker / decision:** EMPTY
- **Hardware profile:** All
- **Source:** https://app.notion.com/p/42c99868397f81f9b6a4d08d35442a98
