# Project Brief & Planning Intelligence System (PBPI) v0.1

**Product:** BIM-SALABIM  
**Work-package reference:** `BSB-PBPI-WP-001` (package-local identifier; not a canonical Delivery Register ID)  
**Authority:** GOV-01 direct instruction, 18 December 2026 (Asia/Makassar)  
**Disposition:** `GOV-01 DIRECTED / REFERENCE PROTOTYPE IMPLEMENTED / PRODUCT BASELINE NOT ACCEPTED`  
**Related source baseline:** `FBIM-RM-0.1.0-DRAFT`; WT-01 `USER_PROVIDED / FIELD_VALIDATION_PENDING`  
**Repository base:** `hsaidno-cpu/BIM-SALABIM` main at `e659c1db4b6dcee5da6d53a4eb1878ead224bbbfef9219c3fdd23312dd57d8ee` at work-package preparation.

## 1. Product outcome

A user starts with an idea, conversation, drawing, sketch, photo, PDF, voice note or project source package. BIM-SALABIM must turn those inputs into an inspectable project brief, a traceable requirement/constraint model, a project-specific WBS and workflow, dependency graph, milestones, schedule/resource/cost scenarios and finally typed BIM change proposals. The user should not need to manually invent the entire project plan before BIM-SALABIM can help.

The system must not turn incomplete information into fabricated certainty. Unknown values remain unknown; assumptions remain labelled and reviewable; schedule/cost/resource forecasts require source-backed estimates.

## 2. Component boundaries

| Component | Owns | Does not own |
|---|---|---|
| AIIL multimodal intake | Capture source artifacts, interpret intent and produce typed candidate brief data with provenance | Project truth, deterministic engineering calculations, final acceptance |
| Intent & Requirement Compiler | Normalize goals, requirements, constraints, assumptions, contradictions and missing information | Final professional interpretation or approval |
| **PBPD — Project Brief & Planning Database** | Project identity/revisions, brief, stakeholders, requirements, constraints, assumptions, design alternatives, WBS, dependencies, milestones, resource/cost/risk registers, deliverables, decisions and evidence links | BIM object geometry authority, platform Action Ledger, HSO orchestration |
| **BPPE — Brief-to-Project Planning Engine** | Compile normalized brief into project-specific work packages, tasks, dependencies and milestones; replan when inputs change | Arbitrary shell/CAD code generation, direct authoritative model writes |
| Schedule Intelligence | Relative schedule scenarios, dependency-aware CPM calculations, critical path and forecast ranges | Committed calendar dates before calendars, holidays, resources and project baseline are known |
| Resource Intelligence | Resource demand, declared capacity, overlap and bottleneck assessment | Assumed availability or unverified labor/equipment capacity |
| Cost Intelligence | Quantity/rate-based estimates with currency, region, date and source lineage | Market-price truth without a verified source; professional cost certification |
| BIM-IR & Planning-to-BIM Gateway | Typed, versioned proposed model changes, preflight checks, revision guard, idempotency and execution receipt contract | Direct AI write to authoritative BIM project files |
| BIM authoring adapter | Deterministic application-specific model operations and adapter-native validation | Project planning or independent verification |
| DCE | Distributed job dispatch, worker lifecycle and execution receipts where needed | A second project authority or duplicate HSO Action Ledger |
| Verification layer | Independent checks, validation reports and evidence dispositions | Self-acceptance by the planning engine or BIM adapter |

Notion remains authoritative for product requirements, roadmap and delivery state. GitHub is authoritative for source, schemas, tests and CI evidence. The runtime PBPD instance belongs to a BIM-SALABIM project container/database; it must not be duplicated as a second canonical project database in Notion.

## 3. End-to-end flow

1. **Capture:** retain original artifacts, source locator, content digest where available, permission state, modality and capture time.
2. **Interpret:** AIIL produces candidate intent and extracted facts. Each fact is marked `USER_PROVIDED`, `OBSERVED`, `SOURCE_VERIFIED`, `INFERRED`, `ASSUMPTION`, `UNKNOWN` or `CONTRADICTED`.
3. **Clarify:** identify missing values, incompatible requirements, hard/soft/contractual/regulatory constraints and decision authority. Ask only questions that materially alter scope, safety, feasibility or cost.
4. **Normalize:** create a versioned brief, requirements, constraints, assumptions, stakeholder/site context and design alternatives.
5. **Compile:** BPPE generates WBS/work packages, task graph, inputs/outputs, milestones, acceptance criteria and evidence requirements from reviewed workflow templates and project-specific scope.
6. **Evaluate:** run dependency checks, schedule scenarios, resource-capacity checks, cost calculations and risk analysis. Preserve estimates as ranges with basis/confidence and source links.
7. **Review and baseline:** the relevant project owner reviews the brief, stage scope, assumptions, alternatives and plan. Product-level GOV-01 authority is not a substitute for a client's project authority or a qualified engineer's professional sign-off.
8. **Prepare BIM-IR:** generate a constrained change proposal bound to project ID, plan digest and target model revision. No raw prompt becomes arbitrary script, CAD macro or direct IFC write.
9. **Execute through adapter:** preflight authorization, model revision, scope, capability and idempotency. The adapter returns a receipt; no adapter means `NOT_DISPATCHED`.
10. **Verify and replan:** check generated model/deliverables against domain-specific oracles. A material change creates a new plan/project revision and marks dependent outputs stale until regenerated and rechecked.

