# Architecture and Workstream Status Baseline

## 1. Interpretation

The Notion architecture collection contains proposals, accepted directions, contracts and implementation work. Their status must remain explicit: a preferred benchmark candidate is not an adopted production dependency; a schema test is not a BIM runtime; an accepted architecture direction is not full technical acceptance.

## 2. Architecture lineage and current disposition

| Artifact | Current status | Permitted interpretation |
| --- | --- | --- |
| ACA — Adaptive Computational Architecture, v0.1.0-draft | Draft / not approved as a complete implementation architecture | Product-level computational architecture proposal; see ARCHI-specific P0.3 ADR for the preferred benchmark baseline |
| ACA Red-Team Review, v0.1.0 | Accepted with conditions for contract derivation; not accepted for implementation | Documentary/adversarial review; not external certification, code audit, or dynamic test |
| EAC-ACA-001 Engineering Architecture Contract, v0.2.0-draft | Finding-reconciled draft; external review pending | Candidate testable contract; not a technology selection |
| CCP-P0.1-ACA-001 | Proposed change; not applied / not approved | P0.1 change proposal only |
| CCP-P0.2-ACA-001 | Proposed change; hardware target now directionally captured; physical device evidence pending | Extreme-legacy target envelope is a challenge profile, not a supported-device claim |
| CCP-P0.3-ACA-001 | Preferred benchmark architecture documented; not adopted / benchmark not PASS | Rust shared core, Slint desktop candidate, React/TypeScript/Vite web, SQLite, IndexedDB, CPU-first 2D, truck vs OCCT, optional IfcOpenShell |
| P0.4 — Native BIM Domain Model v0.1 | GOV-01 model direction accepted; schema and semantic tests added on a review branch | Native model remains ARCHI-owned and IFC-independent; contract/runtime verification remains pending |
| DCE — Distributed Compute Engine | Research/architecture draft | No selected worker/runtime or validated compute fabric |
| SDAE — Shared Design Asset Ecosystem | Architecture/capability draft | No implemented asset library, ingestion, or rights-cleared catalogue |
| ACIE — Adaptive Conversion & Interoperability Engine | Architecture draft | No accepted converter, SDK, or tested format matrix |
| FLOSS Repository Reuse & Integration Program | Draft research and integration-control baseline | Candidate repositories are not adopted dependencies |
| AIIL — Intelligent Interaction & AI Orchestration Layer | Architecture draft | No selected model/provider/runtime or live AI authoring integration |
| Project Brief & Planning Intelligence (PBPD/BPPE/SRCI/P2B-E) | GOV-01-directed architecture and contract increment; reference-kernel implementation in progress | Logical schemas, deterministic schedule/resource/cost kernels, a WT-01 candidate WBS compiler, SQLite reference persistence and downstream change-impact tracing are present; no production DB, AI brief parser/runtime, schedule optimizer, market-price adapter or BIM engine is selected or verified |
| USIE — Universal Standards Intelligence Engine | Lifecycle and architecture proposal | No released Standards Pack or verified standards rule execution |
| Autopilot Runtime Pilot | Reported controlled local-only synthetic pilot | Not a BIM authoring app, production deployment, or connected Notion/GitHub adapter |
| PBPI — Project Brief & Planning Intelligence System v0.1 | GOV-01-directed executable reference prototype; product baseline not accepted | Deterministic planning, local SQLite reference persistence and BIM-IR gateway contract are tested; no production AIIL or BIM authoring runtime |

## 3. P0.3 preferred technology benchmark baseline

The preferred benchmark architecture is recorded in [ADR-ARCHI-001](../adr/ADR-ARCHI-001-TECHNOLOGY-STACK-BENCHMARK-BASELINE.md). Current dispositions:

