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

OHPI-SYSDEV is now integrated into the canonical plugin as a stage-aware 12-domain reasoning and acceptance profile. BSO-00 uses the domain map to select the minimum domain set and compose existing skill families; domain-specific skill instructions provide the specialist contribution and VER-08/SYN-09 handle verification and lineage. It is not a documentation-only catalogue.

**Adopted development sequence:**

1. **Stage I — Read-only Intelligence:** SD-01/03/04/05/07 primary; SD-02/09 correctness and verification guardrails. Produce source-bound requirements, architecture/dependency analysis and a change plan without repository writes or side effects.
2. **Stage II — Operational Engineering:** SD-06/08/11; SD-10 when workload cost/resource decisions are material. Prove build/runtime/infrastructure/cost/observability/recovery in named isolated environments.
3. **Stage III — Continuous Evolution:** SD-12 progressively for modernization, reconstruction, migration, reuse and CVR. Preserve lineage and failure knowledge from Stage I onward.

**Reference contracts:**
- Architecture adaptation: [OHPI-SYSDEV architecture](references/open-horizon-intelligence/README.md)
- Stage and runtime-selection contract: [stage-sequencing.md](references/open-horizon-intelligence/stage-sequencing.md)
- Machine-readable domain/skill/oracle map: [domain-map.json](references/open-horizon-intelligence/domain-map.json)
- Domain-map JSON Schema: [domain-contract.schema.json](references/open-horizon-intelligence/domain-contract.schema.json)
- Domain acceptance definitions: [acceptance-matrix.md](references/open-horizon-intelligence/acceptance-matrix.md)

The integration keeps BSO-00 as the sole master router, HSAR as capability registry, and the canonical inventory at 12 active skills / 77 subskills. It adds no domain agents, registry, Action Ledger, scheduler or approval authority. Plugin instructions and contracts are integrated in this branch; host/runtime invocation and operational domain capabilities remain NOT_VERIFIED until exact-environment evidence exists.


## KM-04 typed contracts and KM-05 read-only proof

The candidate KM-04 bundle under \`tools/sysdev/contracts/\` contains nine typed envelopes, JSON Schemas, valid/invalid fixtures, source-of-truth ownership mapping and a 12-domain acceptance-oracle matrix. The existing 27-field Execution Input Contract v1.0.0 is reused unchanged. HSO remains the canonical ecosystem Action Ledger owner when its accepted contract is available; no SYSDEV-local global ledger is introduced.

The KM-05 reference runner is \`tools/sysdev/readonly_vertical_slice.py\`. It inspects an exact Git checkout, applies BSO-00's Stage-I route, inventories manifests and dependency declarations, prepares a bounded work package/evidence plan, then compares HEAD/tree/refs/index/status/worktree digests before and after. It fails closed on dirty checkouts and refuses report output inside the target repository.

\`\`\`bash
python3 -m pip install -r tools/sysdev/requirements-contracts.txt
python3 tools/sysdev/validate_contracts.py
python3 -B tools/sysdev/readonly_vertical_slice.py --repo . --repository-id owner/repo --instruction "Analyze the repository read-only."
\`\`\`

This is an executable reference implementation of the BSO-00 Stage-I routing contract, not proof of native plugin-host invocation. The report explicitly sets \`host_invocation=NOT_VERIFIED\`. It does not run target builds/tests, install dependencies in the target, change refs or write target files. Independent technical acceptance remains a separate gate.
