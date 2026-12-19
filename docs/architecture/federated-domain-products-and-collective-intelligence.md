# Federated Domain Products & Collective Intelligence Architecture

- **Status:** APPROVED DIRECTION / ARCHITECTURE SPECIFICATION v0.1.0
- **As of:** 2026-12-19 (Asia/Makassar)
- **Canonical product identity:** BIM-SALABIM
- **Product lines:** BIM-SALABIM Archi; BIM-SALABIM Sysdev
- **Implementation status:** NOT IMPLEMENTED / NOT RUNTIME-VERIFIED
- **Canonical Notion specification:** [Federated Domain Products & Collective Intelligence Architecture v0.1.0](https://app.notion.com/p/43b99868397f81ffa1b3deca318ee36e)
- **Parent approved platform direction:** [Platform Identity Expansion & Continuous Architecture Evolution](https://app.notion.com/p/43999868397f81a7a2a5d262abc2fbae)
- **Cross-domain requirement map:** [P0 Cross-Domain Requirement & Acceptance Mapping](https://app.notion.com/p/43999868397f81108aa3ebe8150dd07f)
- **Shared reasoning contract:** [Universal Engineering Intelligence Core & Domain Acceptance Contract](https://app.notion.com/p/43999868397f81749c3fd64b202b2fed)

## 1. Decision summary

BIM-SALABIM is one evidence-driven engineering platform and ecosystem with specialist product lines. The initial product lines are:

- **BIM-SALABIM Archi:** AEC, BIM, and built-environment engineering.
- **BIM-SALABIM Sysdev:** software and systems development engineering.

They share a Platform Core, philosophical DNA, common technical contracts, and an Evidence-Bound Shared Intelligence & Evolution Layer. They retain independent domain models, specialist engines, workflows, user experiences, test fixtures, acceptance oracles, and product release lifecycles.

This is **Shared Core + Federated Domain Intelligence + Evidence-Bound Collective Learning**. It is neither two unrelated software stacks nor one monolithic application that forces every domain into one universal model.

The official parent identity remains BIM-SALABIM. “Archi” and “Sysdev” are product-line labels, not a brand rename. No third product is created for AIE by this decision.

## 2. Product and domain allocation

| Product / layer | Domain responsibility | Ownership boundary |
| --- | --- | --- |
| BIM-SALABIM Archi | AEC / BIM / built environment: architecture, geometry, spatial reasoning, BIM semantics, IFC/OpenBIM, construction information, quantity, coordination and documentation | Owns BIM semantics, geometry-specific engines, AEC workflows, fixtures and AEC acceptance oracles |
| BIM-SALABIM Sysdev | SWE and SYS: system/software architecture, code, repositories, APIs, dependencies, build/test, security, infrastructure, distributed systems, reliability, migration and recovery | Owns software/system semantics, development workflows, fixtures and software/system acceptance oracles |
| AIE | AI applications, agents, models, data, retrieval/RAG, tools/MCP, evaluation, safety, inference, deployment and cost | Cross-cutting capability domain available to both products and shared platform services; not automatically a third product |
| ECO | Ecosystem integration, adapters, HSMART–HSO contribution and governed interoperability | Integration responsibility, not another orchestration or approval authority |

The existing AEC, SWE, AIE, SYS and ECO requirement domains remain intact. Product allocation does not merge their data semantics or acceptance requirements.

## 3. Target architecture

### 3.1 Shared Platform Core

The Platform Core contains only capabilities whose semantics and behavior are genuinely common:

- identity, access and workspace boundaries;
- project, artifact, source and revision references;
- common engineering intent, context, requirement and result envelopes;
- event and workflow contracts;
- capability discovery and registry interfaces;
- extension and adapter contracts;
- evidence provenance, verification metadata and audit references;
- governance and policy enforcement interfaces.

A common envelope does not imply a universal domain payload. Archi and Sysdev keep separate domain schemas.

### 3.2 Shared Intelligence & Evolution Layer

This is a learning and knowledge plane, separate from the operational services of the Platform Core. It contains:

1. **Collective Knowledge Graph:** versioned relationships among problem cases, contexts, hypotheses, interventions, outcomes, patterns, evidence, transfer proposals and validation records.
2. **Evidence & Experience Repository:** append-preserving records of observations, experiments, test outputs, failures and verification receipts.
3. **Cross-Domain Pattern Library:** engineering patterns with preconditions, invariants, limitations and linked evidence.
4. **Shared Intelligence Registry:** ownership, version, lifecycle, applicability, discoverability and access policy.
5. **Lessons & Failure Intelligence:** failure modes, invalid assumptions, negative results, recovery methods and known non-transferable patterns.
6. **Evolution & Learning Engine:** analysis and proposals for improvement; promotion is gated by evidence and recipient-domain verification.

This layer is not an unrestricted global memory. It must preserve source domain, context, data classification, rights, permission and the distinction between candidate and verified knowledge.

### 3.3 Federated Domain Intelligence & Execution

**Archi Intelligence** owns BIM modeling, building semantics, geometry/spatial reasoning, reconstruction, interoperability, construction/quantity intelligence, coordination, simulation and AEC documentation.

**Sysdev Intelligence** owns system/software architecture, code and repository intelligence, API/dependency analysis, build/test, debugging, refactoring, migration, security, infrastructure, distributed-system reliability, observability and recovery.

Each product may consume verified common services and approved shared patterns, but it retains its own domain models, engines, user journeys, fixtures, validation methods and release lifecycle.

## 4. Shared DNA, different anatomy

The shared philosophical DNA includes AI-native engineering, modularity, bounded agentic assistance, evidence before claims, deterministic computation where correctness requires it, continuous verified capability evolution, zero-waste preservation of failures and reusable assets, human governance, least privilege, interoperability and reproducible engineering.

| Dimension | Archi | Sysdev |
| --- | --- | --- |
| Primary object | Building, spatial element, BIM artifact | System, software, service, repository, component |
| Semantic model | BIM / building information model | Software and systems knowledge model |
| Specialist engines | Geometry, BIM, spatial, reconstruction, IFC/OpenBIM | Code, architecture, repository, build, test, security, infrastructure |
| Inputs | Drawings, models, scans, specifications, schedules | Requirements, source code, repositories, logs, APIs, runtime and system documentation |
| Validation | Geometry, units, relationships, BIM semantics, standards, qualified AEC review | Behavior, tests, API compatibility, security, performance, reliability, operational evidence |
| Success oracle | AEC-specific correctness and project outcomes | Software/system correctness and operational outcomes |

Shared concepts such as Artifact, Entity, Relationship, Evidence and Capability may use common envelopes. Their domain payloads and validation semantics must not be collapsed into one universal data model.

## 5. Evidence-bound cross-domain learning

### 5.1 Knowledge classes

| Class | Treatment |
| --- | --- |
| Universal Engineering Principle | Candidate for the shared foundation when scope and evidence justify generalization |
| Transferable Engineering Pattern | Candidate for recipient-domain adaptation and testing |
| Domain-Specific Knowledge | Remains owned by its source domain; may be a permitted reference |
| Unverified Hypothesis | Retained as a hypothesis; never presented as verified capability |
| Negative / Failure Knowledge | Preserved with context and evidence to prevent repeated failure |

### 5.2 Learning and transfer cycle

Observe a problem → capture source context and evidence → analyze hypotheses and interventions → extract a candidate pattern → assess transferability, rights and limits → create a recipient-domain transfer proposal → adapt in an isolated fixture/sandbox → test against the recipient's own oracle → record success, failure and limits → promote only after recipient-domain verification.

A success in the source domain is not proof of success in the recipient domain.

### 5.3 Illustrative transfers

- **Sysdev → Archi:** graph-cycle detection used for software dependencies may help identify circular references in BIM relationships. Archi must validate the adapted method against BIM graph invariants and representative models.
- **Archi → Sysdev:** uncertainty-aware reconstruction, partial reconstruction, provenance preservation, confidence classification and non-destructive transformation may inform legacy software analysis or migration. Sysdev must validate code, API and behavior preservation.
- **Both products:** a visually plausible model may have lost semantics; a refactor may pass unit tests while breaking API compatibility. The shared lesson is that visible output and narrow tests do not prove semantic integrity or compatibility.

These are candidate patterns, not implementation claims.

## 6. Experience and evidence record

Every material experience should retain at least:

- stable record ID, schema version, lifecycle state and supersession lineage;
- source product, domain, component, source locator and exact source revision;
- product/runtime version, environment, fixtures, constraints and dependencies;
- observable problem, expected behavior, observed behavior and impact;
- hypotheses and supporting/contradicting evidence;
- intervention, inputs, configuration and execution context;
- outcome including partial, failed, inconclusive and not-run states;
- evidence links with content digest, test command, raw result and verification disposition;
- failure mode, recovery, preserved assets and lessons;
- extracted pattern, preconditions, invariants, limitations and prohibited extrapolations;
- transferability assessment and recipient-domain validation;
- data classification, permission basis, rights, redaction and retention requirements.

The machine-readable draft contracts are:
- [Engineering Experience Schema](../contracts/collective-intelligence/engineering-experience.schema.json)
- [Cross-Domain Transfer Schema](../contracts/collective-intelligence/cross-domain-transfer.schema.json)

A narrative summary alone is not a verification receipt. Evidence should bind to exact source revisions and immutable artifact digests wherever available.

### 6.1 Knowledge lifecycle

`OBSERVED → EVIDENCE_CAPTURED → PATTERN_CANDIDATE → TRANSFER_PROPOSED → CROSS_DOMAIN_TESTING → CROSS_DOMAIN_VERIFIED → SHARED_STANDARD`

Additional dispositions are `TRANSFER_CONDITIONAL`, `TRANSFER_REJECTED` and `DEFERRED`. Rejected, deferred and failed candidates remain preserved with evidence and history. They are not silently deleted or rewritten as successes.

`SHARED_STANDARD` requires a defined scope, version, ownership, evidence, recipient-domain acceptance and any approval required by policy. It is not an automatic result of an experiment.

## 7. AI and agent collaboration

The initial collaboration model is permission-filtered retrieval over versioned knowledge and evidence, specialist agents that own reasoning inside their validity boundaries, explicit consultation requests, traceable handoffs and recipient-domain verification.

This architecture does not assume immediate foundation-model fine-tuning or one model trained on all product data. Retrieval with provenance is the initial approach. Fine-tuning or model adaptation requires separate data-rights, privacy, quality, evaluation and governance assessment.

No agent may silently promote its own skill, write a shared standard, self-approve a transfer or modify canonical policy because it generated a plausible answer.

## 8. Security, privacy and IP boundaries

Cross-domain reuse is conditional on access control, classification, source and artifact rights, license compatibility, contractual restrictions, privacy, tenant/workspace separation, least-privilege retrieval, auditability and retention.

A product may share an abstract pattern without exposing the original project, repository, source code, building data, customer data or secret values. Restricted sources must retain their restriction and derivative-use conditions in the record.

## 9. HSMART–HSO boundary

HSMART–HSO remains the external engineering, orchestration, governance and verification ecosystem that helps develop and improve BIM-SALABIM Sysdev and the wider product ecosystem through accepted interfaces.

- BIM-SALABIM does not create another master orchestrator, canonical Action Ledger or competing human approval authority.
- Sysdev may help develop Archi and itself, but it cannot be its own sole independent verifier or approval authority.
- HSMART and HSO retain their separate identities and responsibilities; this design does not merge them.
- Future integration requires versioned contracts, explicit ownership, security/permission analysis, observable receipts and independent verification.
- No live integration, dispatch, runtime execution or autonomous repair is claimed.

## 10. Proposed implementation sequence

These are sequencing proposals, not Delivery Register records and not changes to P0.1–P0.6.

| Sequence | Work package | Exit evidence |
| --- | --- | --- |
| CI-00 | Product/domain ownership and architecture specification | Product map, boundaries, invariants and traceability |
| CI-01 | Common identity, evidence and knowledge-exchange contracts | Versioned schemas, positive/negative fixtures, compatibility tests |
| CI-02 | Experience/evidence capture and append-preserving repository | Provenance-complete records, access controls, versioning, idempotency and read-back |
| CI-03 | Pattern extraction and transfer assessment | Patterns with preconditions, limitations and reproducible evidence |
| CI-04 | Recipient-domain sandbox validation | Domain fixtures, acceptance oracles, results, failure capture and independent review |
| CI-05 | Shared retrieval and controlled capability adoption | Permission-filtered retrieval, lineage, version pinning and capability lifecycle evidence |
| CI-06 | Cross-product agent collaboration | Bounded consultation, least privilege, traceable handoffs, retry/failure tests |
| CI-07 | Continuous learning and evolution evaluation | Measured capability improvement, drift detection, audit trail and recovery |

## 11. Acceptance gates

1. Archi and Sysdev can evolve independently without breaking common platform contracts.
2. Domain payloads and acceptance oracles remain distinct.
3. Shared knowledge traces to exact source and evidence.
4. No transfer is promoted without recipient-domain tests.
5. Negative results and rejected transfers remain queryable.
6. Rights, privacy and access restrictions are enforced during retrieval and export.
7. Shared knowledge version changes trigger dependent capability review as defined by contract.
8. HSMART–HSO boundaries contain no duplicate master control or approval authority.
9. A generated response or newly written document is not treated as proof of capability.

## 12. Current status and non-claims

**Established by this specification:** product-line direction, domain allocation, shared/federated responsibilities, cross-domain learning principles, evidence record requirements, HSMART–HSO boundary and staged work-package proposal.

**Not established:** running Archi or Sysdev applications, production Platform Core, live collective knowledge graph, deployed experience repository, cross-product dispatch, automatic learning, fine-tuned shared models, production security controls or verified cross-domain transfer.

The repository remains an engineering documentation and contract baseline. Implementation and acceptance claims require corresponding code, tests, runtime receipts and independent verification evidence.

## 13. Source lineage

The canonical Notion source is [BIM-SALABIM Federated Domain Products & Collective Intelligence Architecture v0.1.0](https://app.notion.com/p/43b99868397f81ffa1b3deca318ee36e). The platform direction, P0 mapping and UEI Core references are recorded above. This file is a versioned engineering mirror and does not silently supersede Notion.
