# SYSDEV Contract Compatibility Policy v0.2.0

**Status:** Candidate pending independent technical review.

Each typed envelope declares its own contract version. Bundle version is independent of plugin package version. During the pre-1.0 phase, a change in the MAJOR compatibility class advances the minor line (for example, 0.1.x to 0.2.0); after 1.0.0, it advances the major component. PATCH means no semantic payload change; MINOR means additive optional metadata; MAJOR means field removal/rename, requiredness/meaning change, ownership change, digest canonicalization change, or permission/failure behavior change. Unknown major versions and unrecognized authority/required enum values fail closed.

Compatibility invariants:
1. Reuse the existing \`docs/contracts/execution-input-contract.json\` v1.0.0 (27 records); do not replace or fork it.
2. Add typed Intent/Source/Requirement/WorkPackage/Decision/AuthorizationReference/ExecutionReceipt/Evidence/LifecycleState envelopes by reference.
3. Any schema change includes valid/invalid fixtures and compatibility checks.
4. Domain acceptance oracles remain domain-owned.
5. Development maturity, evidence confidence, authorization scope and deployment state remain orthogonal.
6. Stage labels, CI passes, recommendations and skill routing are not execution permission.
7. No local Action Ledger, duplicate Capability Registry or secondary approval authority.
8. Authorization references bind Action ID, target, operation, base SHA, expected head SHA, scope digest, CI evidence digest, expiry and single-use nonce.

JSON object digests use UTF-8, lexically sorted keys, no insignificant whitespace, Unicode preserved, arrays in semantic order, and prefix \`sha256:\`. No source normalization without a versioned normalization profile.

The bundle remains \`CANDIDATE_PENDING_INDEPENDENT_TECHNICAL_REVIEW\` until an independent reviewer inspects schema compatibility, fixtures, authority, negative cases and evidence read-back. CI PASS is not architecture acceptance.


## Candidate migration: typed envelope 0.1.0 → 0.2.0

The 0.2.0 bundle is a pre-acceptance breaking-contract revision. It does not change the canonical legacy execution-input contract v1.0.0 (27 records), which remains preserved and unchanged.

| Envelope | 0.1.0 → 0.2.0 change | Consumer handling |
| --- | --- | --- |
| Intent | `scope.included` must contain at least one explicit item. | Reject empty scope; do not infer or auto-fill included paths. |
| Source | `revision_id` and `ref` remain required; `commit_sha` is conditionally required for GitHub/local repository sources, while non-Git sources may use their own immutable revision identity. | Preserve source-specific identity; do not invent a commit/blob SHA for Notion or another non-Git source. |
| AuthorizationReference | Accept `MIGRATE` as the preferred operation spelling and retain `MIGRATION` as a legacy alias. | Existing 0.1.0 `MIGRATION` references remain recognizable; older consumers may continue emitting `MIGRATION` until upgraded. |
| ExecutionReceipt | Accept both `MIGRATE` and `MIGRATION`; cross-envelope validation normalizes the alias. Execution starting at or after `expires_at` is invalid. | New producers should emit `MIGRATE`; expiry is exclusive. Never extend authorization based on receipt timestamps. |

### Historical compatibility boundary

- 0.1.0 typed envelopes are historical candidate records. Preserve their original bytes, source SHA and evidence; do not rewrite historical receipts to appear as 0.2.0.
- No accepted runtime consumer or automatic 0.1.0 typed-envelope migration service is claimed. Unsupported versions must fail closed for authorization-bearing execution.
- Any future reader/migrator must explicitly identify the source version, validate against that version's schema, transform into 0.2.0 without inventing missing identity/scope, and emit a migration receipt with input/output digests and lineage.
- The existing 27-field execution-input contract v1.0.0 remains unchanged and is not subsumed by these typed-envelope versions.

The 0.2.0 bundle remains `CANDIDATE_PENDING_INDEPENDENT_TECHNICAL_REVIEW` until an independent reviewer adjudicates the version bump, migration policy, fixtures, authority, negative cases and exact-SHA evidence.
