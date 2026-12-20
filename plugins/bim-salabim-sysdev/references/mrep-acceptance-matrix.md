# MREP acceptance matrix

| ID | Acceptance area | Minimum evidence | Blocking condition |
|---|---|---|---|
| MRA-01 | Repository identity | Owner/name, default branch, target refs, permissions, retrieval timestamp | Ambiguous or inaccessible repository |
| MRA-02 | Exact baseline | Per-repository base SHA, complete tree/path inventory, source lineage | SHA/tree missing or stale |
| MRA-03 | Architecture compatibility | Component map, boundaries, canonical owners, incompatibility list, reviewed decisions | Unresolved critical ownership conflict |
| MRA-04 | Capability ownership | Capability IDs, canonical owner, consumers, duplicate/overlap disposition | Competing global owner or duplicate control plane |
| MRA-05 | Contract compatibility | Versioned schemas, compatibility table, positive/negative fixtures, event/action/approval/receipt semantics | Contract ambiguity or incompatible state semantics |
| MRA-06 | Database/migration | Schema diff, migration ordering, forward/rollback/reapply receipts, data-integrity tests | Unproven rollback/data-loss risk |
| MRA-07 | Source implementation | Exact base/head SHAs, path scope, reproducible build, implementation diff | Scope drift or non-reproducible build |
| MRA-08 | Dependency compatibility | Version matrix, provenance/license, SBOM, security findings | Unresolved high-impact dependency/license risk |
| MRA-09 | Test completeness | Test oracle, fixtures, positive/negative/integration/regression results, exact-SHA CI | Missing required test or CI on another SHA |
| MRA-10 | Security posture | Trivy, Gitleaks, Syft, zizmor, Scorecard results where applicable; finding disposition | Unresolved critical/high finding or missing required evidence |
| MRA-11 | Reproducibility | Clean checkout, commands, versions, environment, artifacts, logs and digests | Cannot reproduce claimed result |
| MRA-12 | Independent review | Reviewer identity/role, exact reviewed SHA, findings, disposition | Executor self-review presented as independent |
| MRA-13 | Governance | Instruction reference, Action ID, target/operation, base/head, scope digest, CI/evidence, expiry, nonce | Invalid, stale, reused, or out-of-scope authorization |
| MRA-14 | Critical-path gate | PC-003/PC-006/PC-007 read-back; PC-007 acceptance before KM2 | KM2 proposed before PC-007 passes |
| MRA-15 | Merger package | Compatibility report, unresolved risks, rollback, acceptance, GOV-01 decision evidence | Missing evidence or explicit merger instruction |

MRA-01..MRA-15 are MREP acceptance identifiers. They do not replace the authoritative HSMART 9E rubric, PC work-item definitions, HSO gates, or GOV-01 records.
