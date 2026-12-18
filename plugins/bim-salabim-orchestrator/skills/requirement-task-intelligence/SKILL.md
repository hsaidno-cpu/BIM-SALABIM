---
name: requirement-task-intelligence
description: Use when translating BIM-SALABIM product requests, Notion knowledge, architecture proposals, user needs or workflow evidence into atomic requirements, dependency graphs, task candidates, readiness assessments, priorities and measurable acceptance criteria.
---

# Requirement & Task Intelligence

## Objective

Convert unstructured product intent into traceable, testable and decision-ready work proposals. This skill decides whether a task is sufficiently understood and eligible to be proposed; it does not authorize implementation or mutate program status.

## Subskills

- `REQ-04A` intent extraction.
- `REQ-04B` requirement decomposition.
- `REQ-04C` dependency and impact graph.
- `REQ-04D` task eligibility.
- `REQ-04E` priority/next-action selection.
- `REQ-04F` non-mutating work proposal.

## Procedure

1. Resolve the request's actual problem, user, desired outcome, context, constraints, scope-in, scope-out and risk of failure. Separate what the user asserted from inferred detail.
2. Retrieve relevant Notion requirements, roadmap revision, work-item records, related decisions and existing execution-input schema. Preserve canonical IDs, legacy aliases and source locators.
3. Decompose the request into atomic requirements. Each requirement needs source identity/revision, rationale, affected capability, explicit behavior, constraints, non-goals and observable acceptance criteria.
4. Build the dependency graph. Label each dependency `SATISFIED`, `ACCEPTED`, `IN_PROGRESS`, `BLOCKED`, `UNKNOWN` or `NOT_APPLICABLE`, with evidence. Identify circular dependencies, upstream blockers and outputs that become stale after a change.
5. Distinguish task candidate from work item. Never invent a Delivery Register record, ID, owner, approval, milestone or roadmap revision. Where no official work-item ID exists, label the proposal and cite its source page/record.
6. Evaluate eligibility across source authority, completeness, dependency status, acceptance/test oracle, repository baseline, license/data rights, permissions, rollback, resource limits, reversibility and expected value.
7. Prioritize using explicit criteria (impact, urgency, risk reduction, dependency centrality, reversibility, effort/cost and evidence readiness). Explain weights and sensitivity. Do not manufacture precise scores when inputs are unknown.
8. Return the minimum viable next step. Avoid expanding scope or adding a framework/library merely to make the roadmap look active.
9. For a task that can change state or artifacts, build a typed Task Contract through CTR-03 before EXE-07 is considered.

## BIM-SALABIM eligibility checks

- Product roadmap may still be DRAFT; no task may treat a draft as approved scope.
- Delivery Register state must be re-read from Notion; a dated snapshot is not live status.
- P0.2 hardware evidence can be a prerequisite to technology benchmarking and selection where specified by the current roadmap.
- P0.3 technology/license selection must not be treated as accepted merely because candidate repos were discovered.
- P0.4 BIM domain model and P0.5 standards authority require their own evidence/acceptance.
- The canonical application stack and application source baseline were not established in the dated repository baseline; design proposals cannot assume otherwise.
- AUT-01–AUT-03 labels in the automation contract are not existing Delivery Register IDs.

## Task-readiness output

For each candidate provide: task identity/source, objective, user value, proposed task mode, scope in/out, dependencies/evidence, exact target/baseline requirement, inputs, missing fields, risks, permissions, rollback, acceptance checks/test oracle, expected artifacts, gate result (`ELIGIBLE_TO_PLAN`, `HOLD`, `BLOCKED`, or `NOT_APPLICABLE`), confidence and next action.

Do not report `READY` or change Notion state on behalf of the register owner. `ELIGIBLE_TO_PLAN` means sufficient information for a plan, not permission to execute.
