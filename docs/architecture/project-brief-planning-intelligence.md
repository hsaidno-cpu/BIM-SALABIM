# Project Brief & Planning Intelligence System

**Document ID:** BSB-PBPI-ARCH-001  
**Version:** 0.1.0  
**GOV-01 disposition:** Authorized work-package scope, 2026-12-18  
**Maturity:** Contract and reference-kernel increment; production runtime not implemented or verified.

Canonical design and full delivery contract: [Notion PBPD/BPPE Architecture & Delivery Contract](https://app.notion.com/p/43a99868397f812096c3eeec1943cc47).

## Components

- **Project Brief & Planning Database (PBPD):** project-planning system of record. Owns project identity, immutable brief/source revisions, requirements, constraints, assumptions, work breakdown, dependencies, milestones, schedules, resources, cost estimates, decisions, deliverables, evidence, planning baselines and change-impact lineage.
- **Brief-to-Project Planning Engine (BPPE):** interprets user brief/source material and proposes typed requirements, constraints, assumptions, clarification questions, WT-01 workflow mapping, WBS, work packages, dependencies and milestones. It does not own project identity or authoritative revisions.
- **Schedule, Resource & Cost Intelligence (SRCI):** deterministic calculation kernels for dependency/critical-path analysis, resource-capacity conflicts and sourced cost arithmetic. Estimates retain unknowns, assumptions, source dates, units, currency and geography.
- **Planning-to-BIM Execution (P2B-E):** converts an approved plan baseline into typed, allowlisted BIM work packages bound to exact project/plan/BIM-IR/model revisions, digest, idempotency key and rollback strategy. Receipts bind to the same scope and revisions.

## Authority boundaries

BIM-SALABIM/PBPD owns project identity, lifecycle, project revision and planning baseline. BPPE creates proposals. SRCI computes deterministic planning values. BIM-IR carries model-neutral building semantics. DCE, if selected, owns distributed compute dispatch and worker lifecycle. AIIL owns multimodal interaction. BIM engines/adapters own model-specific operations.

No LLM writes directly to authoritative BIM/IFC/CAD files. No duplicate project authority, compute scheduler or canonical action ledger is created. Project-owner decisions and qualified engineering reviews remain separate from GOV-01 product/repository authority.

## Logical PBPD entities

Project Registry; Brief Revision; Source Asset/Evidence; Stakeholder; Requirement; Constraint; Assumption; Site/Context; Design Alternative; WBS/Work Package/Activity; Workflow/Dependency Graph; Milestone; Schedule Baseline; Resource/Assignment; Cost Estimate/Cost Line; Risk/Issue; Standards Applicability; Deliverable; Decision/Approval; Planning Baseline; BIM Work Package; Execution Receipt; Change Impact.

Each record carries stable identity, project ID, schema/record revision, status, provenance, timestamps and lineage. Brief and source revisions are immutable; corrections create new revisions.

## BPPE pipeline

1. Preserve raw brief and source references.
2. Extract source-bound claims, dimensions, quantities, needs and constraints.
3. Normalize units and domain terms.
4. Classify as user-provided, source-verified, inferred, proposed, assumed, conflicting or unknown.
5. Ask only material clarification questions.
6. Compile requirement, constraint, assumption and stakeholder graphs.
7. Map scope to WT-01 S00–S13; mark inapplicable stages explicitly.
8. Generate WBS, tasks, inputs/outputs, predecessors, milestones and acceptance criteria.
9. Evaluate schedule/resource/cost scenarios from sourced inputs.
10. Present assumptions, uncertainty and alternatives for project-owner review.
11. Create a versioned planning baseline after project-authority review.
12. Generate typed BIM work packages and replan affected downstream work after material changes.

## Reference-kernel boundaries

The reference increment now includes provider-neutral Draft 2020-12 project/planning/BIM handoff schemas, deterministic Finish-to-Start DAG/CPM, resource over-allocation and sourced Decimal cost kernels, a WT-01 S00–S13 proposal compiler, a local SQLite reference persistence adapter with immutable revision/idempotency/read-back checks, and read-only requirement-change impact tracing. It still does not perform resource leveling, stochastic estimation, market-price retrieval, calendar/holiday modeling, live AI brief parsing, or live BIM engine execution.

## WT-01 integration

S00 brief and discovery; S01 site/context/design basis; S02 concept alternatives; S03–S04 space planning and architecture; S05–S07 structural/civil, MEP and interior/exterior only where supported inputs exist; S08 coordination; S09 documentation; S10 quantities/BOQ/RAB/AHSP and dated regional prices; S11 standards and qualified review; S12 package delivery; S13 revision/as-built/handover.

WT-01 remains a documented north-star workflow until a permission-cleared real/anonymized source package and walkthrough are received. The minimum case package is project brief/scope, dimensioned architectural baseline and BOQ/RAB or quantity takeoff. Missing project facts must not be invented.

## Acceptance gates

- PBPD-G1: Draft 2020-12 schemas validate; identity, revision, provenance and relationship invariants have tests.
- BPPE-G1: source-bound extraction and requirement/constraint compilation pass positive, negative and ambiguity fixtures.
- SRCI-G1: DAG, CPM, resource-capacity and cost calculations pass deterministic and boundary tests.
- P2B-G1: typed work package and receipt pass exact digest/revision/idempotency checks.
- P2B-G2: a supported operation executes in a selected BIM engine, is read back from the authoritative model and passes an independent oracle.
- WT01-G1: permission-cleared project evidence is reconstructed and reviewed.

## Implementation limitations

This branch contributes contracts and bounded reference components only. The SQLite adapter is not a production PBPD database selection. The WT-01 compiler creates a candidate 14-stage plan skeleton from already-normalized inputs; it is not a fully automatic natural-language/multimodal planner. No AIIL runtime, selected BIM engine, live model authoring/read-back, IFC round-trip, resource leveling, market price adapter, calibrated estimate model or real-project pilot is included. Production choices remain dependent on P0.2–P0.6 evidence and ADRs.
