# OHPI-SYSDEV Stage Sequencing and Runtime Selection

**Version:** 0.2.0  
**Status:** Adopted sequencing baseline; plugin instruction contract integrated; runtime not verified  
**Package:** bim-salabim-sysdev@0.2.0  
**Router:** BSO-00  
**Registry:** HSAR

## Stage I — Read-only Intelligence

Primary: SD-01, SD-03, SD-04, SD-05 and SD-07. Guardrails: SD-02 and SD-09.

SYSDEV must understand the instruction, identify authoritative sources and exact repository/ref/SHA, inspect repository anatomy and dependencies, derive atomic requirements, analyze architecture/interfaces/environment/technology, assess impacts and risks, and prepare a work package, acceptance criteria and evidence plan.

Minimum outputs: intent and constraints; source manifest and exact revision; dependency/interface map; source-traceable requirements; architecture alternatives and NFRs; impact/risk/assumption register; proposed work packages with dependencies and stop conditions; domain oracles, verification and evidence plan; limitations and unknowns.

This stage is strictly read-only. Prohibit repository writes, generated source/config changes, branch/commit/tag/PR/release creation, dependency installs/updates, state-changing build/test commands, remote/settings/permission/secret changes, deployment, publishing, provisioning and other state-changing external operations. If a command could write caches, build outputs, lockfiles, state or remote state, use static inspection/read-only query instead.

Acceptance: KM-05/MS-05. Demonstrate instruction-to-plan processing on a real repository; bind findings to exact revision; apply relevant SD-02/09 guardrails; prove identical pre/post repository state and no side effects.

## Stage II — Operational Engineering

Primary: SD-06, SD-08 and SD-11. SD-10 is conditional when workload cost/resource decisions are material. SD-02 and SD-09 remain guardrails.

Prove build/integration, runtime behaviour, infrastructure, resource/cost, observability, reliability and recovery in named isolated environments. Outputs include pinned source/toolchain/config, build and artifact digest/provenance, environment and permission manifest, telemetry, dated cost/resource basis, incident and restore/rollback evidence.

Validation does not imply production permission. Do not expand targets, networks, filesystems, credentials or resource scope implicitly. Keep execution bound to the actual authorized operation and environment.

Acceptance: KM-06–KM-10 establish isolation, scoped adapters, recovery, exact-SHA verification and mission-control evidence. KM-11 remains a separate bounded pilot.

## Stage III — Continuous Evolution

Primary: SD-12, supported by SD-02/09 for invariants/verification and SD-05/06/10/11 when technology, build, cost or operations matter.

Develop modernization intelligence, reconstruction, refactoring, migration, reuse, deprecation, recovery and Continuous Value Regeneration (CVR). Outputs include source/asset lineage, transformation map, before/after digests, compatibility/invariant results, migration and recovery plan, recipient-domain validation, and preserved safe failure/deferred knowledge.

Lineage and failure preservation begin at the first repository read in Stage I. The full SD-12 capability may mature after MVP; preservation itself cannot be postponed. Do not retain unsafe or unlawful raw material in reusable form.

Acceptance: KM-13. Require inspectable source/target lineage, transformation evidence, invariant checks, recipient-domain oracle, rollback/forward recovery and CVR record.

## BSO-00 selection and composition

1. Classify intent and requested outcome; distinguish analysis, preparation, bounded execution and evolution.
2. Resolve source authority, exact repository/ref/SHA, target, constraints, risk and exclusions.
3. Select stage from the requested outcome and real execution intent, not just domain keywords.
4. Select the smallest sufficient domain set; include SD-02/09 where correctness, state, failures, testing or simulation assumptions are material.
5. Compose existing skill families only. Never spawn a new domain router/agent.
6. Bind each selected profile to scope, expected outputs, oracle, evidence and limitations.
7. Enforce the stage boundary and route verification to VER-08; route lineage/read-back to SYN-09.
8. Report stage, domain IDs/roles, skill families/rationale, source revision, outputs, oracles, environment, permission scope, evidence, unknowns and stop conditions.

## Existing skill composition

| Domain | Stage / role | Existing skill families |
|---|---|---|
| SD-01 | I / primary | ENG-02, REQ-04, SYSDEV-05, CTR-03, VER-08 |
| SD-02 | I / guardrail, cross-stage | SYSDEV-05, CTR-03, EXE-07, VER-08 |
| SD-03 | I / primary | CTR-03, ENG-02, SYSDEV-05, EXE-07, VER-08 |
| SD-04 | I / primary | SRC-01, ENG-02, SYSDEV-05, EXE-07, VER-08 |
| SD-05 | I / primary | SRC-01, FLO-06, ENG-02, SYSDEV-05, VER-08 |
| SD-06 | II / primary | ENG-02, EXE-07, VER-08, SYN-09, SRC-01 |
| SD-07 | I / primary | BSO-00, REQ-04, AEDC-01, EXE-07, SYN-09 |
| SD-08 | II / primary | SYSDEV-05, ENG-02, EXE-07, VER-08 |
| SD-09 | I / guardrail, cross-stage | VER-08, SYSDEV-05, EXE-07, ENG-02 |
| SD-10 | II / conditional | REQ-04, FLO-06, SYSDEV-05, AEDC-01 |
| SD-11 | II / primary | SYSDEV-05, VER-08, SYN-09, EXE-07 |
| SD-12 | III / progressive; preservation from I | SYN-09, FLO-06, SYSDEV-05, REQ-04, VER-08 |

## Status and environment invariants

Keep four axes orthogonal: development maturity; evidence confidence; authorization scope; deployment state. Environments remain EXPLORATION, VALIDATION and PRODUCTION. Evidence, authorization and deployment must be revalidated when source SHA, contract, dependency, toolchain, fixture, model, environment, permission or oracle materially changes.

OHPI remains mapped to existing KM/MS. No new roadmap ID, work ledger, router, registry or Action Ledger is created. GOV-01 remains the human approval authority; a stage label grants no permissions.