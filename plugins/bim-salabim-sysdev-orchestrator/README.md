# BIM-SALABIM SYSDEV Orchestrator

Version **0.1.0** · **Private skills-first package** · **Host runtime not verified**

BIM-SALABIM Sysdev is the software and systems development specialist product line inside BIM-SALABIM. This package provides its evidence-first reasoning and workflow orchestration layer:

`Notion authority → source evidence → requirements → architecture/contracts → bounded work package → authorized operation → domain verification → evidence reconciliation`.

Sysdev owns **Software Engineering (SWE)** and **Systems Engineering (SYS)**. **AI Systems Engineering (AIE)** is cross-cutting. **Ecosystem Engineering (ECO)** is controlled interoperability. **BIM-SALABIM Archi** retains AEC/BIM semantics, geometry, specialist engines and AEC acceptance oracles.

## 10 Skills / 60 Subskills

| Skill | Responsibility | Count |
|---|---|---:|
| BSO-00 — Sysdev Master Orchestrator | Intent routing, source context, gates, composition, claim discipline | 5 |
| SRC-01 — Source Intelligence / AUT-01 | Notion/repository inventory, pagination, provenance, coverage | 6 |
| ENG-02 — Engineering Foundation / AUT-02 | Repository, artifacts, CI, security, supply chain, build readiness | 6 |
| CTR-03 — Integration Contract / AUT-03 | Event/source/task/authorization/receipt, idempotency, retry | 6 |
| REQ-04 — Requirement & Task Intelligence | Requirements, dependencies, eligibility, priority and work proposals | 6 |
| SYSDEV-05 — Software & Systems Development | Architecture, code, services, data, infra, reliability, lifecycle | 7 |
| FLO-06 — FLOSS Reuse Intelligence | Candidate discovery, license/provenance, fit and adoption | 6 |
| EXE-07 — Bounded Engineering Execution | Exact-scope preflight, authorization, bounded change, recovery | 6 |
| VER-08 — Verification & Evidence Assurance | SWE/SYS oracles, exact-SHA validation and independent review | 6 |
| SYN-09 — Knowledge Reconciliation | Authority, lineage, drift, preservation and read-back | 6 |

Full identifier-level taxonomy: `references/skill-taxonomy.md`.

## SYSDEV-05 specialist scope

A. Software/system architecture and decomposition.  
B. Code, repository, API and component engineering.  
C. Service, event and workflow engineering.  
D. Data, storage and migration engineering.  
E. Infrastructure, network and security engineering.  
F. Reliability, performance and resource engineering.  
G. Lifecycle, release and recovery engineering.

## Separate acceptance oracles

- **SWE:** unit/integration/regression/property/fuzz, API compatibility, reproducible build, security, supply-chain/license, maintainability and reliability.
- **SYS:** interface/contract conformance, state-machine/event invariants, fault injection, idempotency/replay/fencing, load/resource limits, service-level behavior, backup/restore, migration and recovery drills.
- **AIE:** model/dataset/prompt/retrieval/agent/safety/cost oracles remain separate.
- **ECO:** adapter, governance, Action authorization and read-back oracles remain separate.

A unit test is not proof of distributed-system correctness. A diagram is not a deployed topology. A model response is not an acceptance oracle.

## Integrations and authority

The package uses the existing Notion and GitHub app bindings in `.app.json`. It does not invent MCP endpoints or provision a server.

- Notion owns live product/roadmap/work-item/decision/approval authority.
- GitHub owns implementation, schemas, tests, CI, branches, commits, PRs and release evidence.
- External issuers own standards, licenses and third-party materials.
- HSMART–HSO retains accepted ecosystem control contracts and the canonical Action Ledger when available.

## Safety and non-claims

This is a reasoning/workflow package, not a deployed runtime, scheduler, persistent project database, Action Ledger, GOV-01 substitute, independent reviewer or production deployment service.

Start read-only. Governed writes require exact Action ID, target/operation, base SHA, expected head SHA, scope digest, CI evidence disposition, expiry, nonce and authority binding. Merge, release, deployment, secrets/permissions/ruleset changes and autonomy increases need separate explicit authorization.

Skill definitions do not prove host invocation, code execution, operational reliability, verification or acceptance.

## Notion source documents

- [Federated Domain Products & Collective Intelligence Architecture](https://app.notion.com/p/43b99868397f81ffa1b3deca318ee36e)
- [Universal Engineering Intelligence Core & Domain Acceptance Contract](https://app.notion.com/p/43999868397f81749c3fd64b202b2fed)
- [P0 Cross-Domain Requirement & Acceptance Mapping](https://app.notion.com/p/43999868397f81108aa3ebe8150dd07f)
- [GOV-01 Platform Identity Expansion Direction](https://app.notion.com/p/43999868397f81a7a2a5d262abc2fbae)
- [Cross-Domain Capability Audit — 10 Skills / 60 Subskills](https://app.notion.com/p/43999868397f814d97d6c162dac2bfd1)
- [Smart Automation Architecture & Engineering Execution Contract](https://app.notion.com/p/43999868397f813eb776c84efc309819)
