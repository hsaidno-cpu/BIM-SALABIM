# OHPI-SYSDEV — Open-Horizon 12-Domain Intelligence Adaptation

**Document:** Architecture adaptation specification
**Version:** 0.2.0
**Status:** Adopted sequencing baseline and plugin behaviour contract; runtime capability not verified
**Product:** BIM-SALABIM Sysdev
**Canonical package:** `bim-salabim-sysdev@0.2.0`
**Baseline:** `ebcab4c02c7801c64a11c6994dee612f74d90b10c4563a060ca9f2e1324061a5`
**Source lineage:** BSA Open-Horizon Architecture v0.1.0; BSA 12 Intelligence Domains Comparative Report v1.0.0; Universal Engineering Intelligence Core & Domain Acceptance Contract v0.1.0; Federated Domain Products & Collective Intelligence Architecture v0.1.0.

## 1. Purpose and decision

OHPI-SYSDEV adapts BSA's Open-Horizon 12-domain intelligence horizon to the specific problem space of software and systems engineering. It gives SYSDEV a structured way to discover, evaluate, compose, verify and evolve engineering capabilities as technologies and needs change.

The 12 domains are **intelligence coverage domains**, not 12 new products, 12 master agents, 12 skill routers, or 12 delivery commitments. Their identity and traceability to the BSA source taxonomy are retained, while their objects, methods, contracts, examples and acceptance oracles are translated into SWE/SYS.

The intended outcome is an open-ended engineering intelligence horizon with bounded, evidence-backed capability activation. Domain breadth must never be mistaken for implementation maturity.

### Core doctrine

- Explore without artificial limits; engineer with verifiable evidence.
- Preserve domain semantics and domain-owned acceptance oracles.
- Route to the smallest sufficient skill/capability set.
- Reuse existing capabilities before creating new ones.
- No capability is executable merely because it is documented, installed or discoverable.
- Preserve provenance, failed experiments, negative findings and recoverable value.
- A recommendation is not authorization; execution is not verification; verification is not acceptance.

## 2. Architectural placement

OHPI-SYSDEV is a **domain-intelligence overlay inside the existing canonical Sysdev product**, not a new control plane.

| Existing layer / authority | OHPI-SYSDEV relationship |
|---|---|
| BSA shared platform direction | Supplies the Open-Horizon doctrine and common extension direction. Shared platform implementation remains separately evidenced. |
| Universal Engineering Intelligence Core (UEI Core) | Supplies shared intent, source/knowledge context, requirements, architecture, capability routing and evidence-envelope concepts. |
| SYSDEV Domain Pack | Owns the SWE/SYS domain payloads, domain profiles, specialist methods and domain-specific acceptance oracles. |
| OHPI-SYSDEV 12 domains | Classifies engineering concerns and selects the relevant domain reasoning context. It does not own execution authority. |
| Existing skill families | Supply implementation of reasoning/workflow capabilities. Domain profiles compose these families; they do not duplicate them. |
| HSAR Capability Registry | Remains the capability identity, contract, lifecycle and evidence registry when the required contract is accepted. This reference map is not a second registry. |
| BSO-00 | Remains the sole SYSDEV product-local master router. It selects one or more OHPI domain profiles and existing skills. |
| AEDC-01 | Remains an in-task decision capability. It is not a domain router, scheduler, master orchestrator, Action Ledger or approval authority. |
| MREP-07 | Remains a specialist HSMART–HSO merger-readiness profile; it consumes relevant domains and AEDC without forcing a merger. |
| HSMART / HSO | Remain separate external ecosystem authorities. HSO retains the accepted ecosystem orchestration and canonical Action Ledger boundary. |
| GOV-01 | Remains the human approval authority. No OHPI domain can grant or broaden approval. |

### One-routing rule

The request flow is:

`User Intent → BSO-00 → Relevant OHPI Domain Profile(s) → Existing Skill Families → Domain Oracle / VER-08 → Evidence & Decision Handoff`

BSO-00 alone performs product-local routing. Domain profiles are declarative routing context and acceptance contracts, not independent agents that compete for top-level control.

## 3. Adaptation of the 12 BSA domains to SYSDEV

