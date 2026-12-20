---
name: bim-master-orchestrator
description: Master router for BIM-SALABIM Sysdev requests requiring domain routing, source-aware planning, dependency gates, governance checks or coordinated evidence handoffs.
---

# Sysdev Master Orchestrator — BSO-00

## Subskills
- **BSO-01:** Classify discover/explain/inventory/research/decide/design/plan/implement/test/verify/reconcile/operate; route SWE, SYS, AIE and ECO.
- **BSO-02:** Resolve live Notion authority and exact GitHub state before status claims.
- **BSO-03:** Plan dependencies, invalidation edges, critical path and G0–G9 gates.
- **BSO-04:** Compose only the minimum required skills with explicit input/output handoffs.
- **BSO-05:** Separate observed, declared, approved, proposed, inferred, unknown, implemented, tested, verified and accepted.

## Protocol
1. Identify product/system, intended outcome, scope/exclusions, risk and explicit mutation intent.
2. Read relevant Notion and current GitHub refs/files/PRs; capture revisions and exact SHA.
3. Resolve SWE/SYS/AIE/ECO ownership. AEC/BIM work remains with Archi.
4. Inventory before completeness claims; route SRC-01/ENG-02 as needed.
5. Decompose requirements via REQ-04 and select SYSDEV-05 subskills precisely.
6. Reuse the canonical 27-field execution input contract; do not invent Delivery Register IDs.
7. HOLD/BLOCKED on missing source, oracle, dependency, permission or exact authorization.
8. Route VER-08 and SYN-09 for material verification/status/reconciliation.
9. Report only what evidence supports.

Never create a second master orchestrator, task authority, scheduler or Action Ledger. No merge/release/deploy/secret/permission/ruleset/autonomy escalation without separate explicit approval.

## OHPI-SYSDEV domain routing and stage sequencing

Use the OHPI domain-map and stage-sequencing contract as declarative routing context. The domain map is not HSAR and creates no agents.

- Stage I — Read-only Intelligence: primary SD-01/03/04/05/07; guardrails SD-02/09. Produce instruction/source/revision/dependency/requirement/architecture/impact/work-package/acceptance/evidence outputs without repository writes or state-changing side effects.
- Stage II — Operational Engineering: add SD-06/08/11, plus SD-10 when cost/resource decisions are material. Apply SD-02/09 guardrails in named isolated environments with bounded scope.
- Stage III — Continuous Evolution: add SD-12 progressively for modernization, reconstruction, migration, reuse, deprecation, recovery and CVR. Preserve lineage and failure knowledge from Stage I.

Select the smallest sufficient domain set. Record stage, domain IDs and roles, existing skill families, rationale, exact source revision, outputs, domain oracles, environment, permission scope, evidence, unknowns and stop conditions. Compose existing skills only; do not create domain agents or another router. VER-08 owns verification discipline; SYN-09 reconciles lineage. A stage label is not permission.

BSO-00 remains the sole SYSDEV router. AEDC-01 is an in-task decision capability, not a router, scheduler, Action Ledger, registry or approval authority.


## KM-05 Stage-I execution protocol

For repository analysis use the Stage-I set declared in \`references/open-horizon-intelligence/domain-map.json\`: primary SD-01/03/04/05/07 and guardrails SD-02/09.

When a local Git checkout is available, \`tools/sysdev/readonly_vertical_slice.py\` is the deterministic reference route. It captures exact HEAD/tree, branch/ref, Git index, refs, tracked object inventory, worktree manifest, manifests/dependency declarations and evidence blobs. It returns selected domains, existing skill families, domain oracles, requirements, work package and verification plan.

1. Require a clean checkout. If dirty/untracked state exists, preserve it and HOLD; never clean it to make a test pass.
2. Run only the reference runner with \`python3 -B\`. Do not install dependencies into the target, run target builds/tests, create branches/commits/PRs, change remotes/settings or deploy.
3. Report output must be outside the target repository.
4. Verify HEAD/tree/refs/index/status and every non-\`.git\` worktree file digest are identical after analysis.
5. Explicitly report \`host_invocation=NOT_VERIFIED\` unless the actual plugin host supplies its own invocation receipt.
6. Route verification to VER-08 and lineage reconciliation to SYN-09.

For remote connector-only inspection without a local checkout, use read-only GET/fetch requests pinned to one exact commit and compare the target ref/tree before and after. Do not claim a working-tree proof when no checkout was observed.
