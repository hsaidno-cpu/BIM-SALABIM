# Engineering Roadmap Baseline: P0–P7

## 1. Authority and status

Source: [BIM-SALABIM Master Roadmap, Work Packages & Milestone Gates v0.1](https://app.notion.com/p/42c99868397f81d8bbe0d822aa749d8a).

Roadmap revision: **FBIM-RM-0.1.0-DRAFT**  
Approval: **PENDING for the complete roadmap baseline**  
Schedule: **not committed**  
Delivery Register: **32 active records, all Backlog in the 2026-12-18 read-back**.

This file is a traceable snapshot of the proposed phase structure. The direct GOV-01 instruction on 18 December 2026 authorizes the bounded PBPI reference-prototype work package and its Notion/GitHub documentation synchronization. It does not approve or freeze the complete P0–P7 roadmap, promote a Delivery Register item, select the production stack, or authorize production deployment.
Roadmap revision: **FBIM-RM-0.1.0-DRAFT**

Approval: **SCOPE-SPECIFIC GOV-01 AUTHORIZATION RECORDED 2026-12-18 FOR PBPD/BPPE WORK PACKAGE; ARCHI P0.3/P0.4 DIRECTIONS CAPTURED 2026-12-20; OVERALL ROADMAP DRAFT / NOT FROZEN**

Schedule: **not committed**

Delivery Register: **32 active records; last confirmed read-back was 2026-12-17. Reconcile before using this count as current.**

This file is a traceable snapshot of the proposed phase structure. GOV-01 explicitly authorized the PBPD/BPPE work-package scope on 2026-12-18 and provided the ARCHI P0.3/P0.4 direction on 2026-12-20. Those directions do not freeze the entire roadmap. Product-wide P0 evidence gates and other phase work remain distinct.

## 2. Phase map

| Phase | Objective | Major scope | Exit dependency |
| --- | --- | --- | --- |
| **P0 — Product discovery, baseline and architecture** | Convert product intent into evidence-backed requirements before stack adoption | P0.1 user/workflow discovery; P0.2 hardware baseline; P0.3 technology/source/license evaluation; P0.4 BIM data architecture; P0.5 standards source/rights research; P0.6 PRD, architecture, ADRs, risks, and acceptance plan | P0.1–P0.6 evidence and exact GOV-01 decision; milestone P0.M0 |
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
4. **P0.4 — BIM data contracts:** define stable identity, spatial hierarchy, elements, properties, relationships, units, coordinates, serialization, and versioning; maintain explicit project-planning boundaries and references.
5. **P0.5 — Standards source and rights baseline:** identify official sources, jurisdiction, edition/status, applicability, and rights; separate source metadata from executable rules.
6. **P0.6 — PRD/architecture/ADR package:** reconcile evidence and alternatives, define the test plan and risks, and submit an exact revision for decision.
7. **P0.M0 — Product/architecture approval:** GOV-01 decides on the exact roadmap and architecture revision. A bounded work-package instruction is not approval of the complete baseline.
6. **P0.6 — PRD/architecture/ADR package:** reconcile evidence and alternatives; include BPPE, deterministic schedule/resource/cost intelligence, feasibility/scenario evaluation, typed Planning-to-BIM handoff and replanning contracts; define test plans, risks and professional review boundaries. The PBPD/BPPE work-package direction was authorized by GOV-01 on 2026-12-18; no duplicate approval is required for that same scope.
7. **P0.M0 — Product/architecture approval:** GOV-01 decides on the exact roadmap and architecture revision.

### Current P0 evidence disposition — 2026-12-20

- **P0.1:** discovery framework and user-provided WT-01 lifecycle exist; real project/user validation and the minimum permission-cleared source package remain pending.
- **P0.2:** GOV-01 declared an extreme-legacy challenge envelope: CPU below Intel Atom/Celeron class, RAM below 1 GB, no discrete/usable GPU acceleration, 1–2 GB storage, Windows. This is a target profile, not an inspected device or supported OS matrix. Exact CPU/ISA, RAM, storage meaning/type, Windows edition/build/architecture and graphics driver must be captured from a real device. Below-1-GB RAM is not a normal Windows 10/11 support profile. P0.2 remains NOT_DONE / DEVICE_EVIDENCE_PENDING / BENCHMARK_NOT_RUN.
- **P0.3:** preferred benchmark architecture is recorded in [ADR-ARCHI-001](../adr/ADR-ARCHI-001-TECHNOLOGY-STACK-BENCHMARK-BASELINE.md): Rust shared core; Slint Software Renderer desktop candidate (egui comparison); React/TypeScript/Vite web; Rust WASM for portable pure compute; SQLite desktop; IndexedDB browser; CPU-first desktop 2D and Canvas 2D web; truck vs OCCT B-rep comparison; optional IfcOpenShell adapter; optional Python intelligence services. This is PREFERRED_BENCHMARK_BASELINE only. Stack adoption, benchmark PASS, exact production dependency lock and final license/SBOM review are still pending P0.2 device/fixture evidence.
- **P0.4:** GOV-01 accepted the native BIM model direction v0.1. A machine-readable JSON Schema and positive/negative/semantic contract tests are present on the ARCHI P0.3/P0.4 review branch. Technical closure still requires successful exact-head CI, migration tests, full referential/cardinality checks and IFC mapping/loss fixtures.
- **P0.5:** standards source, jurisdiction, edition, applicability and redistribution rights evidence remain pending.
- **P0.6:** complete PRD/architecture/ADR/risk/acceptance package and revision reconciliation remain pending.
- **P0.M0:** NOT ACCEPTED. P1 product implementation remains gated.

The PBPD/BPPE contract/reference-kernel increment is authorized as a bounded P0 work package. It does not authorize or imply production application implementation, physical database selection, BIM engine selection, or the full P1 application baseline.

## 4. P0 → P1 mandatory entry gate

P1 product implementation may start only after all P0.1–P0.6 exit evidence is reconciled and GOV-01 accepts P0.M0 against one exact roadmap/architecture revision and evidence set. The decision binds the exact revision, scope and evidence digest. A document, schema test or successful prototype alone does not close P0.

## 5. Parallel isolated work lanes before P0.M0

Two lanes are allowed before the P0 gate, but neither is P1 implementation:

The PBPI reference prototype is a bounded technical experiment and contract proof. It is not the full application source baseline and does not authorize full P1 implementation or production technology adoption.
### A. Visual UX prototype — `EXPERIMENTAL_PROTOTYPE`

May explore desktop/web navigation, toolbars, project browser, property panels, viewport composition, beginner/advanced progressive disclosure and design tokens. Use synthetic data or permission-cleared fixtures. Keep a separate branch/revision. Do not establish production BIM persistence, adopt a geometry/IFC engine, or silently promote prototype code into the product baseline.

### B. Application evaluation / Mission Control — `EVALUATION_APP`

May build a separate PC/Web surface for repository/work-package status, evidence freshness, blockers, benchmark results and P0/P1 gate status. It is read-only by default. It must distinguish proposed, implemented, tested, verified and accepted, link to source revisions, and must not mutate canonical roadmap statuses merely because a visualization exists.

Both lanes remain isolated from the P1 product baseline. Their existence does not satisfy P0 acceptance or count as delivered BIM authoring capability.

## 6. Stop conditions

Stop or return to the relevant evidence owner when:

- project source permissions, source provenance, or rights are unknown;
- hardware or benchmark conditions are not reproducible;
- architecture alternatives have not been compared where the decision materially affects the system;
- BIM identity, units, coordinate, or data ownership contracts are ambiguous;
- standards applicability or redistribution rights are unclear;
- a task's authorization, scope, source revision, or evidence has changed;
- a required test or acceptance oracle is unavailable.

Use UNKNOWN, NOT_RUN, NOT_MEASURED, BLOCKED, or NOT_APPLICABLE rather than fabricating values.

## 7. Milestone semantics and schedule

P0.M0 is the product/architecture baseline approval milestone. P1.M1 is the local BIM foundation offline acceptance milestone. A milestone becomes Accepted only after its stated evidence and authorized acceptance decision are recorded in Notion and linked to exact GitHub artifacts.

No delivery dates, durations or velocity claims are added without measured evidence and approval.

## PBPD/BPPE implementation increment (scope-specific)

GOV-01 authorization: 2026-12-18, explicitly directed scope. Architecture and delivery contract: [Project Brief & Planning Intelligence System](https://app.notion.com/p/43a99868397f812096c3eeec1943cc47).

| Work package | Scope | Initial acceptance evidence |
| --- | --- | --- |
| PBPD-01 / P0.4.1 | Logical project-planning data model and provenance | Versioned JSON Schema contracts, meta-schema validation and negative tests; physical DB remains unselected |
| BPPE-01 / P0.4.2 | Brief-to-plan compiler contract, WT-01 mapping, WBS and dependency graph | Source-bound claims, unknown/contradiction handling and DAG validation fixtures |
| SRCI-01..03 / P0.4.3 | Schedule, resource-capacity and cost reference kernels | Deterministic CPM/resource/cost tests with explicit assumptions and limits |
| P2B-01 / P0.4.4 | Typed Planning-to-BIM work package and execution receipt | Exact revision/digest/idempotency binding and negative tests; actual BIM adapter remains unselected |

The initial repository increment is a provider-neutral contract/reference implementation, not a production PBPD service, fully automatic natural-language planner, production schedule/resource optimizer, market-price feed or BIM authoring integration.


## Architecture Intelligence implementation evidence addendum — 2026-12-28

This is an implementation addendum within the existing P0.6 architecture, ADR,
risk and acceptance-plan scope. It creates no new canonical roadmap ID, milestone,
Delivery Register record, governance plane or approval authority.

**Current implementation reference:** [PR #28](https://github.com/hsaidno-cpu/BIM-SALABIM/pull/28), merged as
`22617bd50789fd2d092707ce84b08319b26e6069384c4166346f742c9a6e3e46`.
The exact tested head was
`cd5d5ab7ee615718f3af22e36f6684dd199e3d6711a9ba3e06bf39a4ec19a034`;
the merge commit contains the same tree.

### Evidence achieved

- Architecture graph assessor: schema, ownership, boundary, cycle and bounded-impact checks; no mutation or automatic status promotion.
- Source-to-architecture verification: 14/14 ARCHI and 13/13 SYSDEV source objects verified against exact Git blobs, source revision and byte length.
- ARCHI/AEC reference workflows: 64 tests PASS across native BIM domain contracts, project-planning reference kernels and geometry-mode/lineage reference tests.
- SYSDEV/SWE reference workflow: 92 regression tests PASS; KM-04 typed contracts and KM-05 exact-revision read-only inspection PASS.
- SYSDEV package migration: 5 tests PASS.
- Security assurance: Bandit, pip-audit and CodeQL workflows PASS.
- Machine-readable CI receipt: PASS, SHA-256
  `304cd996ca4fd4bd9d240d5c7a6fc21dfa63c016a385b7bbd87acb04409cecf2`.
- Evidence artifact: [GitHub Actions run 52327537207](https://github.com/hsaidno-cpu/BIM-SALABIM/actions/runs/52327537207), artifact ID `18063657020`, SHA-256
  `93f298b471e355dbf2364b2a478eb576532475724ef2323359f3ccb5f9de9b34`.

### Capability lifecycle disposition

The recorded lifecycle state in [architecture-intelligence-lifecycle.v0.1.0.json](../architecture/architecture-intelligence-lifecycle.v0.1.0.json) is:

| Axis | State |
| --- | --- |
| Stage | `stage_1` — Read-only Intelligence |
| Development maturity | `TESTED` |
| Evidence confidence | `TEST_VERIFIED` |
| Authorization scope | `INTERNAL_TEST` |
| Deployment state | `ISOLATED` |
| Environment | `VALIDATION` |

These axes are deliberately independent. The result is not `INDEPENDENTLY_VERIFIED`,
`FIELD_VALIDATED`, `AVAILABLE`, `ACTIVE` or `PRODUCTION`.

### Remaining acceptance gates

1. Independent technical review of the merged implementation and exact commit. PR #28 currently has no review submissions recorded; the implementer does not self-approve.
2. Separate ARCHI/AEC and SYSDEV/SWE domain-owner acceptance.
3. Native application/plugin-host invocation, including runtime inputs/outputs, receipt read-back and failure/recovery behavior. GitHub Actions runner execution is not product-host invocation.
4. Refresh or extend the graph only when source changes or the independent reviewer identifies a missing structural relationship. The current snapshots are manually curated and source-byte verified, not automatically discovered or proven complete.

**Roadmap boundary:** the overall roadmap remains `FBIM-RM-0.1.0-DRAFT`, P0 approval remains pending and P0.M0 is not accepted. This addendum does not close the full P0 baseline, start P1, adopt a production geometry kernel or authorize release/deployment.