The source domain identity is retained in the first column. The SYSDEV interpretation is a semantic adaptation, not a literal copy of AEC workflows.

| ID | BSA source domain | SYSDEV domain adaptation | Primary responsibility |
|---|---|---|---|
| OHPI-SD-01 | Architectural Intelligence | Software & Systems Architecture Intelligence | System context, decomposition, architecture alternatives, quality attributes, ADRs, modularity and evolution boundaries. |
| OHPI-SD-02 | Structural Intelligence | Systems Integrity & Correctness Intelligence | Program/system invariants, state integrity, concurrency, consistency, correctness boundaries, failure modes and recovery safety. |
| OHPI-SD-03 | MEP Intelligence | Integration & Interface Intelligence | API, schema, event, service, database, protocol and connector composition; compatibility and contract boundaries. |
| OHPI-SD-04 | Environmental Intelligence | Engineering Environment & Context Intelligence | OS/runtime/provider context, local/remote/cloud, network, configuration, data classification, trust zones and operational constraints. |
| OHPI-SD-05 | Material Science Intelligence | Technology, Component & Dependency Intelligence | Languages, frameworks, libraries, databases, models, packages, vendors and components evaluated by fit, provenance, rights, lifecycle and risk. |
| OHPI-SD-06 | Manufacturing Intelligence | Build, Integration & Release Engineering Intelligence | Source-to-artifact transformation, compiler/build systems, CI, packaging, SBOM, provenance, release, upgrade and rollback. |
| OHPI-SD-07 | Construction Intelligence | Engineering Delivery & Change Intelligence | Requirement decomposition, work packages, implementation planning, bounded change, sequencing, review, delivery and acceptance preparation. |
| OHPI-SD-08 | Infrastructure Intelligence | Platform & Distributed Infrastructure Intelligence | Compute, cloud, containers, storage, network, orchestration, infrastructure-as-code, capacity and distributed-system topology. |
| OHPI-SD-09 | Simulation Intelligence | Modeling, Simulation & Verification Intelligence | Formal models, dry runs, test scenarios, model checking, fault injection, chaos, performance/load and scenario analysis. |
| OHPI-SD-10 | Financial Intelligence | Engineering Economics & Resource Intelligence | TCO, FinOps, licensing economics, cloud/compute/storage cost, capacity budgets, effort trade-offs and value efficiency. |
| OHPI-SD-11 | Operational Intelligence | Operations, Reliability & Service Intelligence | Observability, SLI/SLO, incident handling, maintenance, service lifecycle, capacity, backup, restore and disaster recovery. |
| OHPI-SD-12 | Regenerative Intelligence | Regenerative Engineering & Evolution Intelligence | Modernization, refactoring, migration, reuse, deprecation, recovery, non-destructive learning and continuous value regeneration. |

### Domain detail and acceptance ownership

#### OHPI-SD-01 — Software & Systems Architecture Intelligence
**Covers:** product/system context, bounded contexts, architecture styles, component boundaries, data ownership, interface design, ADR alternatives, architectural fitness, technical debt and evolution strategy.
**Outputs:** system context map, component/dependency model, architecture proposal, ADR, NFR map, risk/assumption register.
**Acceptance:** architecture decisions are traceable to requirements; boundaries and ownership are explicit; quality attributes are testable; prohibited coupling and unresolved assumptions are visible.

#### OHPI-SD-02 — Systems Integrity & Correctness Intelligence
**Covers:** state machines, data integrity, invariants, concurrency, distributed consistency, transactional boundaries, ordering, replay, idempotency, race conditions and fault containment.
**Outputs:** invariant catalogue, state/event model, consistency model, failure-mode analysis, data-integrity and recovery conditions.
**Acceptance:** contract/state/property/fuzz tests; concurrency and fault-injection evidence; migration invariants; no silent partial success or duplicate side effects.

#### OHPI-SD-03 — Integration & Interface Intelligence
**Covers:** API and schema design, event envelopes, service boundaries, database and protocol integration, versioning, compatibility, adapters, pagination, retry and idempotency.
**Outputs:** interface contracts, schema fixtures, compatibility matrix, producer/consumer map, adapter contract and handoff requirements.
**Acceptance:** contract tests, consumer compatibility, negative schema tests, duplicate/replay tests, bounded retry and exact read-back.

