# SIEAA operational proof — read-only integrated cycle

**Scope:** first executable vertical slice for SIEAA-SYSDEV-001.  
**Status:** implementation candidate; CI evidence and GOV-01 review must be read back separately.  
**Capability boundary:** read-only validation profile only.

## What is executed

The workflow composes one real read-only lifecycle:

1. **IPRCC:** the existing BSO-00 Stage-I runner resolves the exact repository revision, tree, inventory, skill/domain route, manifests and evidence pointers.
2. **RWC:** the integrated-cycle runner compiles a deterministic work package bound to the PR base SHA, PR head SHA, changed-path allowlist, acceptance oracles and scope digest.
3. **AEES:** an ephemeral GitHub Actions worker executes only fixed validation commands. Checkout credentials are not persisted; repository permission is contents:read; subprocesses receive a minimal environment without tokens or secret variables.
4. **AVRE:** package validation, nine KM-04 typed-contract validation, KM-05 report validation, the SYSDEV regression suite, repository-derived SYSDEV graph assessment and exact Git blob verification are mandatory. Adaptive selection cannot remove them.
5. **EERW:** context package, work package, raw check logs, digests, exact revisions, limitations and an integrated-cycle receipt are uploaded as one inspectable workflow artifact.
6. **EDES:** the job reads back public Git refs for main and the PR head. Event payload is not treated as authoritative state. A mismatch blocks the integrated-cycle PASS.

## Explicit execution boundary

This implementation does **not** implement a write-capable execution sandbox, HSO/HACP adapter, durable Action Ledger, authorization issuer, nonce-consumption service, provider worker, native SYSDEV plugin-host invocation, or continuous event subscription.

The write-like operations WRITE, BRANCH_CREATE, COMMIT, MERGE, RELEASE, DEPLOY, MIGRATE, RESTORE, credential changes, permission changes and ruleset changes are blocked by design. A synthetic approval object is rejected. The workflow does not receive a write token and does not perform merge, release or deployment.

The GitHub-hosted runner is an ephemeral CI environment, not a dedicated OS-level sandbox. This proof does not claim OS-level network isolation or a production-grade worker-fencing service.

## Acceptance interpretation

A green workflow proves only that this exact PR head completed the fixed read-only checks and remote ref read-back without modifying the checked-out repository. It does not establish host invocation, HSO/HACP dispatch, write-capable AEES, continuous EDES, Gate A acceptance or SYSDEV Operational MVP acceptance.

The receipt must retain these states until separate evidence and GOV-01 decisions exist:

- Read-only vertical slice: TESTED only when the exact run receipt is PASS.
- Native host invocation: NOT_VERIFIED.
- HSO/HACP authorization integration: NOT_IMPLEMENTED.
- Write-capable sandbox: BLOCKED.
- Gate A: remains as recorded by the authoritative GOV-01 decision.
- SYSDEV Operational MVP: NOT_ESTABLISHED.
- GOV-01 technical review and authorization: separate records, not inferred from CI.

## Reproduction

The workflow is .github/workflows/sysdev-integrated-engineering-cycle.yml. It runs on pull requests to main that change this proof bundle and emits the sysdev-sieaa-readonly-cycle artifact. The artifact contains context-package.json, work-package.json, per-check logs and integrated-cycle-receipt.json.

## Failure and recovery

A failed or stale check remains FAILED/BLOCKED in the receipt. The workflow does not rewrite Notion status, retry mutations, clean a dirty target checkout, or bypass a governance gate. Fixes must be made on a new exact revision and produce a new run receipt; prior failure evidence remains part of the history.
