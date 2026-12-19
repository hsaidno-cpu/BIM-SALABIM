# BIM-SALABIM Sysdev

Status: specialist skill package in implementation review; no running application/runtime is claimed.

BIM-SALABIM Sysdev is the software and systems development product line within BIM-SALABIM. It owns software/system architecture, repositories, code, APIs, build/test, security, infrastructure, distributed systems, reliability, migration, and recovery.

## Product boundary
- Archi owns AEC/BIM semantics, geometry, construction workflows, and AEC acceptance oracles.
- Sysdev owns software/system semantic models, engineering workflows, and software/system acceptance oracles.
- Shared contracts may be reused only where semantics are genuinely common.
- Sysdev does not create another global orchestrator, canonical Action Ledger, Capability Registry, or human approval authority.
- HSMART and HSO remain separate external systems until their own merger criteria are met.

## AEDC
Autonomous Engineering Decision Capability (AEDC) is the core Sysdev decision capability for instruction interpretation, Instruction-Bound Approval, consequence analysis, execution planning, bounded recovery, evidence, and material-decision escalation. It does not replace HSO or create another global orchestrator. See [AEDC specification](aedc-spec.md).

## MREP
The HSMART–HSO Merger Readiness Engineering Profile is a specialist engineering profile inside Sysdev and consumes AEDC for instruction, decision, and execution governance. It analyzes, reconciles, implements, tests, and prepares evidence for merger readiness. It is not a master orchestrator and cannot approve or force the merger.

See mrep-profile-spec.md and the plugin package at plugins/bim-salabim-sysdev.

## Maturity
A Git skill package is not proof of a running Sysdev application, active connector, successful cross-repository execution, or verified merger capability. Promotion requires exact-revision tests, reproducible execution evidence, independent review, and applicable GOV-01 disposition.