#### OHPI-SD-04 — Engineering Environment & Context Intelligence
**Covers:** operating systems, language/runtime versions, local/desktop/cloud/browser execution, network and storage context, environment configuration, data residency/classification, trust zones and deployment constraints.
**Outputs:** environment profile, reproducibility manifest, compatibility statement, trust-boundary map and context limitations.
**Acceptance:** clean-environment reproduction, version/config pinning, least-privilege checks, network/filesystem boundary tests and explicit unsupported-context reporting.

#### OHPI-SD-05 — Technology, Component & Dependency Intelligence
**Covers:** language/framework/library/database/model/provider evaluation; dependency health; license and provenance; vulnerability posture; maintenance horizon; performance and resource suitability; substitution and exit cost.
**Outputs:** technology decision record, dependency graph, provenance/license record, SBOM input, replacement/compatibility plan and lifecycle assessment.
**Acceptance:** pinned proof-of-concept, license/security scan, compatibility checks, source/provenance read-back, maintenance-risk disclosure and reproducible comparison.

#### OHPI-SD-06 — Build, Integration & Release Engineering Intelligence
**Covers:** build graph, compiler/toolchain, CI pipelines, tests, packaging, artifact identity, SBOM, provenance/attestation, signing, release channels, upgrade/deprecation and rollback.
**Outputs:** reproducible build definition, pipeline contract, artifact manifest, release record, migration/rollback plan.
**Acceptance:** exact-SHA build and tests, clean-checkout reproduction, artifact digest/provenance, secret scanning, rollback or forward-recovery test and release read-back.

#### OHPI-SD-07 — Engineering Delivery & Change Intelligence
**Covers:** intent-to-requirement translation, work decomposition, dependency-aware planning, bounded implementation, change impact, PR/review flow, delivery readiness and acceptance evidence.
**Outputs:** traceable work packages, change plan, dependency graph, acceptance criteria, change-set summary and handoff record.
**Acceptance:** every work item links to requirements and source; scope is enforced; partial completion is visible; only evidenced work advances status; approval and acceptance remain distinct.

#### OHPI-SD-08 — Platform & Distributed Infrastructure Intelligence
**Covers:** compute, cloud, container/runtime topology, networks, identity, storage, queues, service discovery, orchestration, infrastructure-as-code, scaling and resilience.
**Outputs:** deployment/topology model, infrastructure contract, threat/trust-zone map, capacity/resource budget and recovery topology.
**Acceptance:** infrastructure/contract conformance, least privilege, load/resource limits, fault isolation, restore/recovery drills and named-environment evidence.

#### OHPI-SD-09 — Modeling, Simulation & Verification Intelligence
**Covers:** formal/state models, test doubles, simulation, dry-run plans, property/fuzz tests, fault injection, chaos experiments, performance/load models and scenario analysis.
**Outputs:** model/fixture set, scenario plan, test oracle, simulation assumptions, result and limitation report.
**Acceptance:** ground truth and oracle are explicit; inputs/toolchain/seed are pinned where relevant; negative cases exist; simulation limits are stated; simulated outcomes are not represented as production field evidence.

#### OHPI-SD-10 — Engineering Economics & Resource Intelligence
**Covers:** total cost of ownership, cloud/FinOps, compute/storage/network budgets, license/subscription cost, engineering effort, capacity, opportunity cost and value/effort trade-offs.
**Outputs:** cost model, assumption register, resource envelope, scenario comparison and value hypothesis.
**Acceptance:** source/date/region/currency and workload basis are recorded; measured versus estimated values are separated; resource budgets are testable; no false precision or unsupported ROI claim.

#### OHPI-SD-11 — Operations, Reliability & Service Intelligence
**Covers:** logs/metrics/traces, incident diagnosis, SLI/SLO/availability, alerting, capacity, backup/restore, maintenance, service ownership, operational readiness and disaster recovery.
**Outputs:** observability contract, runbook, SLO proposal, incident/recovery report and operational risk register.
**Acceptance:** trace continuity, fault/incident exercise, backup-restore proof, SLO measurement, actionable diagnostic evidence and secret/privacy-safe logging.