## 4. PBPD logical data model

The reference schema is in `prototypes/project-planning-intelligence/migrations/001_initial.sql`; JSON contracts are in `prototypes/project-planning-intelligence/schemas/`.

| Register/entity | Minimum information |
|---|---|
| Project Registry | Stable project ID, type, owner context, current revision and lifecycle status |
| Brief Revisions | Raw/normalized brief, source refs, interpreter identity/version and content digest |
| Stakeholder Register | Role, decision scope, relationship to project and consent/handling state |
| Requirement Register | Stable ID, category, priority, statement, source, evidence state and acceptance condition |
| Constraint Register | Hard/soft/contractual/regulatory class, value/unit, source and validation state |
| Assumption Register | Statement, impact, confidence, validation owner/state and source refs |
| Site & Context Register | Location, jurisdiction, coordinate reference, units, site/survey sources and evidence state |
| Design Alternative Register | Revision, option, requirement trace, trade-offs and disposition |
| WBS / Workflow Register | Hierarchy, stage, task, discipline, scope state, inputs, outputs and acceptance criteria |
| Dependency Graph | Predecessor/successor, dependency type, lag and cycle validation |
| Milestone Register | Exit criteria, required evidence, reviewer disposition and linked tasks |
| Schedule Register | Duration ranges, calendars, scenarios, critical path, forecast basis and snapshot digest |
| Resource Register | Resource type, skill/equipment, declared capacity, availability, unit and evidence |
| Cost Register | Quantity, unit, rate, currency, regional basis, price date, source and confidence |
| Risk & Issue Register | Risk/issue, likelihood, impact, mitigation, owner role and status |
| Standards Applicability | Jurisdiction, issuer, exact standard/edition, official locator, rights and applicability state |
| Deliverable Register | Artifact, revision, source model revision, digest, validation and acceptance state |
| Decision Register | Decision, rationale, authority role, linked approval receipt reference and evidence |
| Evidence Register | Locator, digest, source authority, timestamp, evidence state and reviewer disposition |
| Planning / Execution Receipts | Planning run, input digest, engine/template version, adapter, idempotency key, exact baseline and output digest |

Every project-derived record must be bound to `project_id`, project revision and source lineage. Immutable evidence and decision history are retained; corrections create new revisions rather than silently overwriting historical facts.

## 5. BPPE and planning rules

- A workflow template proposes a reusable process; only explicit project scope determines which stages are `IN_SCOPE`, `OUT_OF_SCOPE` or `UNCONFIRMED`.
- A task needs stable identity, WBS code, discipline, inputs, outputs, predecessors, deliverables, acceptance criteria, requirement links and evidence needs.
- Dependency graph validation rejects unknown predecessors and cycles; an `IN_SCOPE` task cannot depend on an unconfirmed/out-of-scope task.
- AI may propose task decomposition. Deterministic validators check structure, IDs, dependency integrity and contract completeness.
- Missing tasks, scope decisions or information block schedule commitment rather than being silently filled by templates.
- Replanning is revisioned. The impact engine identifies directly affected tasks and downstream dependants; it does not mutate the current baseline by itself.

## 6. Schedule, resource and cost intelligence

### Schedule

The first reference scheduler calculates minimum/likely/maximum relative working-day scenarios using dependency-aware critical-path logic. Each duration requires a basis, confidence and source refs. The current prototype does not produce calendar dates, model holidays/calendars, apply resource leveling, model procurement lead time or claim a committed finish date.

### Resources

The reference assessment calculates concurrent demand against explicitly declared capacity. Missing capacity is `INCOMPLETE`; demand exceeding capacity is `BLOCKED`. Skills, availability, work calendars, equipment utilization and location-specific productivity remain to be integrated and calibrated.

### Cost

Cost line = quantity × unit rate only when currency, unit, price region, price date and traceable price source are present. Unpriced lines remain visible and are excluded from the priced subtotal; an unknown rate is not zero. The current prototype does not select AHSP coefficients, certify quantities, guarantee market prices or issue a final RAB/BOQ.

## 7. Planning-to-BIM execution boundary

A BIM-IR proposal binds:

- project ID and revision;
- source plan ID and plan digest;
- target model revision;
- typed entity operations and affected object IDs;
- originating requirement IDs and evidence refs;
- explicit unresolved questions and validation limits.

The gateway rejects stale model revisions, missing project-authority approval receipts and missing idempotency keys. It never treats this product-development instruction from GOV-01 as blanket approval of changes to every future client's BIM model. The adapter contract returns `NOT_DISPATCHED`, `APPLIED`, `FAILED`, `VALIDATION_FAILED` or another explicit result with adapter identity/version, input/output digests, baseline and attempt. No production BIM adapter currently exists in this repository.

