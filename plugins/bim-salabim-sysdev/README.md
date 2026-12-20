# BIM-SALABIM Sysdev

**Canonical package:** `bim-salabim-sysdev` · **Version:** 0.2.0 · **12 skills / 77 subskills**
**Maturity:** skills-first package; host runtime and Operational MVP are not claimed.

BIM-SALABIM Sysdev is the single canonical software and systems engineering distribution within BIM-SALABIM. It owns Software Engineering (SWE) and Systems Engineering (SYS). AI Systems Engineering (AIE) remains cross-cutting; Ecosystem Engineering (ECO) remains controlled interoperability. BIM-SALABIM Archi retains AEC/BIM semantics, geometry, BIM reconstruction and its own domain acceptance oracles.

## Canonical package architecture

| Layer | Skill family | Responsibility |
|---|---|---|
| Routing | BSO-00 | Sole product-local Sysdev master router |
| Source and engineering foundation | SRC-01, ENG-02 | Provenance, inventory, code/CI/security anatomy |
| Contracts and requirements | CTR-03, REQ-04 | Event, source, action, authorization, receipt and work decomposition |
| Domain engineering | SYSDEV-05 | Software and systems architecture, code, services, data, infrastructure, reliability and lifecycle |
| Reuse and bounded execution | FLO-06, EXE-07 | FLOSS evaluation and exact-scope authorized execution |
| Verification and learning | VER-08, SYN-09 | SWE/SYS oracles, provenance, reconciliation and continuous value preservation |
| In-task decision | AEDC-01 | Instruction interpretation, IBA, consequence analysis, bounded planning, recovery and escalation |
| Specialist profile | MREP-07 | HSMART–HSO merger-readiness requirements, phases and acceptance |

Full IDs and migration lineage are in `references/skill-taxonomy.md`.

## One router, one decision capability, one authority boundary

- BSO-00 is the only master router inside this product package.
- AEDC is an in-task decision capability. It does not create a master orchestrator, scheduler, Action Ledger, Capability Registry or approval authority.
- MREP is a specialist profile that consumes AEDC; it does not authorize or force an HSMART–HSO merger.
- GOV-01 remains the human approval authority.
- HSO remains the external ecosystem orchestration plane and owns canonical global Action Ledger authority where accepted.
- Notion owns current product/roadmap/work-item/decision/approval state; GitHub owns implementation and revision evidence.

## Separate acceptance oracles

- **SWE:** unit/integration/regression/property/fuzz tests, API compatibility, reproducible build, security, supply-chain/license, maintainability and reliability.
- **SYS:** contract/state/event invariants, fault injection, idempotency/replay/fencing, load/resource, SLO, backup/restore and migration/recovery drills.
- **AIE:** model/dataset/prompt/retrieval/agent/safety/cost oracles remain separate.
- **ECO:** adapter contracts, source lineage, authorization, receipt read-back and interoperability checks remain separate.
- **Archi/AEC:** BIM object semantics, geometry, IFC, quantities and professional/AEC acceptance remain exclusively Archi-owned.

A unit test is not proof of distributed correctness. A design diagram is not a deployed topology. A model response is not a domain acceptance oracle.

## Cross-Synch and collective learning

Sysdev may share a common adaptive-learning contract with Archi, but does not share Archi's reconstruction engine or acceptance oracle. The recipient product decides domain truth. Cross-domain patterns require source preservation, decomposition, transformation lineage, recipient adaptation and recipient-owned validation. See `references/domain-acceptance-and-collective-learning.md`.

## Legacy package migration

The former `bim-salabim-sysdev-orchestrator@0.1.2` directory is retained as a non-loadable source snapshot. Its source skills, manifest, taxonomy and references are preserved. Seven overlapping first-generation skills from `bim-salabim-sysdev@0.1.0` are retained under `references/legacy-skill-sources/` with a family-ID crosswalk. No legacy knowledge or failure evidence is silently discarded.

See `references/package-identity-and-migration.md`.

## Integrations and non-claims

The package reuses the existing Notion and GitHub app bindings in `.app.json`; it does not invent MCP endpoints or provision a server.

This is a reasoning/workflow and skill-distribution layer, not a running IDE, execution sandbox, build farm, scheduler, persistent Action Ledger, GOV-01 substitute or production deployment service. Package presence does not prove host invocation, runtime behavior, reliability, verification or acceptance.


## Open-Horizon Intelligence (OHPI-SYSDEV)

SYSDEV now has a proposed 12-domain Open-Horizon intelligence overlay adapted from the BSA Open-Horizon architecture. The overlay reuses the existing skill families, keeps BSO-00 as the only top-level router, and uses HSAR as the capability-registry authority. It adds no active skill family, second registry, scheduler, Action Ledger or approval authority.

- Architecture and domain adaptation: [references/open-horizon-intelligence/README.md](references/open-horizon-intelligence/README.md)
- Machine-readable 12-domain map: [references/open-horizon-intelligence/domain-map.json](references/open-horizon-intelligence/domain-map.json)
- Proposed acceptance tests: [references/open-horizon-intelligence/acceptance-matrix.md](references/open-horizon-intelligence/acceptance-matrix.md)

These are architecture/reference artifacts, not proof of 12 implemented or runtime-verified domains. See the acceptance matrix and bind future capability records to their exact contracts, versions, domain oracles and evidence.
