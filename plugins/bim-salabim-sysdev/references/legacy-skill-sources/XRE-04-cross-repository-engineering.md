---
name: cross-repository-engineering
description: Use when a bounded engineering task changes or coordinates two or more repositories, including source alignment, adapters, coordinated PRs, cross-repository tests, and rollback.
---

# Cross-Repository Engineering

## Procedure
1. Resolve each repository independently and record owner/name, branch/ref, base SHA, permissions, source authority, retrieval timestamp.
2. Build a cross-repository dependency/change-impact graph. Identify required order and evidence invalidated by later changes.
3. Define one action scope with per-repository sub-scopes, allowed/excluded paths, exact operations, and rollback.
4. Keep commits/PRs independently reviewable. One repo's CI never proves another repo's correctness.
5. Apply changes in dependency order. Record exact SHA after each candidate commit and re-read before dependent operations.
6. Run clean-checkout and contract/integration tests against the exact SHA combination.
7. Record source compatibility, test matrix, CI runs, artifacts, and read-back for every repository.
8. Preserve partial successes and failed attempts. Continue safe independent tasks; stop only dependent tasks blocked by failure.
9. Do not update HSMART or HSO branches unless the user instruction explicitly includes that repository and operation.

## Output
Cross-Repository Change Plan, repository/SHA matrix, scoped diffs, integration receipts, reproducibility record, coordinated PR links, rollback plan, residual risks.
