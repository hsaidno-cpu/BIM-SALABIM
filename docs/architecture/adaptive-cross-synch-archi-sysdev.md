# BIM-SALABIM Adaptive Cross-Synch: Archi ↔ Sysdev

- **Status:** User-directed Cross-Synch specification v0.1.0; documentation mirror.
- **As of:** 2026-12-19 (Asia/Makassar).
- **Canonical Notion specification:** [BIM-SALABIM Adaptive Cross-Synch — Reciprocal DNA & Capability Transfer ARCHI ↔ SYSDEV v0.1.0](https://app.notion.com/p/43b99868397f8102ac63d63b4d8236fa).
- **Parent architecture:** [Federated Domain Products & Collective Intelligence Architecture v0.1.0](federated-domain-products-and-collective-intelligence.md).
- **Implementation status:** Shared DNA and transfer mapping documented. Package-specific skill integration, recipient-domain pilots, host/runtime invocation and operational acceptance are **NOT IMPLEMENTED / NOT VERIFIED**.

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

### SYSDEV package identity gate

The repository contains two SYSDEV package candidates:

- `plugins/bim-salabim-sysdev` — v0.1.0, 8 skills.
- `plugins/bim-salabim-sysdev-orchestrator` — v0.1.2, 10 skills / 60 subskills.

Canonical package/distribution identity reconciliation remains open under SYSDEV KM-02 / MS-02. Therefore, this document maps capability transfer but does **not** select one package, copy skills into both packages, rewrite manifests or publish a plugin release. Package integration follows the canonical identity decision and exact-source read-back.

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