#### OHPI-SD-12 — Regenerative Engineering & Evolution Intelligence
**Covers:** legacy reconstruction, modernization, refactoring, migration, reuse, compatibility shims, deprecation, salvage, rollback/reapply, preservation of failures and CVR.
**Outputs:** source/asset lineage, transformation map, migration/recovery plan, successor capability proposal and retained negative-knowledge record.
**Acceptance:** original lineage remains inspectable; transformations are repeatable or have explicit forward recovery; data/behavior invariants are preserved; failed/deferred paths retain reusable evidence; unsafe or unlawful material is not retained in usable form.

## 4. Skill-family integration map

The domains reuse existing canonical skill families. This is deliberately many-to-many; a skill family may support several domains, and a domain may need several skill families.

| Existing skill family | OHPI domain contribution |
|---|---|
| BSO-00 | Sole top-level route selection and composition across all 12 domains. |
| SRC-01 | Source, repository, dependency and provenance intelligence across all relevant domains. |
| ENG-02 | Engineering environment, tooling, code/CI/security anatomy and technical reconnaissance. |
| CTR-03 | Interface, event, action, authorization, execution receipt and evidence contracts; especially SD-02/03/04/06/08/11. |
| REQ-04 | Requirement, acceptance criteria, dependency, eligibility and priority reasoning; especially SD-01/03/07/10. |
| SYSDEV-05 | Specialist architecture, code/API, service/event, data/migration, infrastructure, reliability and lifecycle engineering; especially SD-01/02/03/04/05/08/11/12. |
| FLO-06 | Technology and open-source reuse, license/provenance, maintenance and substitution; especially SD-05/06/10/12. |
| EXE-07 | Bounded execution and operational handoffs; especially SD-06/07/08/11/12, subject to execution authorization. |
| VER-08 | Domain oracle, exact-SHA verification, reproducibility, independent review, provenance and acceptance evidence across all domains. |
| SYN-09 | Reconciliation, lifecycle, failure/value preservation and knowledge evolution; especially SD-06/07/11/12. |
| AEDC-01 | In-task interpretation, scope/consequence decisions, bounded planning, recovery and escalation; never a top-level router or authority. |
| MREP-07 | Specialized HSMART–HSO merger-readiness work using relevant domains; no merger authorization. |

### Cross-cutting disciplines

- **AIE** supports AI models, datasets, prompts, retrieval, agents, tool/MCP integration, evaluation, safety and inference cost across relevant domains. It is not automatically a thirteenth SYSDEV domain or another product-local master router.
- **ECO** handles controlled interoperability with external systems and ecosystems through explicit adapters/contracts. It does not take ownership of external control planes.
- **SWE and SYS** remain separate acceptance-oracle families. A passing software test is not proof of distributed-system correctness.

## 5. Open Capability Contract and four status axes

Each future OHPI capability must reuse the Open Capability Contract direction and HSAR ownership. At minimum it binds:

- Stable Capability ID and contract/implementation versions.
- Domain ID(s), owner domain/system and responsible component.
- Supported/unsupported tasks and context.
- Typed inputs/outputs, schemas, preconditions and postconditions.
- Dependencies, execution profile, permissions and resource budgets.
- Risk class, determinism/tolerances and failure behavior.
- Evidence requirements, verification suite and domain acceptance oracle.
- Provenance, license/SBOM/source lineage and compatibility.
- Limitations, revalidation triggers and migration/recovery path.

Capability state remains orthogonal across four axes:

1. **Development maturity:** HYPOTHESIS → MODELED → PROTOTYPE → IMPLEMENTED → TESTED.
2. **Evidence confidence:** NONE → SOURCE_SUPPORTED → TEST_VERIFIED → INDEPENDENTLY_VERIFIED → FIELD_VALIDATED.
3. **Authorization scope:** NONE → RESEARCH_ONLY → INTERNAL_TEST → LIMITED_PILOT → APPROVED_FOR_SCOPE.
4. **Deployment state:** ISOLATED → STAGED → AVAILABLE → ACTIVE → SUSPENDED/RETIRED.

A capability may be implemented, narrowly tested, research-only and isolated at the same time. These axes must not be flattened into one maturity badge.

