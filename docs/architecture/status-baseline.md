# Architecture and Workstream Status Baseline

## 1. Interpretation

The Notion architecture collection contains several substantial proposals. They are design references and research packages; their existence does not mean they are selected, implemented, tested, or accepted.

## 2. Architecture lineage and current disposition

| Artifact | Current status | Permitted interpretation |
| --- | --- | --- |
| ACA — Adaptive Computational Architecture, v0.1.0-draft | Draft / not approved for implementation | Product-level computational architecture proposal; no selected stack or benchmark |
| ACA Red-Team Review, v0.1.0 | Accepted with conditions for contract derivation; not accepted for implementation | Documentary/adversarial review; not external certification, code audit, or dynamic test |
| EAC-ACA-001 Engineering Architecture Contract, v0.2.0-draft | Finding-reconciled draft; external review pending; not approved for implementation | Candidate testable contract; not a technology selection |
| CCP-P0.1-ACA-001 | Proposed change; not applied / not approved | P0.1 change proposal only |
| CCP-P0.2-ACA-001 | Proposed change; not applied / not approved | P0.2 change proposal only; does not nominate a device or set budgets |
| CCP-P0.3-ACA-001 | Proposed change; not applied / not approved | P0.3 change proposal only; does not select or install technology |
| DCE — Distributed Compute Engine | Research/architecture draft | No selected worker/runtime or validated compute fabric |
| SDAE — Shared Design Asset Ecosystem | Architecture/capability draft | No implemented asset library, ingestion, or rights-cleared catalogue |
| ACIE — Adaptive Conversion & Interoperability Engine | Architecture draft | No accepted converter, SDK, or tested format matrix |
| FLOSS Repository Reuse & Integration Program | Draft research and integration-control baseline | Candidate repositories are not adopted dependencies |
| AIIL — Intelligent Interaction & AI Orchestration Layer | Architecture draft | No selected model/provider/runtime or live AI authoring integration |
| Project Brief & Planning Intelligence (PBPD/BPPE/SRCI/P2B-E) | GOV-01-directed architecture and contract increment; reference-kernel implementation in progress | Logical schemas, deterministic schedule/resource/cost kernels, a WT-01 candidate WBS compiler, SQLite reference persistence and downstream change-impact tracing are present in the draft branch; no production DB, AI brief parser/runtime, schedule optimizer, market-price adapter or BIM engine is selected or verified |
| USIE — Universal Standards Intelligence Engine | Lifecycle and architecture proposal | No released Standards Pack or verified standards rule execution |
| Autopilot Runtime Pilot | Reported controlled local-only synthetic pilot | Not a BIM authoring app, production deployment, or connected Notion/GitHub adapter |

## 3. Current engineering selections

The following are intentionally **NOT SELECTED** in this repository baseline:

- programming language and application framework;
- desktop/mobile shell and UI framework;
- geometry kernel and rendering engine;
- BIM semantic/domain schema;
- local database and project container;
- IFC engine, SDK, schema edition, and feature support;
- distributed-compute engine and worker topology;
- standards rule format and execution runtime;
- AI model/provider, orchestration runtime, and connector implementations;
- production PBPD storage/database, natural-language planning runtime, schedule/resource optimization engine and BIM authoring adapter;
- packaging, signing, and deployment infrastructure.

Technology selection requires the P0.2 hardware/fixture baseline, P0.3 equal-condition source/license evaluation, ADR review, and the applicable GOV-01 decision.

## 4. Non-negotiable architecture constraints from the source set

- Local core authoring and project persistence must not require HSO, cloud, login, or AI.
- Computation can adapt, but engineering meaning and project lineage must not silently degrade.
- Geometry, calculations, persistence, and standards rules need deterministic and testable boundaries.
- Unsupported IFC entities or conversion loss must be reported rather than silently discarded.
- Standards content and third-party assets are subject to source provenance and rights review.
- Optional HSMART/HSO integration must remain an adapter boundary, not a core application prerequisite.
- No proposed layer may create a second master governance or orchestration authority.

## 5. PBPD/BPPE implementation boundary

GOV-01 explicitly authorized the PBPD/BPPE work-package scope on 2026-12-18. The GitHub draft increment provides provider-neutral JSON contracts and bounded Python reference components for dependency/CPM calculations, resource-capacity checks, sourced cost arithmetic, typed BIM handoff/receipt binding, a 14-stage WT-01 plan proposal skeleton, and SQLite local reference persistence with revision/idempotency guards. These artifacts are contract/reference evidence only. They do not establish a production database, application runtime, live AI brief compiler, selected BIM engine, IFC authoring capability or real model read-back.

Canonical architecture and delivery contract: [Notion PBPD/BPPE specification](https://app.notion.com/p/43a99868397f812096c3eeec1943cc47).

## 6. Architecture decision rule

No proposal in this table becomes an implementation decision by being copied into GitHub. An accepted decision requires a reviewed ADR, linked source evidence, impact analysis, and the required GOV-01 disposition.


## 7. Federated domain products and collective intelligence

The platform identity expansion direction already covers AEC, SWE, AIE, SYS and ECO. The 2026-12-19 architecture refinement allocates the first two specialist product lines as BIM-SALABIM Archi (AEC) and BIM-SALABIM Sysdev (SWE/SYS). AIE remains cross-cutting; ECO remains an integration responsibility. The official BIM-SALABIM parent identity is unchanged.

The target design adds an evidence-bound Shared Intelligence & Evolution Layer over common platform services. It records source-domain experiences, evidence, failures and patterns, then supports transfer proposals that must be adapted and validated by the recipient domain. Domain models and acceptance oracles remain federated.

Canonical architecture: [Federated Domain Products & Collective Intelligence](federated-domain-products-and-collective-intelligence.md).

**Status boundary:** direction and documentation are recorded; implementation of Archi, Sysdev, the Shared Intelligence Layer, cross-product retrieval/dispatch, and a production knowledge repository is NOT IMPLEMENTED / NOT RUNTIME-VERIFIED. The draft JSON Schemas and their CI tests validate contract shape only. No technology stack, runtime, database, deployment or autonomous promotion mechanism is selected by this architecture increment.
