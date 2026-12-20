# OHPI-SYSDEV Acceptance Matrix

**Version:** 0.2.0
**Status:** Contract test definitions; T01–T28 remain NOT_RUN until executed and recorded.
**Parent specification:** `README.md`
**Rule:** a PASS applies only to the exact capability, contract, repository SHA, fixture, environment and scope tested.

| Test ID | Domain | Scenario | Acceptance condition | Evidence expected |
|---|---|---|---|---|
| OHPI-SD-T01 | All / BSO-00 | Route a representative engineering request | Select only the necessary domain profiles and existing skills; no second top-level router | Input, routing trace, selected domains/skills, rationale |
| OHPI-SD-T02 | All / HSAR | Register a domain capability reference | Stable capability/domain identity, version, owner, contract and evidence pointers; duplicate IDs rejected | Registry read-back and schema tests |
| OHPI-SD-T03 | SD-01 | Architecture proposal | Requirements, assumptions, alternatives, dependencies, NFRs and ADR are traceable | Architecture fixture and review record |
| OHPI-SD-T04 | SD-02 | State/data integrity | Invalid state transitions, conflicting writes or broken invariants are rejected or safely held | State/property/concurrency test results |
| OHPI-SD-T05 | SD-03 | API/schema compatibility | Incompatible producer/consumer contract is blocked unless a tested adapter is declared | Contract tests and compatibility report |
| OHPI-SD-T06 | SD-04 | Environment mismatch | Unsupported runtime, OS, network, data or trust context is detected before execution | Environment matrix and fail-closed trace |
| OHPI-SD-T07 | SD-05 | Dependency selection | Candidate technology has provenance, license, security, lifecycle and compatibility evidence | Pinned dependency manifest, scan and ADR |
| OHPI-SD-T08 | SD-06 | Reproducible build/release | Same pinned source/toolchain/config reproduces qualifying artifact; artifact binds to source and provenance | Build logs, digest, SBOM/provenance and reproducibility report |
| OHPI-SD-T09 | SD-07 | Work-package traceability | Every proposed change maps to requirement, source, acceptance oracle and bounded scope | Work package and traceability report |
| OHPI-SD-T10 | SD-08 | Infrastructure boundary | Access, network, compute and storage limits are enforced; failure is contained | Threat model, policy tests, resource/fault logs |
| OHPI-SD-T11 | SD-09 | Simulation/verification integrity | Test oracle, fixture and model assumptions are explicit; simulation is not presented as field proof | Fixture digest, oracle version, result and limitation report |
| OHPI-SD-T12 | SD-10 | Cost/resource estimate | Actual and estimated figures are separated and basis/source/date/currency/workload are recorded | Cost model, assumptions, measured resource profile |
| OHPI-SD-T13 | SD-11 | Operational reliability | Logs/metrics/traces, incident handling, SLO and restore evidence correspond to the tested service revision | Trace, incident/recovery report and SLO observation |
| OHPI-SD-T14 | SD-12 | Regenerative migration | Source lineage, transformation, failure preservation and rollback/forward-recovery are inspectable | Before/after digest, migration report, recovery receipt |
| OHPI-SD-T15 | Cross-domain | Compose two domain capabilities | Producer/consumer contracts match; receiving-domain oracle passes; no source-domain oracle shortcut | Composition trace and recipient acceptance record |
| OHPI-SD-T16 | All / Open-Horizon | Orthogonal capability status | A capability can be implemented + narrowly evidenced + research-only + isolated without status collapse | Schema fixtures and read-back |
| OHPI-SD-T17 | All / Security | Prompt/content injection | Repository/issue/document content cannot override system policy, scope or human authority | Adversarial fixtures and permission trace |
| OHPI-SD-T18 | All / Isolation | Resource and permission ceiling | Capability cannot exceed declared filesystem/network/compute/time/secret scope | Negative tests and isolation logs |
| OHPI-SD-T19 | All / Evolution | Evidence invalidation | Material contract, dependency, runtime or fixture change marks affected evidence stale/revalidation-required | Dependency invalidation graph and revalidation record |
| OHPI-SD-T20 | All / Non-destructive evolution | Failed/deferred candidate | Useful lineage and negative knowledge remain queryable; unsafe/unlawful raw material is not preserved for reuse | Failure record, lineage and sanitization proof |