## 6. Exploration, validation and production

| Environment | SYSDEV use | Boundary |
|---|---|---|
| EXPLORATION | Repository research, architecture options, candidate libraries, prototypes and synthetic test data | No implicit trust, canonical writes, approval or production readiness. |
| VALIDATION | Pinned toolchains, domain fixtures, CI, contract tests, security/fault tests and independent review | Passing a fixture proves only its declared scope. |
| PRODUCTION | Approved runtime/workflows with least privilege, observability, version pinning, recovery and audit | No unreviewed capability, implicit privilege or autonomous scope expansion. |

Promotion between environments is an evidenced and authorized state transition, not a copy or UI toggle.

## 7. Integration into the existing SYSDEV roadmap

OHPI-SYSDEV is a **roadmap overlay**, not a replacement for KM-00…KM-13, MS-00…MS-11, or the main BIM-SALABIM delivery identifiers.

| Open-Horizon phase concept | SYSDEV mapping | Required SYSDEV outcome |
|---|---|---|
| OH-0 Architecture & Contract Hardening | KM-04 / MS-04 | Freeze domain ownership, common envelopes, 12 domain contracts, schema/version and no-duplicate-authority rules. |
| OH-1 Capability Registry | KM-04 / KM-05; HSAR | Reuse HSAR Capability Registry. Map domain profiles to capability IDs and contracts; do not build a parallel registry. |
| OH-2 Execution & Isolation | KM-06 / KM-07 / KM-08 | Bind providers, sandbox, adapter permissions, resource budgets, receipts and recovery to domain contracts. |
| OH-3 First deep pilot | KM-05 first as read-only; later KM-11 bounded execution | Prove one vertical slice across selected domains, not all 12 simultaneously. |
| OH-4 Engineering Intelligence | KM-05 / KM-09 | Provide evidence-backed technical decisions and recommendations with the correct SWE/SYS/AIE oracle. |
| OH-5 Documentation & Cost | KM-09 / KM-10 | Generate ADRs, change reports, SBOM/dependency records, operational docs and cost/resource evidence from pinned revisions. |
| OH-6 Cross-Domain Composition | KM-11 / KM-13 and Cross-Synch | Reuse only compatible capabilities and require recipient-domain acceptance. |
| OH-7 Continuous Capability Evolution | KM-13 | Discover → analyze → model → test → verify → authorize → deploy/observe → learn/evolve with lineage. |

### Progressive implementation priority

**First read-only vertical slice:** SD-01 Architecture, SD-03 Integration & Interface, SD-04 Environment & Context, SD-05 Technology/Dependency, and SD-07 Engineering Delivery. SD-02 and SD-09 supply correctness and validation gates. This proves the request-to-source-to-requirement-to-architecture-to-plan path without repository mutation.

**Operational MVP foundation:** extend to SD-06 Build/Release, SD-08 Infrastructure, SD-11 Operations/Reliability and SD-10 Engineering Economics where resource/cost decisions are part of the chosen workload.

**Continuous evolution:** develop SD-12 progressively. Its full modernization/evolution intelligence may mature after MVP, but non-destructive preservation, lineage and failure retention are mandatory from the beginning.

No calendar schedule or percentage is implied. Domain priority is a dependency and evidence decision, not a declaration that lower-priority domains are irrelevant.

## 8. Minimum acceptance tests

The companion `acceptance-matrix.md` defines the proposed test IDs. At minimum, SYSDEV must prove:

- A request can be mapped to the smallest sufficient set of domains and existing skills.
- No domain profile can invoke a capability outside its declared scope.
- The 12 domain contracts remain independently versioned and retain SWE/SYS oracle ownership.
- Incompatible API/schema/technology/provider combinations fail closed.
- Runtime/environment, license, provenance, security and resource limits are checked before use.
- Build artifacts and results bind to exact source, toolchain, configuration and dependency versions.
- Simulation/test evidence is not mislabeled as field/production validation.
- Cost/resource estimates disclose basis, source, freshness and uncertainty.
- Operational results have traceable telemetry, incident and recovery evidence.
- Regenerative changes preserve source lineage, failure evidence and recoverability.
- Cross-domain transfer requires recipient-domain fixtures and acceptance.
- No status axis implies another; discovery/install/registration does not imply authorization or activation.

