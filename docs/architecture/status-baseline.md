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
| USIE — Universal Standards Intelligence Engine | Lifecycle and architecture proposal | No released Standards Pack or verified standards rule execution |
| Autopilot Runtime Pilot | Reported controlled local-only synthetic pilot | Not a BIM authoring app, production deployment, or connected Notion/GitHub adapter |
| PBPI — Project Brief & Planning Intelligence System v0.1 | GOV-01-directed executable reference prototype; product baseline not accepted | Deterministic planning, local SQLite reference persistence and BIM-IR gateway contract are tested; no production AIIL or BIM authoring runtime |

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
- packaging, signing, and deployment infrastructure.

The PBPI prototype uses Python standard library and SQLite only as an isolated, executable reference. This is not a production technology selection. Production adoption still depends on the P0.2 hardware/fixture baseline, P0.3 equal-condition source/license evaluation, P0.4 BIM/domain contract, P0.5 standards source/rights work and the relevant ADR/GOV-01 decision.

## 4. Non-negotiable architecture constraints from the source set

- Local core authoring and project persistence must not require HSO, cloud, login, or AI.
- Computation can adapt, but engineering meaning and project lineage must not silently degrade.
- Geometry, calculations, persistence, and standards rules need deterministic and testable boundaries.
- Unsupported IFC entities or conversion loss must be reported rather than silently discarded.
- Standards content and third-party assets are subject to source provenance and rights review.
- Optional HSMART/HSO integration must remain an adapter boundary, not a core application prerequisite.
- No proposed layer may create a second master governance or orchestration authority.
- AIIL interprets and proposes; deterministic BIM/engineering engines compute and validate; no AI direct write to authoritative model files.
- Planning outputs bind to project/brief/plan/model revisions and remain provisional until project-level review and baseline acceptance.
- Missing durations, resource capacities, rates, standards sources, project scope or model adapters remain unknown or blocked; they are not fabricated.

## 5. Architecture decision rule

No proposal in this table becomes an implementation decision by being copied into GitHub. An accepted decision requires a reviewed ADR, linked source evidence, impact analysis, and the required GOV-01 disposition. The GOV-01 instruction of 18 December 2026 authorizes the bounded PBPI reference-prototype work package only; it does not approve the complete product roadmap, freeze the production stack, or promote P0/P1 delivery records.
