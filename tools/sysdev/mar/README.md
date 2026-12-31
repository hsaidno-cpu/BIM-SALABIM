# SYSDEV Migration Assurance & Recovery (MAR)

**Type:** internal Cross-cutting Composite Engineering Capability  
**Capability ID:** `SYSDEV-CAPABILITY-MAR-001` (proposed; HSAR registration pending)  
**Implementation package:** `tools/sysdev/mar/`  
**Version:** `0.1.0`  
**Baseline:** `hsaidno-cpu/BIM-SALABIM@8097097b3791f2f56eb69af0e898ebd6bc8263624bfb06ccd58f7bca67e85d31`

MAR lives inside SYSDEV. It is not a standalone plugin, independent orchestrator, Action Ledger, approval engine, worker dispatcher, or lifecycle database. It composes existing SYSDEV engineering capabilities and leaves ecosystem execution with HSO/HACP.

## 1. Reuse before build

MAR deliberately reuses existing parent SYSDEV capabilities:

- `repository_context_compiler.py` for exact-HEAD, clean-checkout, tree/path/blob inventory, Git object identity, and raw-content SHA-256. MAR does not implement a second Git scanner.
- `readonly_vertical_slice.py` for read-only Git/worktree/Git-admin fingerprints and safe exclusive report writing.
- Existing SYSDEV typed envelopes and `workpackage_compiler.py` for source/intent/requirement/work-package records.
- Existing `validate_contracts.py` and `jsonschema[format-nongpl]==4.26.0` dependency. MAR adds no runtime package dependency.

The source compiler requires the requested full SHA to equal the checked-out `HEAD`, rejects dirty/untracked trees, and refuses unsafe Git filter configurations. MAR wraps that contract and checks a before/after repository + Git-admin fingerprint.

## 2. Implemented internal modules

| Module | Responsibility | Boundary |
|---|---|---|
| `forensics.py` | Exact-SHA inventory adapter over SYSDEV compiler | Read-only; no new Git scanner |
| `comparison.py` | Path/blob differential comparison, structural/content state, conservative rename candidates | Does not rewrite baselines or assert semantic equivalence |
| `identity.py` | Evidence-backed package/skill identity crosswalk | Exact entity-type/namespace/stable-ID only; names are display-only |
| `failure_intelligence.py` | CI/log failure classification, causal hypotheses, explicit root-cause confirmation contract | Pattern match never confirms a cause; no code/config changes |
| `preflight.py` + `profiles.py` | Profile-specific prerequisites, evidence-backed DAG, deterministic topological order, fail-closed decision, stale-plan bindings | Plan-only; no Action or dispatch |
| `recovery_simulation.py` | In-memory checkpoint, crash, resume, idempotency and synthetic rollback simulation | Accepts only `SYNTHETIC_ONLY`; no filesystem/network/target effect |
| `benchmarks.py` + `fixtures/benchmarks/` | Five benchmark descriptors and fixture evaluator | Synthetic contracts are explicitly not historical source evidence |
| `handoff.py` | HSO/HACP review-only packet | No HSO API, Action creation, authorization, or dispatch call |
| `workbench.py` | Read-only evidence/status projection | No database or lifecycle persistence |
| `contracts.py` + `schemas/` | Versioned MAR evidence/failure/preflight/plan/benchmark schemas | Reuses existing SYSDEV dependency; no second envelope/ledger registry |
| `cli.py` / `mar_cli.py` | Bounded local CLI | Writes only to an explicit output path; exclusive creation prevents overwrites |

## 3. Migration profiles

The versioned `migration-profiles.json` defines four non-interchangeable profiles:

- `SOURCE_MIGRATION`
- `PACKAGE_SKILL_MIGRATION`
- `DATABASE_SCHEMA_MIGRATION`
- `HOST_RUNTIME_MIGRATION`

Each has required inputs, mandatory checks, and prohibited operations. `SOURCE_MIGRATION` requires exact Git commit/tree and object-format identity. Non-source profiles require a stable target identity and typed immutable revision. Missing inputs or mandatory profile checks block readiness.

## 4. Safety and authority invariants

