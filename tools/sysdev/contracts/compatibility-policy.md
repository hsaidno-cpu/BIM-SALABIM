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
