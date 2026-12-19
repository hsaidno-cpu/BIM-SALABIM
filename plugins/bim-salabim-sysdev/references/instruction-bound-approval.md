# Instruction-Bound Human Approval (IBA)

Version 0.1.0. Scope: BIM-SALABIM Sysdev and MREP.

## Rule

An explicit instruction from the GOV-01 holder is both direction and human approval for the work specifically included in that instruction. Do not ask again for routine deterministic subtasks, reversible implementation steps, tests, evidence capture, or in-scope phase progression.

## Execution classifier

| User instruction | Default interpretation |
|---|---|
| Explain / analyze / audit | Read-only; no source mutation implied |
| Design / propose / prepare | Produce plans, contracts, or candidate patches; no unrelated operational action |
| Implement / fix / build | Execute bounded implementation necessary to satisfy the instruction |
| Test / verify | Run the named or required checks and preserve receipts |
| Merge / release / deploy | Authorized only when that operation is explicitly or conditionally included |
| Change credentials, permissions, rulesets, policy, or autonomy | Authorized only when explicitly included with exact target and scope |

## No repeated approval

Do not ask for a new approval merely because one authorized task contains multiple deterministic subtasks or lifecycle phases. Record the originating instruction, its scope, and the derived action envelope.

## Material branching

Escalate only if viable alternatives have materially different consequences, including system ownership changes, incompatible architecture choices, irreversible data operations, security/permission changes, deployment posture, or material scope/cost/risk changes. Present options, consequences, reversibility, evidence, recommendation, and safe work that can continue.

## Authorization binding

Every governed execution record must bind Action ID, target repository and operation, base SHA and exact expected head SHA, scope digest and allowed/excluded path set, relevant CI/evidence disposition and digest, expiry, single-use nonce, originating instruction reference/digest, and execution/read-back receipt.

A binding mismatch invalidates the affected action. Do not silently stretch an old instruction to a new repository, operation, scope, or material consequence. Do not ask for repeated approval where the action is unchanged and remains in scope.

## Preservation and recovery

Prefer reversible/non-destructive operations. Preserve failed attempts, negative tests, rejected alternatives, partial outputs, and recovery evidence. Never conceal a failure to claim success.