- `READ_ONLY`, `PLAN_ONLY`, and `DRY_RUN_SIMULATION` are the only MAR execution modes in this package.
- Dry-run readiness requires `environment=SYNTHETIC_ONLY` and `external_side_effects=false`.
- Every positive mandatory check needs evidence or an evaluated-source reference.
- A dependency edge needs evidence or an explicitly recorded assumption.
- `ELIGIBLE_FOR_HSO_REVIEW` is a review eligibility signal, not authorization.
- A migration plan carries `action_id=null`, `authorization_reference_id=null`, `execution_authorized=false`, and `dispatch_allowed=false`.
- HSO/HACP remains the only owner of Action identity, approval, ledger, dispatch, worker leases/fencing, receipts, independent verification, and lifecycle.
- HSAR remains the canonical capability identity/registry/lifecycle owner. The proposed MAR ID is not claimed registered.
- No credential values are retrieved; secret-bearing fields are dropped/redacted before output.
- No Action, database, remote client, adapter dispatcher, plugin package, or runtime service is implemented here.

## 5. CLI

Run from repository root after the patch is applied. MAR uses only the already-pinned SYSDEV contract dependency.

```bash
# Display available operations
python3 tools/sysdev/mar_cli.py --help

# Exact-SHA read-only inventory. Output MUST be outside the inspected repository.
python3 tools/sysdev/mar_cli.py inventory \
  --repo . \
  --sha "$(git rev-parse HEAD)" \
  --repository-id hsaidno-cpu/BIM-SALABIM \
  --output /tmp/mar-source-snapshot.json

# Compare two previously created immutable snapshot JSON files
python3 tools/sysdev/mar_cli.py compare \
  --baseline /tmp/baseline.json \
  --observed /tmp/observed.json

# Diagnose a redacted CI/log event from a JSON input
python3 tools/sysdev/mar_cli.py diagnose --event /tmp/failure-event.json

# Build a plan-only migration plan from a typed JSON specification
python3 tools/sysdev/mar_cli.py preflight --spec /tmp/mar-preflight.json

# List benchmark descriptors and historical binding status
python3 tools/sysdev/mar_cli.py benchmark --list

# Run a synthetic-only recovery fixture
python3 tools/sysdev/mar_cli.py simulate-recovery \
  --fixture /tmp/mar-synthetic-recovery.json \
  --crash-before-step step-03 \
  --resume
```

Other commands: `identity`, `validate`, `hso-packet`, and `workbench`. `hso-packet` only produces a review packet; it does not call HSO. Existing output files are never overwritten. For repository inventory, output within the inspected worktree, `.git` directory, or git-common directory is refused.

## 6. Tests

```bash
python3 -m unittest discover -s tests/sysdev -p "test_mar_*.py" -v
```

The MAR-specific unit/negative suite is self-contained. `test_mar_existing_compiler_integration.py` runs a disposable Git repository through the actual parent `repository_context_compiler.py` and `readonly_vertical_slice.py` once this patch is present in the full SYSDEV repository. It is skipped by the standalone local patch-validation harness because the baseline repository sources are not materialized there.

## 7. Benchmark truth boundary

The five benchmark descriptor files are versioned **synthetic contract seeds** only. None claims to contain the historical evidence.

- B01 still needs the original 864-path manifest and immutable observed 869-path inventory.
- B02 still needs full historical 28 and observed 30 identity rows plus canonical owner/source evidence.
- B03 still needs current re-read of the exact HSMART source/test/CI artifacts.
- B04 still needs current re-read of the HSO sync workflow and run; only configuration key names may be captured, never secret values.
- B05 still needs current base/head/merge-base and changed-file evidence for the relevant PRs.

Until these source-bound fixtures are recovered, B01/B02 remain `BLOCKED` and B03/B04/B05 remain historical seed descriptors requiring immutable rebinding. Synthetic test passes validate MAR's logic, not the historical incident findings.

## 8. Implementation maturity and non-claims

This is an additive implementation candidate, not a merged or deployed repository release. It has not changed the canonical source repository, CI, package catalog, HSAR registry, HSO/HACP runtime, credentials, permissions, or external targets. No full repository CI run is claimed by the standalone local patch-validation harness. See `docs/sysdev/MAR-IMPLEMENTATION.md` and `acceptance-map.json` for exact coverage and open evidence.
