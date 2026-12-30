# MAR implementation candidate — SYSDEV internal composite capability

**Date:** 30 December 2026 (Asia/Makassar)  
**Repository target:** `hsaidno-cpu/BIM-SALABIM`  
**Exact base:** `8097097b3791f2f56eb69af0e898ebd6bc8263624bfb06ccd58f7bca67e85d31`  
**Patch shape:** additive new paths only; no existing file changed  
**Capability:** `SYSDEV-CAPABILITY-MAR-001` (proposed; HSAR registration pending)

## 1. Implementation decision

MAR is implemented as an internal package under `tools/sysdev/mar/`. It reuses SYSDEV's existing exact-source repository context compiler, typed contracts, read-only runner, evidence patterns, and testing conventions. It does not become a plugin, orchestrator, worker runtime, database, or Action authority.

## 2. Workpackage coverage

| Blueprint WP | Implementation surface | Current technical coverage | Remaining gap |
|---|---|---|---|
| WP-00 Architecture & Contract Foundation | `contracts.py`, `schemas/`, `migration-profiles.json` | Evidence, failure, check, plan, and benchmark fixture schemas; cross-field validators; four profile descriptors | Full normative architecture and schema freeze still require GOV-01 review; actual host/runtime envelope mapping remains HSO-gated |
| WP-01 Repository & Migration Forensic Intelligence | `forensics.py`, `comparison.py`, `identity.py` | Adapter over exact-SHA SYSDEV compiler; path/blob metadata, raw SHA-256, path collisions, manifest delta, conservative rename candidates, exact identity crosswalk | Original 864 manifest and canonical 28/30 input rows not recovered; local integration test against parent compiler is included but skipped in this standalone harness |
| WP-02 Failure Intelligence & RCA | `failure_intelligence.py` | CI/log taxonomy, observed state, impact fields, persistence/recoverability, evidence-linked hypotheses, strict confirmed-root-cause gate | Live CI/run ingestion connector and current incident fixture rebinding not implemented |
| WP-03 Preflight & Dependency Planner | `profiles.py`, `preflight.py`, `handoff.py` | Profile-specific required fields/checks, evidence-backed acyclic DAG, deterministic order, fail-closed readiness, freshness digest, review-only HSO packet | No live HSO endpoint/API or Action-creation integration; no governed execution |
| WP-04 Differential Assurance & Regression | `comparison.py`, `identity.py`, tests | Structural/content SHA comparison and exact identity reconciliation | Semantic, behavioral, host, and production assurance need domain oracles/source-bound integration fixtures |
| WP-05 Recovery Simulation Engine | `recovery_simulation.py`, tests | Synthetic in-memory checkpoint/crash/resume/idempotency/rollback-to-checkpoint | No production/database restore or real target recovery, intentionally |
| WP-06 Controlled Migration & Recovery Integration | `handoff.py` | Review-only HSO packet with explicit no-Action/no-dispatch/no-authorization semantics | Actual execution remains blocked pending accepted HSO/HACP interfaces and gates |
| WP-07 Evidence & Recovery Workbench | `evidence.py`, `workbench.py` | Content-addressed artifacts and in-memory read-only projection | No separate persistence or lifecycle store; UI/read model integration is future work |

## 3. Five benchmark corpus states

The benchmark harness implements the expected decision logic and includes five versioned synthetic descriptors. This does not close historical benchmark acceptance.

| Benchmark | Synthetic behavior tests | Historical evidence state |
|---|---|---|
| B01 864 vs 869 paths | Enforces 864/869 counts, outputs row-level path/blob diff | BLOCKED: original 864 input and historical observed inventory must be recovered |
| B02 28 vs 30 identities | Enforces exact counts and evidence-backed crosswalk | BLOCKED: full identity rows and canonical owner evidence must be bound |
| B03 `drifted` vs `driftedFiles` | Contract mismatch classification, no automatic OS diagnosis | Exact historical HSMART source/test/run re-read required |
| B04 Mission Control sync | Missing-config diagnosis; key names only, no secret values | Exact current HSO workflow/run/configuration-presence evidence required |
| B05 PR divergence | Exact SHA shape and behind-count non-inference | Current PR/base/head/merge-base and diff must be rebound |

## 4. Local test evidence

The standalone patch-validation harness ran:

- `python -m unittest discover -s tests/sysdev -p 'test_mar_*.py' -v`
- Result: **44 passed, 1 skipped** (45 discovered).
- The skipped test is `test_mar_existing_compiler_integration.py`; it requires the canonical parent SYSDEV modules that are not materialized in this standalone harness. It is designed to execute in the full target repository.
- `python -m compileall` for MAR package, CLI, and tests completed without errors.
- All five benchmark descriptor fixtures validate against the versioned benchmark-fixture schema.
- CLI smoke checks: help and benchmark-list commands completed successfully; the benchmark list labels all five fixtures `NOT_HISTORICALLY_BOUND`.
- Five MAR JSON Schema files passed Draft 2020-12 metaschema validation; six benchmark/index JSON files parsed successfully.

The tests exercise schema validation, redaction, deterministic evidence digests, exact-source adapter mapping (with a compiler stub), comparison, identity ambiguity, failure taxonomy, preflight blockers/DAG and plan integrity, synthetic recovery, benchmark logic, HSO handoff boundaries, and exclusive output writes including refusal to write inside a Git worktree.

**Not run / not claimed:** full existing SYSDEV unit suite, repository-wide security scans, GitHub Actions CI, host plugin invocation, HSO/HACP runtime, live historical source benchmarks, or GOV-01 independent acceptance.

## 5. Security and authority

- The package has no network client, credential reader, database client, queue, worker, Action dispatcher, approval issuer, or write adapter.
- Inventory requires the canonical compiler's exact `HEAD` and clean-worktree conditions.
- Before/after read-only repository/Git-admin fingerprints are compared.
- Plan outputs always have null Action/authorization identities and false execution/dispatch flags.
- HSO review packet is non-executable. HSO must independently re-evaluate policy and approval.
- Secret-bearing keys are omitted; secret-like values in logs are redacted; B04 only accepts uppercase configuration key identifiers.
- Recovery simulation rejects any environment other than `SYNTHETIC_ONLY`.

## 6. Change governance

The implementation candidate was assembled against the exact base SHA above. It is a local review bundle only. No branch, commit, push, PR, merge, release, deployment, credential change, permission change, or runtime activation was performed. The target repository's `main` branch remains unchanged by this task.

This artifact does not substitute for GOV-01's canonical Action binding and approval. Before a shared repository write, the change must be reviewed against the current exact base/head, declared scope, CI evidence, expiry, nonce, and applicable HSO/HACP gates.

## 7. Notion traceability

- Architecture: <https://app.notion.com/p/44699868397f81bd907ce2453932118e>
- WP-00: <https://app.notion.com/p/44699868397f816d9c3cfc55868b693f>
- WP-01: <https://app.notion.com/p/44699868397f81cb8753fc7ae4a61bbf>
- WP-02: <https://app.notion.com/p/44699868397f81a09d21db8aeaac2bdd>
- WP-03: <https://app.notion.com/p/44699868397f81609fbbf53ca6bf7891>
- Acceptance traceability: <https://app.notion.com/p/44699868397f81a38554c44f1523d104>
