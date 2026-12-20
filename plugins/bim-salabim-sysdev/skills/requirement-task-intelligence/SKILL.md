---
name: requirement-task-intelligence
description: Translate Sysdev needs, Notion decisions, incidents and architecture proposals into atomic requirements, dependency graphs, task eligibility, priorities and acceptance criteria.
---

# Requirement & Task Intelligence — REQ-04

## Subskills
- **REQ-04A:** Intent extraction: user/problem, outcome, context, constraints, scope.
- **REQ-04B:** Atomic requirements, source links, rationale, acceptance criteria and oracles.
- **REQ-04C:** Component/service/data/API dependency and impact graph.
- **REQ-04D:** Eligibility across authority, dependencies, rights, permissions, feasibility and recovery.
- **REQ-04E:** Prioritize impact, urgency, risk, reversibility, effort and dependency centrality.
- **REQ-04F:** Non-mutating work proposal without invented official IDs or status changes.

Choose SWE or SYS oracle explicitly. Define fixtures, workload, environment and negative cases. Label unknown dependencies and blockers. Return minimum viable next action, missing data, risks, permission needs and readiness state. Compile a typed Task Contract before execution.

## OHPI-SYSDEV domain contribution

REQ-04 supports SD-01 architecture/NFR requirements; SD-03 interface/schema/compatibility requirements; SD-07 traceable decomposition, dependencies, bounded work packages and acceptance; SD-10 cost/resource constraints and uncertainty; SD-12 modernization/migration goals, invariants, lineage and recoverability.

Every requirement identifies source/rationale, supported scope, measurable acceptance, domain oracle and evidence. Stage-I output is a non-mutating proposal, not repository change authorization.
