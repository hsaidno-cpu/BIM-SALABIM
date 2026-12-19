# BIM-SALABIM Sysdev

**Canonical distribution:** `bim-salabim-sysdev@0.2.0`  
**Active inventory:** 12 skills / 77 subskills  
**Runtime status:** no deployed application/runtime is claimed.

BIM-SALABIM Sysdev is the single canonical software and systems engineering product line within BIM-SALABIM. It owns SWE and SYS semantics and acceptance oracles. AIE remains cross-cutting; ECO remains controlled interoperability.

## Canonical package architecture

The active skill package is `plugins/bim-salabim-sysdev/`. BSO-00 is the sole product-local router. SRC-01/ENG-02/CTR-03/REQ-04/SYSDEV-05/FLO-06/EXE-07/VER-08/SYN-09 form the 10-skill core. AEDC-01 provides in-task decision and IBA support. MREP-07 is the HSMART–HSO merger-readiness specialist profile and consumes AEDC.

Archi owns AEC/BIM semantics, geometry, IFC, quantities and professional oracles. Shared learning contracts do not make Archi and Sysdev share reconstruction engines or acceptance logic.

## Identity and migration

`bim-salabim-sysdev` is the sole installable SYSDEV package identity. The former `bim-salabim-sysdev-orchestrator@0.1.2` directory is a non-loadable historical source snapshot. Its 10/60 skill definitions were adopted into the canonical package; overlapping first-generation skill definitions are preserved under `references/legacy-skill-sources/` with an explicit ID crosswalk.

See [Canonical Package Identity ADR](../adr/ADR-SYSDEV-001-CANONICAL-PACKAGE-IDENTITY.md), [canonical package](../../plugins/bim-salabim-sysdev/README.md), [AEDC specification](aedc-spec.md), and [MREP profile specification](mrep-profile-spec.md).

## Maturity

The canonical package definition and its consistency tests do not prove a running Sysdev application, host invocation, execution sandbox, active adapters, persistent recovery, end-to-end engineering capability or HSMART–HSO merger capability. Promotion still requires exact-revision behavior, reproducible operational evidence, independent review and the applicable authority decision.
