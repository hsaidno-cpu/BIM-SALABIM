# BIM-SALABIM Sysdev Orchestrator — Package Architecture

**Version:** 0.1.0 · **Status:** draft package architecture.

Create a sibling package under `plugins/`; preserve the current `plugins/bim-salabim-orchestrator/`. The product split follows the [Federated Domain Products & Collective Intelligence Architecture](https://app.notion.com/p/43b99868397f81ffa1b3deca318ee36e): Archi owns AEC/BIM; Sysdev owns SWE+SYS; AIE is cross-cutting; ECO is controlled interoperability.

## 10 Skills / 60 Subskills
BSO-00 (5), SRC-01 (6), ENG-02 (6), CTR-03 (6), REQ-04 (6), SYSDEV-05 (7), FLO-06 (6), EXE-07 (6), VER-08 (6), SYN-09 (6). The domain-specific BIM-05 block in the Archi package is replaced by SYSDEV-05 in this sibling package. Full taxonomy is inside the package.

## SYSDEV-05
A architecture/decomposition; B code/API/components; C services/events/workflows; D data/storage/migrations; E infrastructure/network/security; F reliability/performance/resources; G lifecycle/release/recovery.

## Acceptance boundaries
SWE uses behavioral/API/build/security/supply-chain/maintainability oracles. SYS uses contract/state/event invariants, fault injection, idempotency/replay/fencing, load/resource, service-level and backup/restore/migration/recovery drills. AIE/ECO and Archi AEC retain their own domain oracles. Cross-product knowledge is only promoted after recipient-side validation.

## Authority and non-claims
Notion owns live product/work-item decisions. GitHub owns implementation/evidence. HSMART–HSO owns accepted ecosystem governance and canonical Action Ledger when available. GOV-01 remains human approval authority.

This is a skills-first package, not a deployed runtime, scheduler, database, Action Ledger, approval authority or deployment service. AUT-01–03 remain draft/proposed. Package tests only validate source/manifests/taxonomy; they do not prove host invocation, runtime behavior, reliability or acceptance.
