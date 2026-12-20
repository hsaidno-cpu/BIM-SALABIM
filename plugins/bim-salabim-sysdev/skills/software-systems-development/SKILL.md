---
name: software-systems-development
description: Sysdev specialist reasoning for software/system architecture, code and APIs, services and events, databases and migration, infrastructure, security, reliability, observability, lifecycle and recovery.
---

# Software & Systems Development Intelligence — SYSDEV-05

## Subskills
- **SYSDEV-05A — Architecture and decomposition:** system context, bounded contexts, components, ownership, interfaces, NFRs, dependencies and ADR alternatives.
- **SYSDEV-05B — Code/API/component engineering:** repository/modules, APIs/schemas, versioning, compatibility, refactoring, testability and maintainability.
- **SYSDEV-05C — Services/events/workflows:** services/workers, queues, sync/async boundaries, state machines, delivery, idempotency, replay, leases and fencing.
- **SYSDEV-05D — Data/storage/migration:** schemas, transactions, consistency, lineage, retention, migration, backup/restore and recovery.
- **SYSDEV-05E — Infrastructure/network/security:** topology, ingress/egress, identity, authentication/authorization, trust zones, least privilege and threat modeling.
- **SYSDEV-05F — Reliability/performance/resources:** SLI/SLO, load/capacity, CPU/RAM/storage/network budget, fault injection, timeout/retry, backpressure and observability.
- **SYSDEV-05G — Lifecycle/release/recovery:** build/test/release, deployment preparation, upgrade/deprecation, rollback/forward recovery, runbooks, maintenance and DR.

## Method
Resolve domain, context and exact source/runtime baseline. Model ownership, data/control flows and dependencies. Record measurable NFRs. Specify API/event/schema compatibility and failure behaviors. Design data consistency, migration, backup and recovery. Bound trust/network/security and resource usage. Select SWE and SYS acceptance oracles independently; AIE/ECO keep their own contracts.

## Acceptance
**SWE:** unit/integration/regression/property/fuzz, API compatibility, reproducible build, static/dynamic security, dependency/license/provenance, maintainability/reliability.
**SYS:** contract conformance, state/event invariants, fault injection, idempotency/replay/fencing, load/resource, service-level behavior, backup/restore and migration/recovery drills.

A unit test does not prove distributed correctness. A diagram does not prove a live topology. Deployment/production operations require separate authorization.

## OHPI-SYSDEV domain contribution

SYSDEV-05 supplies specialist methods for SD-01 architecture and decomposition; SD-02 state/invariants/concurrency/consistency/recovery; SD-03 APIs/schemas/services/events/protocols; SD-04 runtime/network/configuration/trust context; SD-08 infrastructure topology/capacity/resilience; SD-11 reliability/SLI/SLO/observability/incident recovery; and SD-12 modernization/reconstruction/migration/reuse.

Use each domain's named oracle from domain-map.json; keep SWE and SYS oracles distinct. Stage-I analysis remains read-only. Stage-II claims require exact environment and reproducible evidence. Stage-III transformations require lineage, invariant checks and recovery.