## 8. Prototype implementation and evidence

The Python standard-library reference prototype is under `prototypes/project-planning-intelligence/`.

Implemented in this increment:
- typed project brief, requirement, constraint, assumption, task, milestone, duration, resource, cost, BIM-IR and receipt contracts;
- WT-01 14-stage candidate WBS template;
- deterministic dependency validation and CPM min/likely/max schedule calculation;
- concurrent resource-capacity assessment;
- evidence-bound cost-line calculation with explicit unpriced states;
- requirement-change impact propagation;
- SQLite local reference persistence with migration, revision guard and idempotent planning-run writes;
- fail-closed BIM-IR execution gateway contract with no-adapter behavior;
- unit tests and dedicated GitHub Actions validation workflow.

Not implemented or not proven:
- production PBPD storage adapter inside a BIM-SALABIM application;
- AIIL model/provider, multimodal extraction or natural-language interpreter runtime;
- complete detailed WBS generation for arbitrary project types;
- resource calendars/leveling, procurement, risk simulation, cost-code/AHSP engine and calibrated estimate models;
- native BIM authoring adapter, actual model mutation, model rollback and geometry validation;
- real project pilot, user validation, hardware benchmarking or independent acceptance.

## 9. Work-package sequence and acceptance gates

`BSB-PBPI-WP-001` is a local decomposition label only. Existing Delivery Register IDs remain authoritative.

| Step | Output | Acceptance evidence |
|---|---|---|
| PBPI-01 — Contract & requirement freeze | Domain ownership, schemas, data lineage, approval and stop rules | JSON schema/SQL validation; requirement-to-component map; source and revision trace |
| PBPI-02 — PBPD reference store | Stable project/brief revisions and related registers | Migration/integrity tests, idempotent writes, stale-revision negative test, read-back |
| PBPI-03 — BPPE workflow compiler | Project-specific WBS, task graph, milestone skeleton | WT-01 stage coverage; unknown-scope handling; missing-predecessor/cycle negative tests |
| PBPI-04 — Schedule/resource/cost | Forecast scenarios, capacity bottlenecks and traceable cost | Scenario fixtures; resource overload/unknown tests; unpriced-rate tests; independent ground truth |
| PBPI-05 — Planning-to-BIM contract | BIM-IR proposal, revision/approval/idempotency checks and execution receipts | Stale-SHA/model revision, missing approval, duplicate request, adapter failure and read-back tests |
| PBPI-06 — Product integration | Integrate into selected BIM-SALABIM project container, AIIL, BIM-IR and authoring adapter | Accepted P0.1–P0.6 prerequisites, selected technology ADR, native-host invocation and application tests |
| PBPI-07 — Real pilot | One permission-cleared WT-01 project and outcome validation | Minimum M0 source package, project authority review, calibrated schedule/cost, independent evidence and pilot readout |

Product-production gates remain tied to P0.1 (real or safely redacted WT-01 walkthrough), P0.2 (nominated hardware and benchmark receipt), P0.3 (technology/license evaluation), P0.4 (accepted BIM/domain identity and unit contracts), P0.5 (standards source/rights), and P0.6 (integrated PRD/architecture/ADR and acceptance package). This reference prototype does not promote those Delivery Register records or freeze the full roadmap.

## 10. Measures

- Requirement source coverage = requirements with valid provenance / total in-scope requirements.
- Planning completeness = in-scope tasks with complete input/output/dependency/acceptance fields / in-scope tasks.
- Unknown/assumption closure rate, reported by category and age.
- Dependency integrity = valid DAG edges / declared edges.
- Schedule error = forecast versus actual duration, stratified by project type and estimate confidence.
- Cost error = estimate versus actual cost, stratified by region/date/cost class and data completeness.
- Resource overload rate and capacity uncertainty coverage.
- Change-impact recall = dependent deliverables correctly marked stale / all dependent deliverables.
- BIM execution traceability = mutations with plan, model revision, approval, adapter and receipt / all mutations.
- Verified deliverable rate = independently verified deliverables / deliverables due.

No aggregate accuracy or performance claim is made until representative pilot data and evaluation methods exist.

## 11. Governance and explicit non-goals

GOV-01 directly instructed development and Notion/GitHub synchronization of PBPD, BPPE, schedule/resource/cost intelligence and Planning-to-BIM on 18 December 2026. That authorizes work inside this work package; it does not authorize claims of completion, bypass project-owner/qualified-professional authority, or transform unknown evidence into accepted evidence.

This increment does not: select the final production database/technology stack; replace Revit/Archicad/Tekla/other BIM authoring applications; certify code compliance or structural safety; automate external submissions/procurement; store credentials; change GitHub repository permissions/rulesets; deploy a production application; or make the full WT-01 14-stage workflow a first-release commitment.