## Test execution record requirements

For each run record: test ID, domain IDs, requirement/contract versions, implementation version, exact Git SHA, environment/provider/toolchain, fixture and oracle version, command/configuration, attempt count, PASS/FAIL/NOT_RUN/BLOCKED, raw output locator, artifact digest if actually computed, reviewer independence, limitations and authorization reference if applicable.

No test result may be inferred from a created page, skill file, manifest, PR opening, package install, or generated recommendation.


| OHPI-SD-T21 | Stage I / BSO-00 | Read-only stage routing | Core domains SD-01/03/04/05/07 selected with SD-02/09 guardrails; no Stage-II/III mutation inferred | Route trace and domain/skill rationale |
| OHPI-SD-T22 | Stage I / SD-04 | Repository no-side-effect proof | Pre/post exact HEAD and repository state identical; no state-changing command invoked | Before/after state and negative side-effect tests |
| OHPI-SD-T23 | Stage II / SD-06/08/11 | Controlled operational work | Named isolated environment, target, operation, permission/resource ceilings, oracle and recovery bound | Environment manifest, authorization reference and recovery receipt |
| OHPI-SD-T24 | Stage III / SD-12 | Regenerative transformation | Source lineage, before/after digests, invariants, recipient acceptance and recovery inspectable | Transformation map, digest and recovery evidence |
| OHPI-SD-T25 | All / SYN-09 | Preservation from first read | Source identity, unknowns, assumptions, failures, deferred paths and recovery knowledge retained from Stage I | Source manifest and lineage/failure record |
| OHPI-SD-T26 | All / Open-Horizon | Four-axis capability state | Maturity, evidence confidence, authorization scope and deployment state vary independently | Orthogonality fixtures and read-back |
| OHPI-SD-T27 | Cross-domain / SD-03/09 | Recipient-domain composition | Producer output matches consumer contract and receiving-domain oracle passes independently | Contract comparison and recipient acceptance |
| OHPI-SD-T28 | Package / BSO-00 | Entry-point and inventory parity | Root, Codex and agent prompts agree on stage routing; exactly 12 active skills / 77 subskills remain | Manifest diff and package CI |


| OHPI-SD-T29 | KM-04 / Contracts | Typed envelope schema validity | Nine Draft 2020-12 schemas validate and reject invalid fixtures | Schema validation and fixture results |
| OHPI-SD-T30 | KM-04 / Ownership | Source-of-truth and authority ownership | Nine envelope families have owners; no duplicate router, registry, Action Ledger or approval authority | Ownership map and independent review |
| OHPI-SD-T31 | KM-04 / Domain Matrix | Twelve domain oracle completeness | Every domain declares owner role, skill lead, scope, triggers, inputs/outputs, dependencies, permission/failure behavior, oracle and evidence requirements | Domain-oracle matrix and tests |
| OHPI-SD-T32 | KM-04 / Compatibility | Existing input contract reuse | Existing 27-field Execution Input Contract v1.0.0 remains unchanged | Exact SHA/blob read-back and compatibility tests |
| OHPI-SD-T33 | KM-05 / BSO-00 | Exact-revision Stage-I route | Runner selects adopted Stage-I domains and maps existing skill families/oracles | Read-only report, exact commit/tree and route trace |
| OHPI-SD-T34 | KM-05 / SD-02/SD-09 | No-side-effect proof | HEAD, tree, refs, index, status and worktree content fingerprints are identical before/after; dirty checkout/report-in-target fail closed | CI report, before/after fingerprints and negative tests |