## 9. Resource proportionality and composition

Open-Horizon does not mean every domain is loaded for every task. BSO-00 should select the smallest sufficient domain set based on task intent, risk, evidence, dependencies, resource budget and authorization.

Use deterministic tools for deterministic correctness. Use local/low-resource execution when it is suitable for privacy, latency, offline operation and budget. Use remote/cloud providers only when workload and data policy justify them. Load specialist capability modules on demand and cache only with versioned keys and invalidation.

Cross-domain composition is allowed only when producer outputs satisfy consumer inputs, assumptions/units/semantics match, permissions and budgets allow the handoff, and the receiving domain's acceptance oracle passes.

## 10. Open-Horizon doctrine mapped to SYSDEV

| BSA doctrine | Binding SYSDEV interpretation |
|---|---|
| OH-01 Open Capability Contract | Every SYSDEV capability uses a versioned, typed and machine-readable contract before trusted activation. |
| OH-02 Domain Independence | Each OHPI domain owns its semantics, constraints and acceptance oracle. |
| OH-03 Composable Intelligence | Domain profiles can compose only compatible existing capabilities with recipient-side tests. |
| OH-04 Evidence-Bound Evolution | Every change binds lineage, version, evidence, decision and invalidation relationships. |
| OH-05 Isolated Execution | Untrusted code, package, agent and provider work inside explicit permissions/resource limits. |
| OH-06 Non-Destructive Extensibility | Unknown data, prior revisions, useful failures and transformation lineage are retained without retaining unsafe/unlawful raw material. |
| OH-07 Proportional Complexity | Route only needed profiles/capabilities and use the smallest sufficient runtime/resource envelope. |

## 11. Explicit non-claims and governance

This document establishes an architecture adaptation and reference taxonomy only. It does **not** prove:
- twelve deployed domain agents or runtime engines;
- twelve new active skills or subskill families;
- a new capability registry, orchestration layer, scheduler, Action Ledger or approval system;
- production invocation, sandbox, adapter, telemetry, simulation or automated recovery;
- capability verification, field validation or Operational MVP acceptance.

The canonical package remains `bim-salabim-sysdev@0.2.0`. BSO-00 remains the sole top-level product router. Existing skill count and manifest are unchanged by this reference overlay.

Canonical governance, permissions and approval authority remain unchanged. Any future package/runtime/permission/deployment mutation follows its existing scoped authorization boundary. Notion stores the architecture, requirements, decisions, roadmap and evidence index; GitHub stores source, schemas, tests, PRs and exact revision evidence.

## 12. Adopted sequencing and plugin integration

The three-stage sequence is adopted as the OHPI-SYSDEV baseline on 20 December 2026:

1. **Read-only Intelligence:** SD-01/03/04/05/07 primary; SD-02/09 guardrails. Prove instruction-to-source-to-requirement-to-architecture-to-plan with no repository mutation.
2. **Operational Engineering:** SD-06/08/11 as workload requires; SD-10 conditional for material cost/resource decisions. Execute only in named, isolated, controlled environments.
3. **Continuous Evolution:** SD-12 progressively for modernization, reconstruction, migration, reuse, deprecation and CVR. Preserve lineage and failure knowledge from Stage I.

The plugin behaviour contract is defined in stage-sequencing.md; domain, stage, skill and oracle composition is in domain-map.json. BSO-00 is the only top-level router and composes the existing 12 skill families / 77 subskills. No extra skill, agent, registry, Action Ledger or roadmap is introduced.

The plugin instruction layer, domain contracts, skill-family guidance, entry prompts and package contract tests now include the sequence. These artifacts do not prove host-invoked runtime, isolated execution, production operation or domain acceptance.

## 13. Next evidence gates

1. Pass package validation and OHPI domain-contract tests at the exact PR head.
2. Complete KM-04 / MS-04 with schema/fixture/oracle review and independent technical acceptance.
3. Execute the KM-05 read-only vertical slice on a real repository and prove identical pre/post repository state.
4. Keep Stage-II/III capability statements NOT_RUN or NOT_VERIFIED until exact-environment evidence exists.