- Rust: preferred shared semantic/deterministic core.
- Slint Software Renderer: preferred desktop UI benchmark candidate; egui remains the comparison.
- React + TypeScript + Vite: preferred web client; Canvas 2D for the first viewport path.
- Rust WASM: preferred for portable pure compute/domain logic, not filesystem/OS/thread services.
- SQLite / IndexedDB: preferred desktop / browser-local persistence candidates behind a common logical contract.
- truck / OCCT: B-rep comparison; no kernel selected.
- IfcOpenShell: optional isolated IFC adapter; exact shipped components and license obligations must be reviewed.
- Python: optional intelligence/service adapter; never mandatory for offline BIM authoring or deterministic local correctness.

This is a benchmark direction, not a production technology adoption. There is no accepted physical P0.2 device, no equal-condition benchmark result, no final dependency lock/SBOM review and no performance winner. The below-1-GB RAM profile is research-only; Windows edition/build and supportability must be verified.

## 4. P0.4 native BIM domain model

The ARCHI-owned native semantic model is recorded in [BIM-SALABIM Native BIM Domain Model v0.1](bim-domain-model-v0.1.md), with its machine-readable JSON Schema under `docs/contracts/bim-domain/`.

The accepted direction separates project identity, model revision, spatial entities, element instances/types, materials, property sets, typed relationships, geometry references, source provenance and validation records. IFC GlobalId is an external identifier, not the internal primary key. SI quantities and coordinate transforms must be explicit. Geometry kernels do not own BIM semantics.

The initial schema and tests validate record shape and selected cross-record invariants only. Persistence, migrations, full relationship cardinality, geometry runtime, IFC mapping/loss behavior and host acceptance remain open.

## 5. Current engineering selections outside ARCHI

The following remain intentionally unselected or unverified:

- production desktop shell packaging/signing and release infrastructure;
- final B-rep geometry kernel pending truck/OCCT benchmark and correctness comparison;
- final renderer/backend and accepted low-resource performance budgets;
- production IFC SDK/component bundle and supported schema/entity coverage;
- standards rule format and execution runtime;
- AI model/provider, orchestration runtime and live connector implementations;
- production PBPD storage/database, natural-language planning runtime, schedule optimizer, market-price adapter and BIM authoring adapter;
- distributed-compute engine and worker topology.

The PBPI prototype uses Python standard library and SQLite only as an isolated, executable reference. This is not a production technology selection. Production adoption still depends on the P0.2 hardware/fixture baseline, P0.3 equal-condition source/license evaluation, P0.4 BIM/domain contract, P0.5 standards source/rights work and the relevant ADR/GOV-01 decision.
Technology adoption requires source/provenance and license evidence, exact versions, transitive dependency/SBOM review, benchmark evidence, ADR review and the applicable GOV-01 disposition.

## 6. Non-negotiable architecture constraints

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
- Desktop and web share BIM semantics; UI frameworks and persistence adapters remain platform-specific.
- Heavy geometry must load progressively and only when demanded by the workflow.

## 7. PBPD/BPPE implementation boundary

GOV-01 explicitly authorized the PBPD/BPPE work-package scope on 2026-12-18. The GitHub increment provides provider-neutral JSON contracts and bounded Python reference components for dependency/CPM calculations, resource-capacity checks, sourced cost arithmetic, typed BIM handoff/receipt binding, a 14-stage WT-01 plan proposal skeleton, and SQLite local reference persistence with revision/idempotency guards. These artifacts are contract/reference evidence only. They do not establish a production database, application runtime, live AI brief compiler, selected BIM engine, IFC authoring capability or real model read-back.

