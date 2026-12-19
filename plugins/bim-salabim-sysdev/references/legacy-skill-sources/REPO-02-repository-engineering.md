---
name: repository-engineering
description: Use for exact repository discovery, code/artifact inventory, branch/SHA baselines, build/test/dependency analysis, CI forensics, license/security assessment, and reproducibility.
---

# Repository Engineering

## Procedure
1. Read owner/name, visibility, default branch, exact target ref and SHA, retrieval time, permissions, and relevant PR/workflow state.
2. Enumerate the complete tree at the exact SHA. Preserve paths, object types, blob/tree identities, and sizes where available.
3. Inspect manifests, source, schemas, workflows, tests, build scripts, dependency locks, licenses, generated files, and ownership metadata.
4. Read exact workflow run/job/step/log/artifact/tested-SHA; a workflow file alone is not execution evidence.
5. Build dependency/version/provenance/license matrix. Identify lockfile drift, unsupported ranges, runtime incompatibility, and supply-chain exposure.
6. Define clean-checkout reproduction and capture environment/toolchain versions.
7. Distinguish PRESENT, IMPLEMENTED, EXECUTED, PASSED, FAILED, SKIPPED, NOT_RUN, UNKNOWN, and NOT_APPLICABLE.
8. Report gaps and remediation with exact evidence locators.

## Required output
Repository Baseline Manifest, full path inventory, dependency matrix, CI/security findings, reproducibility manifest, next eligible action.

## Stop conditions
Stop readiness claims when tree inventory is incomplete, SHA changed, build/test oracle unknown, permissions/rights unresolved, or evidence cannot be read back.
