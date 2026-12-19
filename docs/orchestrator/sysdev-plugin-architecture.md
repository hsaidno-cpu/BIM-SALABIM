# BIM-SALABIM Sysdev — Canonical Package Architecture

**Decision:** `bim-salabim-sysdev`  
**Version:** 0.2.0  
**Active inventory:** 12 skills / 77 subskills  
**Status:** canonical package definition; runtime not verified.

## Package identity

The only active SYSDEV distribution is `plugins/bim-salabim-sysdev/`. Its root manifest, Codex compatibility manifest, app bindings, skills, validator and release path share the canonical package identity `bim-salabim-sysdev`. The product display name is **BIM-SALABIM Sysdev**.

The former `bim-salabim-sysdev-orchestrator@0.1.2` package remains as a non-loadable source snapshot. Its plugin manifest and app bindings are renamed to explicit legacy filenames. The 10/60 skill definitions are copied into the canonical package by Git blob identity. Original source files remain in the archived directory.

## 12 skills / 77 subskills

BSO-00 (5), SRC-01 (6), ENG-02 (6), CTR-03 (6), REQ-04 (6), SYSDEV-05 (7), FLO-06 (6), EXE-07 (6), VER-08 (6), SYN-09 (6), AEDC-01 (8), MREP-07 (9).

BSO-00 is the sole product-local router. AEDC-01 performs in-task decision and IBA behavior. MREP-07 supplies HSMART–HSO merger-specific work packages and consumes AEDC. HSMART, HSO and GOV-01 retain their existing authority boundaries.

## Legacy skill reconciliation

The seven overlapping legacy skill families are decomposed and mapped:
- SYS-00 → BSO-00
- ARCH-01 → SYSDEV-05A
- REPO-02 → SRC-01 + ENG-02
- legacy CTR-03 → canonical CTR-03
- XRE-04 → REQ-04C + EXE-07
- MIG-05 → SYSDEV-05D + SYSDEV-05G
- VER-06 → VER-08

Their full source texts are retained under `plugins/bim-salabim-sysdev/references/legacy-skill-sources/`. AEDC-01 and MREP-07 remain active specialist skills. The machine-readable consistency validator requires exactly 12 active skill paths and 77 taxonomy IDs.

## Acceptance boundaries

- **SWE:** behavior/API/build/security/supply-chain/maintainability oracles.
- **SYS:** contract/state/event invariants, fault injection, idempotency/replay/fencing, load/resource, SLO, backup/restore and migration/recovery.
- **AIE:** model/dataset/prompt/retrieval/agent/safety/cost oracles.
- **ECO:** adapter, governance, Action authorization and read-back oracles.
- **Archi:** AEC/BIM, geometry, spatial, IFC/OpenBIM, quantity and professional acceptance.

## Authority and non-claims

Notion owns live product/work-item/decision/approval state. GitHub owns implementation and exact revision evidence. HSMART–HSO owns accepted ecosystem governance and canonical Action Ledger authority where available. GOV-01 remains human approval authority.

This is a skills-first package, not a deployed runtime, scheduler, database, Action Ledger, approval authority or deployment service. Exact package tests validate package and contract invariants only; they do not prove host invocation or operational acceptance.