Canonical architecture and delivery contract: [Notion PBPD/BPPE specification](https://app.notion.com/p/43a99868397f812096c3eeec1943cc47).

## 8. Federated domain products and collective intelligence

The platform identity expansion direction allocates BIM-SALABIM Archi (AEC) and BIM-SALABIM Sysdev (SWE/SYS). AIE remains cross-cutting; ECO remains an integration responsibility. The official BIM-SALABIM parent identity is unchanged.

The target design adds an evidence-bound Shared Intelligence & Evolution Layer over common platform services. It records source-domain experiences, evidence, failures and patterns, then supports transfer proposals that must be adapted and validated by the recipient domain. Domain models and acceptance oracles remain federated.

Canonical architecture: [Federated Domain Products & Collective Intelligence](federated-domain-products-and-collective-intelligence.md).

No proposal in this table becomes an implementation decision by being copied into GitHub. An accepted decision requires a reviewed ADR, linked source evidence, impact analysis, and the required GOV-01 disposition. The GOV-01 instruction of 18 December 2026 authorizes the bounded PBPI reference-prototype work package only; it does not approve the complete product roadmap, freeze the production stack, or promote P0/P1 delivery records.
**Status boundary:** direction and documentation are recorded; implementation of Archi, Sysdev, the Shared Intelligence Layer, cross-product retrieval/dispatch, and a production knowledge repository is NOT IMPLEMENTED / NOT RUNTIME-VERIFIED. The draft JSON Schemas and their CI tests validate contract shape only. The ARCHI P0.3 preference is a benchmark direction and must not be described as production stack adoption.


## 9. Architecture Intelligence Assessor — 2026-12-28

| Capability | Current status | Permitted interpretation |
| --- | --- | --- |
| ARCHI/SYSDEV Architecture Intelligence Assessor v0.1.0 | Implemented and tested on exact PR head; merged to main under `22617bd50789fd2d092707ce84b08319b26e6069384c4166346f742c9a6e3e46` | Read-only architecture graph assessment, capability ownership/boundary checks, bounded dependency impact and source-to-Git-blob evidence verification. It does not prove graph completeness or semantic correctness. |
| Source-to-architecture evidence verification | TEST_VERIFIED for the recorded repository snapshots | ARCHI source evidence 14/14 and SYSDEV source evidence 13/13 matched exact Git blob objects and byte lengths at snapshot revision `fbd14ee4e35e400c5c3d6f591515a606cae46c8c0bf0148a5a5342148a89f959`; exact-source verification does not validate the semantic association of every file to its graph node. |
| ARCHI/AEC reference workflow | TESTED in GitHub Actions validation | Native BIM contract tests, project-planning reference tests and geometry-mode/lineage reference tests ran; this is not an ARCHI desktop application or geometry-kernel host invocation. |
| SYSDEV/SWE reference workflow | TESTED in GitHub Actions validation | KM-04, KM-05 read-only repository inspection, SYSDEV regression and package migration tests ran; this is not a SYSDEV plugin host invocation or an operational HSO execution receipt. |
| Independent review and domain acceptance | PENDING | PR #28 has no independent review submission recorded. ARCHI/AEC and SYSDEV/SWE domain owners have not recorded separate acceptance. |

The exact tested source head was `cd5d5ab7ee615718f3af22e36f6684dd199e3d6711a9ba3e06bf39a4ec19a034`, merged without tree changes in commit `22617bd50789fd2d092707ce84b08319b26e6069384c4166346f742c9a6e3e46`. GitHub Actions run [52327537207](https://github.com/hsaidno-cpu/BIM-SALABIM/actions/runs/52327537207) produced evidence artifact `18063657020` with SHA-256 `93f298b471e355dbf2364b2a478eb576532475724ef2323359f3ccb5f9de9b34`. The machine-readable receipt SHA-256 is `304cd996ca4fd4bd9d240d5c7a6fc21dfa63c016a385b7bbd87acb04409cecf2`.

The capability lifecycle record is [architecture-intelligence-lifecycle.v0.1.0.json](architecture-intelligence-lifecycle.v0.1.0.json). Its four independent axes remain `stage_1 / TESTED / TEST_VERIFIED / INTERNAL_TEST / ISOLATED / VALIDATION`. It is not promoted to independently verified, field validated, active, available or production.

This implementation is an engineering support capability under the existing P0.6 architecture/verification scope. It does not close P0.1–P0.6, approve P0.M0, change the production technology baseline, or promote Archi/Sysdev product readiness.
