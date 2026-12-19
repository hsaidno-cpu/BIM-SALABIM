# AEDC Decision Policy Reference

## Decision precedence
1. Read-only modes return READ_ONLY and never imply mutation.
2. Design/propose/prepare modes return PREPARE_ONLY.
3. Unresolved target or scope returns HOLD.
4. An action outside its instruction scope returns ESCALATE_SCOPE_EXPANSION.
5. An unresolved material consequence branch returns ESCALATE_MATERIAL_BRANCH.
6. Privileged operations not explicitly/conditionally included return ESCALATE_PRIVILEGED_OPERATION.
7. Irreversible/high-impact operations not expressly included return ESCALATE_IRREVERSIBLE_OPERATION.
8. Failed preconditions or unpassed conditional gates return HOLD without repeated approval.
9. Execution requires a valid IBA binding matching action ID, instruction digest, target repository, operation, base SHA, exact expected head SHA, scope digest, and CI/evidence disposition; the binding must be unexpired and its nonce unused.
10. Otherwise return EXECUTE_WITHIN_SCOPE.

## Material branch classification
A material branch is a decision between viable paths whose consequences meaningfully differ in:
- canonical ownership, control-plane authority, or system boundary;
- irreversible data transformation/loss or compatibility break;
- security posture, credential scope, permissions, or trust boundary;
- production deployment/release behavior;
- substantial cost, operational burden, resource use, recoverability.

Equivalent technical implementations or reversible refactors are not material branches; choose and record the best option.

## Conditional approval
A conditional instruction authorizes the named operation only after acceptance gates are evidenced. Before gates pass, return HOLD_CONDITIONAL_GATE and continue independent safe work. When gates pass, revalidate the same binding and proceed without asking again.

## Recovery
Retries are permitted only for bounded idempotent actions with recorded attempt limits/backoff. Rollback preserves before/after state and evidence. A destructive or out-of-scope rollback is never assumed authorized.

## Non-goals
The reference policy is not an identity provider, cryptographic approval signer, nonce database, job scheduler, Action Ledger, global orchestrator, repository executor, or runtime activation service.
