# BIM-SALABIM Adaptive Cross-Synch: Archi ↔ Sysdev

- **Status:** User-directed Cross-Synch specification v0.1.0; documentation mirror.
- **As of:** 2026-12-19 (Asia/Makassar).
- **Canonical Notion specification:** [BIM-SALABIM Adaptive Cross-Synch — Reciprocal DNA & Capability Transfer ARCHI ↔ SYSDEV v0.1.0](https://app.notion.com/p/43b99868397f8102ac63d63b4d8236fa).
- **Parent architecture:** [Federated Domain Products & Collective Intelligence Architecture v0.1.0](federated-domain-products-and-collective-intelligence.md).
- **Implementation status:** Shared DNA and transfer mapping documented. An executable, read-only consumer-side cross-domain transfer validator and synthetic ARCHI (AEC) → SYSDEV (SWE) contract fixture are implemented on branch `feat/collective-intelligence-transfer-validation-20261228-01` (PR candidate; not yet independently reviewed or merged). Recipient-domain production pilot, host/runtime invocation, actual capability promotion and operational acceptance remain **NOT VERIFIED**.

## 1. Decision

Cross-Synch is reciprocal, adaptive transfer of engineering principles and evidence-backed patterns between BIM-SALABIM Archi and BIM-SALABIM Sysdev. It is not product cloning, literal skill copying, a universal domain engine, or an instruction to homogenize both products.

**Share principles and proven patterns; adapt mechanisms; preserve domain ownership; verify in the receiving domain.**

- **Archi → Sysdev:** translate useful AEC/BIM patterns into software and systems engineering.
- **Sysdev → Archi:** translate software/system engineering patterns into BIM authoring, model lifecycle, interoperability and project operations.
- **Both → Shared DNA:** promote only genuinely cross-domain principles, common envelopes and reusable contracts.

A success in the source domain is not proof of correctness in the recipient domain.

## 2. Product boundaries

| Dimension | BIM-SALABIM Archi | BIM-SALABIM Sysdev |
|---|---|---|
| Mission | AEC/BIM and built-environment engineering | Software and systems development engineering |
| Primary entities | Building, space, level, spatial element, BIM object, model, drawing, schedule, BOQ line | System, service, repository, component, API, dependency, event, build, test, release |
| Specialist intelligence | Architecture, geometry, spatial reasoning, BIM semantics, reconstruction, IFC/OpenBIM, coordination, quantities and documentation | Software/system architecture, code, repository, API, dependency, build/test, security, infrastructure, reliability, migration and recovery |
| Domain truth | Units, coordinates, geometry, element classification, spatial relationships, project requirements, applicable standards | Program behavior, interfaces, data/state invariants, API compatibility, security, performance, availability and operational behavior |
| Acceptance oracle | AEC/BIM fixtures, geometry and semantic invariants, exchange/quantity checks, applicable standards and qualified professional review | SWE/SYS tests, compatibility, security, fault/recovery, performance and operational evidence |

Common concepts such as Artifact, Entity, Relationship, Evidence, Capability, ChangeSet and Revision may use a shared envelope. Their domain payloads, invariants and acceptance criteria remain owned by the recipient product.

AIE remains a cross-cutting engineering discipline. ECO remains controlled interoperability. Neither becomes a third product or another orchestration authority through this specification.

## 3. Shared philosophical DNA

| Principle | Archi expression | Sysdev expression |
|---|---|---|
| Evidence before claims | Models, measurements, quantities and compliance results identify source and verification state | Code changes, tests, architecture claims and releases bind to exact source revision and test evidence |
| Preserve meaning, not just appearance | A plausible model must not hide missing properties, incorrect units or lost BIM semantics | A clean build or narrow passing test must not hide broken behavior, API incompatibility or data loss |
| Deterministic correctness boundaries | Geometry, unit conversion, quantity and rule checks have explicit deterministic boundaries | Parsing, state transitions, dependency resolution, build/test and policy decisions have explicit deterministic boundaries |
| Modular and replaceable architecture | Geometry, BIM semantics, IFC exchange, quantity and specialist engines have explicit interfaces | Services, modules, APIs, data stores, build/test and infrastructure have explicit interfaces |
| Bounded AI assistance | AI may interpret and propose, but does not silently certify engineering outputs | AI may analyze and prepare changes, but does not self-authorize privileged operations or self-accept work |
| Reproducibility | Reconstruct outputs from the same source model, project basis, rules and versioned inputs | Reproduce builds, tests, migrations and incidents from exact source, dependencies, environment and configuration |
| Non-destructive evolution | Preserve original project files, revisions, element identity and model lineage | Preserve source history, data lineage, migration inputs and recovery checkpoints |
| Explicit loss reporting | Unsupported IFC entities, units, parameters or geometry are declared rather than silently dropped | Unsupported APIs, formats, dependencies or contract changes are declared rather than silently coerced |
| Human accountability | Qualified review remains necessary where professional judgment or authority is required | Code/security/architecture/release review and decision authority remain separate from agent execution |
| Progressive usability | Reveal complex BIM workflows progressively without hiding engineering constraints | Guide repository, architecture and test workflows without hiding risk, state or expert controls |
| Rights, privacy and least privilege | Control access to project files, client data, standards, models and third-party assets | Control source code, credentials, datasets, dependencies, infrastructure and customer data |

CV-13 (Non-Destructive Learning & Value Preservation) applies to both products: rejecting or deferring an implementation path does not mean discarding its evidence, lesson or asset lineage. This does not require retaining unsafe, unlawful, private or unnecessary raw data.

UX-01 (Progressive Usability for Beginners) applies to both products: make professional workflows learnable without hiding material constraints, risks, state or advanced controls.

## 4. Transfer map: Archi → Sysdev

| ID | Archi source pattern | Sysdev adaptation | Invariant | Recipient verification |
|---|---|---|---|---|
| A2S-01 | Reconstruct from incomplete drawings, models, scans and documents | Reconstruct legacy systems from partial repositories, logs, API traces, architecture notes and deployment evidence | Unknowns remain unknown; assumptions explicit | Blind reconstruction fixture compared with known ground truth |
| A2S-02 | Confidence labels such as EXACT / MAPPED / APPROXIMATED / UNSUPPORTED | Classify recovered behavior, dependency relationships, undocumented interfaces and migration mappings | Approximation is never presented as exact fact | Positive/negative mapping and contradictory-source tests |
| A2S-03 | Element identity, BIM relationships and source-to-derived lineage | Preserve identity and lineage across services, modules, APIs, generated artifacts and records | Stable identity and traceable parent/derivative relation | Lineage completeness and orphan detection |
| A2S-04 | Geometry, space/system topology and coordination | Build typed dependency, interface, service and impact graphs | Relationship types and domain-valid cycles are not conflated | Graph fixtures for valid/invalid cycles, missing edges and stale dependencies |
| A2S-05 | Revision propagation to drawings, schedules, quantities and BOQ | Detect stale code, APIs, configuration, tests, docs and release artifacts | No stale dependent artifact silently appears current | Change-impact precision/recall on a labeled fixture |
| A2S-06 | Design basis, assumptions, alternatives, constraints and professional review | Improve ADRs, architecture alternatives and explicit operational assumptions | Decision rationale and unresolved risks remain visible | ADR reconstruction and reviewer traceability |
| A2S-07 | Preserve originals and record every conversion | Apply source snapshots, reversible migrations, schema lineage and recovery checkpoints | Original preserved; repeatable transformation or explicit forward recovery | Migration, rollback/reapply, interruption and data-invariant tests |
| A2S-08 | Progressive BIM workflow for non-experts | Make Sysdev workflows understandable to beginners while retaining expert controls | Simplicity cannot hide scope, evidence, risk or authority | First-time and expert usability/task tests |

**Important:** BIM graph cycles are typed by domain. A cycle can be valid in a physical/spatial network but invalid in a software dependency relation. Sysdev must adapt the graph reasoning, not import BIM semantics unchanged.

## 5. Transfer map: Sysdev → Archi

| ID | Sysdev source pattern | Archi adaptation | Invariant | Recipient verification |
|---|---|---|---|---|
| S2A-01 | Modular architecture and versioned contracts | Separate geometry, BIM semantics, IFC/OpenBIM, project storage, quantity, rendering and specialist engines behind explicit contracts | Module replacement must not silently alter project meaning | Contract compatibility and engine-substitution fixtures |
| S2A-02 | Dependency graph, package provenance, SBOM and version pinning | Track geometry kernels, IFC libraries, converters, plugins, schemas, standards packs and external assets | Each dependency has identity, version, provenance, rights and compatibility status | Inventory, license/provenance and compatibility checks |
| S2A-03 | Test pyramids, regression, property/fuzz testing and CI evidence | Build fixtures for units, geometry, BIM semantics, IFC round trips, schedules, quantity rules and project persistence | Generic software tests do not prove BIM correctness | Golden-model, property, fuzz, regression and exchange tests |
| S2A-04 | Change-impact and dependency invalidation | Propagate model changes to views, sheets, schedules, quantities, BOQ, checks and submissions | Derived artifacts become stale when source inputs change | Known change-set and stale-output detection tests |
| S2A-05 | Versioned migration, rollback, checkpointing and recovery | Migrate project containers, model schemas, element/property data and exchange formats | Project identity and source lineage remain intact | Copy-first migration, rollback/reapply, interruption and read-back |
| S2A-06 | Sandboxing and untrusted-input boundaries | Isolate importers, converters, scripts, plugins, macros and third-party model processors | Untrusted content cannot write outside declared scope | Canary, path/permission, resource-limit and isolation tests |
| S2A-07 | Security, privacy, license and least privilege | Govern project/client files, standards, plugins, model assets and exchange | Public availability is not reuse permission; sensitive data is not globally retrievable | Access-boundary, rights/provenance and redaction tests |
| S2A-08 | Idempotency, retries, pagination, event envelopes and read-back | Make import/export, conversion, batch updates, project sync and exchange safe to retry | Retry cannot duplicate or corrupt elements, quantities or revision history | Duplicate delivery, interrupted retry, cursor and deterministic read-back |
| S2A-09 | Observability, diagnostics, trace IDs, performance and resource budgets | Trace BIM import/export, model processing, geometry timings, memory and actionable errors | Success state corresponds to verified output, not job submission | Trace continuity, fault injection, profiling and output-integrity tests |
| S2A-10 | Reproducible bug reports and developer tooling | Generate BIM issue bundles with source hashes, model version, element IDs, operation, environment, diagnostics and sanitized fixtures | Reproduction is possible without exposing restricted data | Clean-environment reproduction and redaction tests |

## 6. Skill and capability mapping

Reuse and extend the smallest suitable existing skill chain. Do not inflate skill counts to create the appearance of progress.

| Capability family | Shared use | Archi expression | Sysdev expression |
|---|---|---|---|
| Intent and requirement intelligence | Goal, context, constraints, dependencies and acceptance | Building brief, BIM requirements, project stage | SWE/SYS requirements, ADR, repository/service goals |
| Source intelligence and reconciliation | Provenance, authority, revision, completeness, digest and history | Drawing/model source registry and project lineage | Repository/source inventory and dependency lineage |
| Contract engineering | Typed interfaces, compatibility, events/receipts, idempotency and retry | BIM object, model exchange, conversion and project contracts | API, data/event, service, task and execution contracts |
| Architecture reconciliation | Ownership, module boundaries, alternatives, dependencies and impact | Geometry/BIM/IFC/quantity engine boundaries | System/service/component/API boundaries |
| Migration engineering | Transformation lineage, rollback/reapply and data integrity | Project/model schema and exchange-format conversion | Database, dependency, repository, API and service migration |
| Verification/evidence assurance | Version-bound oracles, negative tests, independent review and reproducibility | Geometry, units, BIM semantics, IFC, quantities and standards | Behavior, API compatibility, security, reliability, performance and recovery |
| Bounded execution | Explicit scope, isolation, authorization, receipts and recovery | BIM project/model operations behind dedicated adapters | Repository/build/runtime operations behind dedicated adapters |
| Knowledge reconciliation | Source-to-pattern-to-destination lineage and read-back | Project evidence and AEC learning | Repository/system evidence and engineering learning |

The existing **BIM-05 — BIM Lifecycle & AIIL** remains an Archi/AEC specialist skill. It is not imported literally into Sysdev. Its transferable patterns map to Sysdev's architecture-reconciliation, contract-engineering, migration-engineering and verification-evidence responsibilities.

Conversely, Sysdev's GitHub-oriented execution is not a BIM authoring engine. Its reusable controls must be adapted behind Archi-specific project, model, import/export and engine contracts.

### SYSDEV package identity gate — decision recorded 20 December 2026

The canonical SYSDEV distribution is `plugins/bim-salabim-sysdev/`, manifest ID `bim-salabim-sysdev`, target version `0.2.0`, with 12 active skills / 77 subskills. It contains BSO-00 as its sole product-local router, AEDC-01 as the in-task decision capability, and MREP-07 as a specialist profile consuming AEDC.

The former `bim-salabim-sysdev-orchestrator@0.1.2` package is retained as a non-loadable source snapshot; its 10/60 skill definitions are carried into the canonical package. Seven overlapping first-generation skill definitions are preserved under `plugins/bim-salabim-sysdev/references/legacy-skill-sources/` with an explicit identifier crosswalk.

The implementation and exact-head tests are proposed in [ADR-SYSDEV-001](../adr/ADR-SYSDEV-001-CANONICAL-PACKAGE-IDENTITY.md). The decision does not claim runtime activation, host migration, release publication, or Cross-Synch execution. Package-level Cross-Synch adaptation still follows the separate shared contract and recipient-owned acceptance requirements.

## 7. Transfer contracts and lifecycle

Reuse the existing draft schemas; do not create a competing record format:

- [Engineering Experience Record schema](../contracts/collective-intelligence/engineering-experience.schema.json)
- [Cross-Domain Transfer schema](../contracts/collective-intelligence/cross-domain-transfer.schema.json)

Lifecycle:

`OBSERVED → EVIDENCE_CAPTURED → PATTERN_CANDIDATE → TRANSFER_PROPOSED → CROSS_DOMAIN_TESTING → CROSS_DOMAIN_VERIFIED → SHARED_STANDARD`

Permitted dispositions include `TRANSFER_CONDITIONAL`, `TRANSFER_REJECTED` and `DEFERRED`. These are adoption-path outcomes, not deletion commands. Preserve evidence, rationale, limitations and reassessment conditions.

Every transfer binds source product/domain/component/revision/evidence; recipient product/domain/version/environment/owner; recipient problem; adaptation; preserved invariants; known differences and limits; prohibited extrapolations; recipient fixtures/oracles/negative cases; validation result and evidence digests; access classification, permission, rights and redaction; reviewer and rationale.

A source product cannot unilaterally mark its pattern `CROSS_DOMAIN_VERIFIED` or `SHARED_STANDARD` for the recipient.

## 8. Initial reciprocal pilot experiments

These are **proposed fixtures and test plans, not tests already executed**.

### Pilot A — Archi → Sysdev: evidence-aware legacy-system reconstruction

Use a sanitized synthetic repository with deliberately incomplete and partly conflicting source files, manifests, README fragments, API tests, lockfiles and runtime logs.

Expected behavior:
1. Reconstruct only what sources support.
2. Classify recovered items as `EXACT`, `MAPPED`, `APPROXIMATED` or `UNSUPPORTED`.
3. Bind conclusions to exact file/revision and evidence digest.
4. Preserve unresolved questions and contradictions.
5. Produce a reconstruction/migration plan without changing source.

Negative cases: missing dependencies, conflicting versions, undocumented behavior, unsupported generated files, stale docs and sensitive values requiring redaction.

Acceptance: no unsupported inference becomes fact; lineage is complete for asserted relationships; original fixture remains unchanged.

### Pilot B — Sysdev → Archi: BIM change-impact and recovery

Use synthetic BIM/IFC fixtures with known elements, typed relations, model revisions, dependent views/schedules/quantities, and valid/invalid relationship cycles.

Expected behavior:
1. Build a typed change-impact graph from model revisions.
2. Identify stale downstream outputs.
3. Distinguish valid domain cycles from invalid dependency cycles.
4. Run transformations on a copy and preserve original source digest.
5. Support deterministic retry and verified read-back.

Negative cases: duplicate event delivery, missing element references, unit mismatch, valid cyclic physical network, invalid dependency cycle, interrupted conversion, unsupported IFC entity and failed rollback.

Acceptance: no silent semantic loss; stale dependants are detected or listed unresolved; retry does not duplicate/corrupt objects; recovery is evidenced.

## 9. Measurement and promotion

Do not invent thresholds before baselines and representative fixtures exist. Record provenance completeness, semantic retention/loss, reconstruction confidence calibration, change-impact precision/recall, regression escape rate, idempotency/replay, rollback/recovery, novice/expert usability, and runtime/resource cost under a declared environment.

A transfer reaches `CROSS_DOMAIN_VERIFIED` only with:
1. Pinned recipient product/version and exact source revision.
2. Representative fixtures, including negative and boundary cases.
3. Recipient-owned acceptance oracle.
4. Reproducible raw results and content digests.
5. Explicit limitations and unsupported cases.
6. Independent review appropriate to risk.
7. Auditable disposition and preserved failure history.

`SHARED_STANDARD` additionally requires defined scope, owner, version, reuse rights, compatibility policy and applicable approval.

## 10. Implementation sequence

| Work package | Deliverable | Exit condition | Initial disposition |
|---|---|---|---|
| CSX-00 | Source/package baseline reconciliation | Exact identities and lineage read back | Analysis captured; package identity gap remains |
| CSX-01 | Shared DNA and reciprocal transfer specification | Ownership, invariants, transfer/no-transfer rules documented | This specification created |
| CSX-02 | Contract alignment | Existing schemas reviewed with positive/negative fixtures | Pending |
| CSX-03 | Archi → Sysdev pilot | Legacy reconstruction fixture and recipient acceptance evidence | Pending |
| CSX-04 | Sysdev → Archi pilot | BIM change-impact/recovery fixture and recipient evidence | Pending |
| CSX-05 | Cross-domain verification harness | Reproducible tests, exact evidence, negative cases and independent review | Pending |
| CSX-06 | Canonical package integration | KM-02 resolved; one package selected without duplicate authority | Blocked by package identity reconciliation |
| CSX-07 | Host/runtime validation | Verified skill invocation, bounded execution, receipts and recipient read-back | Not started |
| CSX-08 | Continuous adaptive learning | Versioned transfer registry, drift/reassessment and measurable evolution | Not started |

CSX labels are local to this specification. They do not replace P0.1–P0.6, SYSDEV KM-00–KM-13 or HSMART/HSO Action IDs. Reconcile them into existing registers before creating authoritative work items.

## 11. Governance and stop conditions

- Source product proposes; recipient product adapts and owns acceptance.
- No skill, agent, plugin, model or product self-promotes a pattern into a shared standard.
- Do not silently change package identity, product boundaries, canonical registries, authority or platform constitution.
- This spec does not authorize merge, release, deployment, credentials/permissions/ruleset changes or autonomy increases.
- HSMART and HSO retain separate identities and governance/control-plane ownership. BIM-SALABIM creates no second master orchestrator or canonical Action Ledger.
- Do not globally copy restricted client/project data, licensed standards, third-party source, secrets or personal data. Share only permitted abstractions with rights and provenance.
- Preserve rejected, deferred, partial, failed and inconclusive outcomes as evidence. Never turn absence of proof into a success claim.

## 12. Current disposition

**Documented:** source review of the shared architecture, Archi-oriented orchestrator taxonomy, Sysdev package descriptions, transfer schemas, reconstruction principles, UX-01 and CV-13; reciprocal transfer map and two pilot plans.

**Not done:** canonical SYSDEV package identity, package-specific skill changes, host/runtime invocation, recipient-domain pilot execution, independent verification and operational acceptance.

The next valid engineering gate is **SYSDEV KM-02 / MS-02 package identity reconciliation**. Contract alignment and pilot fixture design may be prepared without changing runtime or product authority.


## 13. Capability-readiness audit — 2026-12-19

This audit distinguishes source-defined skills, documented architecture, tested contracts, and an operational capability. The first three do not prove the fourth.

### 13.1 Current readiness by product/layer

| Layer | ARCHI-side evidence | SYSDEV-side evidence | Audit disposition |
|---|---|---|---|
| Domain reasoning | `BIM-05A–G` covers WT-01, multimodal evidence intake, intent compilation, BIM-IR, capability routing, preview/approval/validation and professional boundaries | `SYSDEV-05A–G` covers software/system architecture, code/API, services/events, data/migration, infrastructure/security, reliability/performance and lifecycle/recovery | Both have specialist reasoning definitions; no cross-product runtime proof |
| Shared engineering skills | General BIM-SALABIM Orchestrator contains BSO-00, SRC-01, ENG-02, CTR-03, REQ-04, FLO-06, EXE-07, VER-08 and SYN-09; SYN-09E preserves rejected/deferred/failed learning | SYSDEV 10/60 taxonomy retains the shared reasoning families and separates SWE/SYS acceptance oracles | Relevant patterns exist and should be reused; trigger coverage and host invocation remain unverified |
| Adaptive transfer method | CVR-CV describes seven-stage observe/preserve → deconstruct → extract → invert/transform → reconstruct → adapt → validate/regenerate | `domain-acceptance-and-collective-learning.md` explicitly describes recipient adaptation and testing | Explicitly documented, not an operational engine; CVR-CV itself is marked NOT IMPLEMENTED / NOT INDEPENDENTLY VERIFIED |
| Exchange contracts | ARCHI is represented as an AEC source in synthetic experience/transfer fixtures | SYSDEV is represented as the recipient in a synthetic transfer fixture | Draft BSE/BDT schemas exist; they do not execute transfer |
| Contract verification | Shared schema validation workflow and `tests/collective_intelligence/test_contracts.py` | Same shared tests and schemas | Seven contract-level tests pass in GitHub Actions run 50493006980; these validate schema/record invariants, not product learning or runtime behavior |
| Runtime/host execution | No evidence of an ARCHI agent/skill being dispatched to exchange and adapt knowledge with Sysdev | No evidence of SYSDEV runtime doing the reciprocal exchange and recipient validation | NOT IMPLEMENTED / NOT RUNTIME-VERIFIED |
| Distribution identity | The inspected repository has the general `bim-salabim-orchestrator` package with BIM-05; no dedicated `bim-salabim-archi` package appears in the current `main` tree | Two SYSDEV packages exist: `bim-salabim-sysdev` (8 skills) and `bim-salabim-sysdev-orchestrator` (10 skills / 60 subskills) | ARCHI and SYSDEV package ownership/distribution must be reconciled before package-level skill changes; SYSDEV KM-02 / MS-02 remains open |

**Overall conclusion:** neither product has a proven operational adaptive Cross-Synch capability. SYSDEV has the more explicit written recipient-learning contract; ARCHI has a stronger AEC reconstruction/intermediate-representation source pattern. Both currently have ingredients, not a verified reciprocal learning loop.

### 13.2 Existing capability disposition

| Existing capability/pattern | Disposition | Why |
|---|---|---|
| BSO-00 routing, SRC-01 provenance, REQ-04 decomposition, CTR-03 contracts, FLO-06 reuse/adapt/build, VER-08 domain verification and SYN-09/SYN-09E preservation | REUSE as shared foundations | These responsibilities are meaningfully cross-domain, but each keeps its own domain payload and oracle |
| ARCHI BIM-IR, uncertain-source handling, EXACT / MAPPED / APPROXIMATED / UNSUPPORTED classification, stable object identity and source-to-derived lineage | ADAPT / RECONSTRUCT for Sysdev | Use them for legacy system archaeology, unknown behavior, API/dependency mapping and migration confidence; do not import building entities or geometric semantics |
| ARCHI WT-01 S00–S13 lifecycle, geometry/spatial semantics, IFC/OpenBIM rules, quantities, BOQ and professional AEC boundaries | KEEP ARCHI-SPECIFIC | Their validity is tied to building/project semantics and AEC oracles |
| Sysdev architecture decomposition, versioned contracts, dependency/provenance inventory, impact graphs, test pyramids, migration/recovery, idempotency, sandboxing and observability | ADAPT / RECONSTRUCT for Archi | Rebuild these around BIM project/model, geometry, IFC, quantities, views, schedules and issue workflows |
| Sysdev GitHub branch/file/commit/PR operations and software-only acceptance tests | DO NOT TRANSFER AS-IS | Extract preflight, scope locks, least privilege, receipts, rollback and reproducibility; build BIM-specific adapters and AEC test oracles |
| Generic graph algorithms or generic "cycle is invalid" assumptions | DECOMPOSE, then ADAPT only typed graph primitives | Physical/spatial BIM networks can have valid cycles; software dependency cycles have different validity rules |
| AI/agent-produced geometry, structural/MEP calculations or compliance conclusions | REJECT as domain authority; route to guardrails/negative tests | AI can interpret/propose; tested deterministic engines and qualified professionals retain their proper authority |

### 13.3 Required CVR-to-Cross-Synch operating method

A transfer must be decomposed into independently useful value components before deciding whether to adopt it:

1. **OBSERVE & PRESERVE:** pin source product, skill/capability, exact revision, original context, ownership, rights, environment and evidence.
2. **DECONSTRUCT:** separate the problem, intended outcome, function, mechanism, assumptions, preconditions, dependencies, domain semantics, invariants, trade-offs, risks, costs, outcomes and failure modes.
3. **VALUE EXTRACTION:** classify each component as directly reusable, adaptable, domain-bound, guardrail-worthy, negative-test-worthy, research-only, or unsafe/unlawful to reproduce.
4. **INVERT & TRANSFORM:** convert a harmful, brittle, over-complex or non-fitting mechanism into a constraint, mitigation, alternative hypothesis, portability strategy or negative test where appropriate.
5. **RECONSTRUCT:** rebuild a recipient-native pattern using the recipient's entities, terminology, dependencies, UX, resources, ownership and domain invariants.
6. **ROUTE:** target the extracted value to a capability, architecture pattern, adapter, workflow/SOP, guardrail/policy, test oracle/fixture, reusable asset, knowledge asset or research record.
7. **RECIPIENT VALIDATION:** test the reconstructed pattern against recipient-owned fixtures and acceptance oracles, including negative and boundary cases. The source product cannot self-verify the recipient's result.
8. **REASSESS:** retain the source, decomposition, transformation history, failed/partial results, new evidence and reassessment conditions.

An adoption path may be `ADOPT`, `ADAPT`, `RECONSTRUCT`, `DEFER`, `RESEARCH_ONLY`, `GUARDRAIL_ONLY`, `TEST_ONLY`, or `DO_NOT_IMPLEMENT`. A negative implementation decision never means discard the value. `TRANSFER_REJECTED` means the tested transfer path is unsuitable in the recorded scope, not that the source knowledge is deleted.

### 13.4 Contract gap exposed by the audit

The current Engineering Experience Record and Cross-Domain Transfer schemas are useful first contracts. Their current transfer mapping is mostly a single pattern-level object. It does not yet provide a first-class, normalized decomposition of one source capability into multiple independently routed value items, nor a complete transformation-run record binding input/output digests, method/version and destination contract.

CVR-CV already proposes the relevant record concepts: `Asset`, `ValueItem`, `LifecycleTransition`, `TransformationRun`, `DestinationContract` and `EvidenceLink`. The next schema increment should reconcile these with BSE/BDT instead of creating another registry or competing record system.

### 13.5 Capability integration rule

Do not create an additional orchestrator or inflate skill counts yet. Reuse the minimum existing skill chain: BSO-00 → SRC-01 → REQ-04/FLO-06 → recipient domain skill → CTR-03 where a typed handoff is needed → recipient VER-08 → SYN-09. Use BIM-05 for ARCHI interpretation and SYSDEV-05 for Sysdev reconstruction/engineering. Apply SYN-09E and CVR preservation for all rejected/deferred outcomes.

An explicit Cross-Synch trigger/subskill can be added after the ARCHI package identity and SYSDEV KM-02 / MS-02 distribution identity are reconciled, and only if trigger/coverage tests demonstrate that existing skills cannot perform the routing safely and unambiguously.

**Audit state:** SOURCE INSPECTED / CONTRACT CI PASS / CROSS-PRODUCT RUNTIME NOT VERIFIED / PACKAGE INTEGRATION BLOCKED BY IDENTITY RECONCILIATION.


## 14. Locked architecture invariants — reciprocal Cross-Synch

This section locks the four architecture rules and acceptance boundary for subsequent schema, skill, adapter, runtime and pilot work.

### 14.1 Shared contract does not imply shared runtime

ARCHI and SYSDEV share one **Shared Adaptive Learning Contract** covering provenance, value decomposition, transformation lineage and evidence. They do not need identical reconstruction engines, domain models, execution environments or acceptance oracles.

| Layer | ARCHI responsibility | SYSDEV responsibility |
|---|---|---|
| Shared Adaptive Learning Contract | Same contract and lineage envelope | Same contract and lineage envelope |
| Reconstruction | BIM object, geometry, IFC, quantity and project/model semantics | Software architecture, API, dependency, migration and runtime semantics |
| Acceptance authority | ARCHI-owned domain engine and acceptance oracle | SYSDEV-owned domain engine and acceptance oracle |

This does not create duplicated Cross-Synch engines, a second master orchestrator, a parallel capability registry, a parallel Action Ledger or a new approval authority.

### 14.2 Implementation disposition and value disposition are independent

Do not overload one `status` field with the implementation decision and the fate of extracted learning. Record both axes independently. These are typical associations, not a one-to-one mapping:

| Implementation decision | Typical value disposition |
|---|---|
| `ADOPT` | `PRESERVED` |
| `ADAPT` | `VALUE_EXTRACTED` |
| `RECONSTRUCT` | `TRANSFORMED` |
| `DEFER` | `REASSESSMENT_PENDING` |
| `DO_NOT_IMPLEMENT` | Preserve and route value to a suitable destination, such as a guardrail, negative test or research asset |
| `RESEARCH_ONLY` | Retain bounded knowledge and evidence under explicit access, rights and use constraints |

Rejecting an implementation path does not authorize deletion of its source, evidence, failure record or reusable learning. Zero-waste preservation is bounded: secrets, unlawful or unsafe material, unnecessary personal data and restricted content must be excluded, redacted or sanitized according to their obligations.

### 14.3 N-to-M decomposition and transformation lineage

The contract must support one source capability decomposing into many independently identified `ValueItem` records, repeated transformations, multiple outputs and multiple candidate destinations. It must also support many-to-many transformations when multiple inputs are recomposed into recipient-native outputs.

Minimum logical relationships:

- One `Asset` can produce many `ValueItem` records.
- `ValueItem` records can form a parent-child decomposition hierarchy.
- One `TransformationRun` can consume multiple input `ValueItem` records and produce multiple output `ValueItem` records.
- One input `ValueItem` can participate in multiple `TransformationRun` records over time.
- Each output can be evaluated against multiple candidate `DestinationContract` records; the decision records the contract/version actually selected.
- Every split, merge, transform, route, defer, rejection and reassessment retains source-to-output lineage and links its decision/evidence.

| Entity | Responsibility |
|---|---|
| `Asset` | Source identity, originating product/domain, revision, provenance, ownership/rights and original context |
| `ValueItem` | Independently evaluable value component, identity, parent/child relations, domain classification, assumptions, constraints and lineage |
| `LifecycleTransition` | From/to state, actor/authority, timestamp, reason, scope and linked evidence |
| `TransformationRun` | Method/version, inputs/outputs, configuration digest, input/output digests, run lineage and result |
| `DestinationContract` | Recipient identity/version, required semantics, constraints, acceptance oracle/version and destination decision |
| `EvidenceLink` | Evidence reference, issuer, digest, timestamp/version, claim/transition/run linkage and verification status |

These entities align CVR with existing BSE/BDT; they do not authorize a competing registry or database. Exact JSON fields and migrations remain subject to schema review and tests.

A BIM partial-reconstruction asset can, for example, decompose into source provenance, confidence classification, BIM object semantics, geometry validation and incomplete-source handling. These components may route independently to shared engineering principles, SYSDEV reconstruction, ARCHI knowledge, ARCHI test oracles and shared learning patterns, while retaining full source-to-output lineage.

### 14.4 The recipient owns domain truth

The receiving product is the final authority for domain acceptance. SYSDEV API tests cannot prove BIM model correctness. ARCHI visual reconstruction cannot prove software architecture correctness. The source product may provide evidence and expertise, but cannot unilaterally certify recipient acceptance.

Graph operations must use typed nodes, edges and domain-specific invariants. A cycle in a software dependency graph may violate dependency rules; a cycle in a physical or spatial network can be valid. Transfer typed graph primitives and analysis methods, not unqualified assumptions.

### 14.5 Cross-Synch acceptance criteria

Cross-Synch must not be described as working until these criteria are supported by evidence from actual product cases, not only synthetic schema fixtures:

| Acceptance test | Required evidence |
|---|---|
| Source preservation | Original source identity, revision, provenance and digest are traceable |
| Atomic decomposition | One source capability decomposes into multiple independently addressable `ValueItem` records |
| Multi-destination routing | Distinct value items can be evaluated and routed to different destinations |
| Non-destructive rejection | Rejection/deferment leaves permitted source, value, lineage and failure learning intact |
| Reconstructability | Each recipient output traces to its input assets/items and transformation runs |
| Domain isolation | No invalid transfer of ARCHI semantics into SYSDEV or SYSDEV-only assumptions into ARCHI |
| Recipient validation | Recipient-owned fixtures and acceptance oracle pass, including negative and boundary cases |
| Reproducibility | A run can be repeated or independently inspected using pinned input, method/version and configuration digests |
| Failure regeneration | Failed/partial/inconclusive results become evidence for revision, alternative routing or reassessment |

Schema-valid fixtures and repository CI prove only their respective layers. Neither alone proves runtime transfer, recipient correctness or operational acceptance.

### 14.6 Implementation critical path

1. **Identity reconciliation:** resolve SYSDEV 8-skill versus 10-skill/60-subskill package identity and establish ARCHI package ownership in the repository.
2. **Shared Adaptive Learning Contract:** align BSE/BDT with the six CVR entities and N-to-M lineage without creating a parallel registry.
3. **Contract and lineage tests:** cover positive, negative, split, merge, repeated transformation, multi-destination, rejection-preservation and digest/lineage integrity cases.
4. **ARCHI → SYSDEV pilot:** use an actual partial-source/legacy-software reconstruction case with a SYSDEV-owned acceptance oracle.
5. **SYSDEV → ARCHI pilot:** adapt a real migration/recovery mechanism to BIM project/model migration and validate it against ARCHI-owned model/project invariants.
6. **Independent verification:** inspect evidence, lineage, reproducibility, domain isolation and recipient acceptance before assigning any verified capability status.

**Final architectural principle:** ARCHI and SYSDEV do not need to become more alike. They must become better at understanding, decomposing, regenerating and validating one another's proven value while retaining their own product identity and domain authority.
