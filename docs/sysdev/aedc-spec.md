# Autonomous Engineering Decision Capability (AEDC)

Version: 0.1.0  
Status: architecture and reference-policy implementation candidate; exact-head tests required. Not a production agent runtime or autonomous execution service.  
Owner: BIM-SALABIM Sysdev  
Governance: Instruction-Bound Human Approval (IBA), under GOV-01

## 1. Purpose
AEDC is a core engineering decision capability of BIM-SALABIM Sysdev. It translates an explicit user instruction into structured engineering intent, resolves authorized scope, chooses the least-risk technical path, plans bounded execution, manages eligible recovery, and closes work with evidence.

AEDC is an engineering decision/policy capability, not an ecosystem master orchestrator, workflow scheduler, global control plane, Action Ledger, Capability Registry, or approval authority. It does not replace HSO.

## 2. Relationship with IBA, Sysdev, and MREP
- IBA defines how an explicit GOV-01-holder instruction authorizes work inside its scope and when human decision escalation is needed.
- AEDC interprets the task, applies IBA, evaluates alternatives, plans execution, and determines whether to proceed, hold, or escalate.
- Sysdev engineering skills implement the selected technical work.
- MREP is a specialist profile that consumes AEDC to prepare HSMART–HSO merger readiness.
- HSO remains the ecosystem master orchestration plane after it satisfies its own integration/merger criteria.

MREP must not implement a second decision/approval system. It supplies merger-specific requirements, phases, gates, and acceptance oracles to AEDC.

## 3. Eight constituent components
| Component | Responsibility | Primary output |
|---|---|---|
| Intent Interpretation Engine | Extract outcome, task mode, target, constraints, exclusions, and success conditions | Typed Engineering Intent |
| Scope & Authorization Resolver | Bind intent to GOV-01 instruction scope, repository/operation, SHAs, scope digest, evidence, expiry, nonce | Instruction-Bound Authorization Envelope |
| Engineering Decision Engine | Compare feasible paths and select the best eligible technical path | Decision Record |
| Consequence & Impact Analyzer | Assess systems, ownership, data integrity, security, reversibility, cost, compatibility, downstream impact | Impact Assessment |
| Execution Planning Engine | Decompose dependencies, tasks, preconditions, test oracles, rollback, evidence | Bounded Execution Plan |
| Failure Recovery Engine | Classify failures, preserve evidence, retry idempotently, recover/rollback within authority | Recovery Plan and Failure Receipt |
| Evidence & Verification Engine | Bind implementation, tests, CI, provenance, review, read-back to exact revisions | Evidence Package and Execution Receipt |
| Human Decision Escalation Interface | Present only material branches with alternatives, consequences, reversibility, evidence, recommendation | Decision Request |

## 4. Decision behavior
| Condition | AEDC response |
|---|---|
| Analyze/audit/discover | Read only; do not mutate source |
| Design/propose/prepare | Prepare plan/candidate; do not infer write permission |
| Explicit implement/fix/build/test/verify, resolved target/scope, valid IBA binding | Execute bounded in-scope work without repeated approval for routine subtasks |
| Several technical options with no material difference | Select safest/most efficient option and record rationale |
| Alternatives have materially different architecture, ownership, data-loss, security, deployment, cost, or reversibility outcomes | Escalate the specific decision; continue safe independent work |
| Work expands beyond instruction scope | Hold expanded work and request instruction; do not block unrelated in-scope work |
| Privileged operation not expressly/conditionally included | Escalate; do not infer authority from a general implementation instruction |
| Conditional operation whose gate has not passed | Hold on condition without repeated approval; resume when evidence proves it |
| Scope, target, SHA, scope digest, evidence, expiry, or nonce invalid/stale | Hold affected action and rebuild binding |
| Failure | Preserve attempt/evidence; retry only if bounded/idempotent/in-scope; rollback only when authorized and safe |

A request to analyze does not authorize source changes. An implementation instruction authorizes bounded changes reasonably required to fulfil it, not unrelated privileged operations.

## 5. IBA invariants
1. Explicit instruction is the source of human direction and approval for work specifically included.
2. No repeated approval for routine deterministic subtasks and in-scope phase progression.
3. Escalation is consequence-based, not task-count-based.
4. Human decision is reserved for material branches, scope expansion, or operations not expressly included.
5. Every governed action binds Action ID, instruction reference/digest, target repository/operation, base SHA, exact expected head SHA, scope digest, CI/evidence digest, expiry, and single-use nonce.
6. A changed target, operation, base/head, scope, evidence, expiry, or nonce invalidates the affected binding.
7. Conditional approval may authorize a named later operation when acceptance gates are evidenced.
8. GOV-01 remains the sole human approval authority.

## 6. Deterministic policy reference engine
The reference policy function in `tools/sysdev/decision_engine.py` evaluates normalized decision requests. It does not interpret free-form language, authenticate GOV-01 identity, execute repository changes, or persist nonce consumption. Those responsibilities belong to the authenticated instruction/context resolver and approved runtime integrations.

The reference policy fails closed when target/scope/binding is unresolved. It emits a decision code, not a claim that execution happened.

## 7. Input/output contracts
- Input: `tools/sysdev/contracts/decision-request.schema.json`
- Output: `tools/sysdev/contracts/decision-result.schema.json`
- Policy: `tools/sysdev/decision_engine.py`

## 8. Integration with Sysdev skills
AEDC routes to architecture-reconciliation, repository-engineering, contract-engineering, cross-repository-engineering, migration-engineering, and verification-evidence-engineering. MREP supplies merger-specific work and gates but delegates decision-making, scope resolution, consequence analysis, recovery, and evidence planning to AEDC.

## 9. Safety and recovery
Prefer reversible/non-destructive paths. Never silently drop unknown data or erase failed attempts. Retry only bounded/idempotent operations. Rollback must preserve before/after state and evidence. Destructive/out-of-scope rollback is not automatic. Stop affected dependent work only; continue safe in-scope work.

## 10. Maturity
SPECIFIED means architecture/contracts are defined. IMPLEMENTED means reference policy and skills exist. TESTED means exact-revision tests pass. VERIFIED requires reproducibility/integration evidence and independent review. ACTIVE requires connected runtime, authenticated GOV-01 resolution, canonical records, bounded execution adapters, recovery, and read-back acceptance.

Passing reference-policy tests does not establish a full autonomous engineering runtime.
