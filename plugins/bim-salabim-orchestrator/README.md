# BIM-SALABIM Orchestrator

Private, skills-first plugin package. Version 0.1.0.

## Purpose

Coordinate BIM-SALABIM knowledge and engineering work as an evidence-driven path:

`Notion source → source graph → requirements and dependencies → typed task contract → governance gate → bounded change → exact-SHA validation → evidence reconciliation`.

This plugin is a reasoning and workflow layer. It is not a runtime scheduler, project database, Action Ledger, BIM authoring engine, engineering solver, or approval authority.

## Skill architecture

- `bim-master-orchestrator`: master router and lifecycle controller.
- `source-intelligence-aut01`: recursive source inventory and reconciliation.
- `engineering-foundation-aut02`: GitHub repository baseline and CI/security readiness.
- `integration-contract-aut03`: event, task, authorization, receipt, idempotency, and gate contracts.
- `requirement-task-intelligence`: requirement interpretation, dependency graph, and task eligibility.
- `bim-lifecycle-aiil`: WT-01 lifecycle, AIIL, BIM-IR, and professional-engineering boundaries.
- `floss-reuse-intelligence`: candidate discovery, license/provenance screening, reuse modes, and build-vs-reuse analysis.
- `bounded-engineering-execution`: exact-scope, explicitly authorized GitHub operations.
- `verification-evidence-assurance`: test oracles, exact-SHA validation, independent review, and evidence receipts.
- `knowledge-reconciliation`: Notion/GitHub authority separation, synchronization, lineage, and preservation.

Each domain skill carries its own subskill IDs, trigger conditions, inputs, outputs, dependencies, and stop rules. The canonical map is in `references/skill-taxonomy.md`.

## Integration assumptions

The plugin references the user's existing Notion and GitHub app connections through `.app.json`. It does not invent a remote MCP endpoint or provision a server. Actual connector availability and permissions must be checked at invocation time.

## Safety and maturity

The BIM-SALABIM Smart Automation Architecture & Engineering Execution Contract v0.1, AIIL v0.3, ACA, DCE, SDAE, ACIE, and FLOSS reuse documents are treated according to their recorded draft/proposal status. AUT-01–AUT-03 are provisional package labels, not existing Delivery Register IDs. No source text, skill, PR, or plugin creation authorizes runtime automation, Notion mutations, repository administration, merge, release, deployment, or autonomous coding.

## Source baseline

See `references/project-baseline-and-authority.md`, `references/automation-contract-and-gates.md`, `references/wt01-and-aiil-domain-map.md`, and `references/floss-reuse-policy.md`.
