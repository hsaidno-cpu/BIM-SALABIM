# Architecture Intelligence: Structural Assessment Slice

This package turns a bounded part of the shared ARCHI–SYSDEV philosophy into an
executable, deterministic, read-only capability.

## Implemented

`tools/sysdev/architecture_intelligence.py` validates and analyses a declared
architecture graph against `architecture-model.schema.json`. It reports:

- node and relationship integrity, unresolved endpoints and isolated nodes;
- ownership and canonical capability-owner conflicts;
- domain coverage and separate acceptance-oracle declarations;
- internal/external boundaries and required interface contract references;
- directed dependency cycles as review findings rather than assuming every cycle is invalid;
- bounded downstream impact of changed dependency nodes;
- a complexity vector covering nodes, edges, domains, capability composition, cycles and degree.

The report is read-only. It deliberately does not calculate a single weighted
complexity score. The separate graph signals have different meanings; weights
and thresholds require domain evidence and calibration.

## Run

From the repository root:

```bash
python -m pip install -r tools/sysdev/requirements-contracts.txt
python tools/sysdev/architecture_intelligence.py --model tests/sysdev/fixtures/archi-architecture.synthetic.json
python tools/sysdev/architecture_intelligence.py --model tests/sysdev/fixtures/sysdev-architecture.synthetic.json
python -m unittest discover -s tests/sysdev -p "test_architecture_intelligence.py" -v
```

## Evidence boundary

The ARCHI and SYSDEV inputs committed in this slice are explicitly synthetic
fixtures. PASS demonstrates schema and declared-graph consistency only. It
does not prove that either represented product architecture is complete/current,
that a BIM model is geometrically or semantically valid, that a host runtime
works, or that a product has accepted the output.

ARCHI retains AEC/BIM semantics and its domain acceptance oracle. SYSDEV retains
software and systems engineering correctness for its scope. Each represented
domain must supply its own oracle.

## Philosophy-to-mechanism mapping

| Philosophy | Mechanism in this slice |
| --- | --- |
| Advance-Adaptive / adaptive reasoning | Exact source-revision binding and explicit scope; automatic revision comparison is not yet implemented. |
| Recursive-Revolution | Bounded dependency-impact traversal with a declared depth budget and truncation finding. No architecture mutation is performed. |
| Complexity / relational cognition | Typed graph metrics, unresolved-edge detection, dependency-cycle and isolation findings. |
| Hyperfunctional composition | Capability composition metrics and canonical ownership checks. |
| Intelligence / coherence / holistic reasoning | Domain-oracle completeness, cross-domain contract boundaries and deterministic findings. |
| Resilience / explainability / evidence | Source/evidence references and explicit findings/claim limits; runtime resilience is not assessed. |

## Non-goals

- No recommendation is auto-accepted or applied.
- No new orchestrator, registry, Action Ledger, database or authority is created.
- No generic result overrides specialist domain correctness.
- Synthetic fixtures are test inputs, not production evidence.
- No migration, deployment, host invocation or privileged action is performed.


## Repository-derived snapshot fixtures

Two additional inputs are curated from source files and explicit architecture records
at the immutable repository revision
`fbd14ee4e35e400c5c3d6f591515a606cae46c8c0bf0148a5a5342148a89f959`:

- `tests/sysdev/fixtures/archi-repository-snapshot.json` references the ARCHI-owned native BIM model contract, geometry-mode contract/reference prototype, project-planning kernels and their tests.
- `tests/sysdev/fixtures/sysdev-repository-snapshot.json` references the canonical SYSDEV package, decision engine, read-only vertical slice, typed contract bundle and validators.

These are repository-derived, manually curated structural snapshots, not synthetic
examples and not auto-discovered graphs. Each node and each domain-oracle evidence pointer carries a typed source record:
immutable locator, exact source commit, Git blob object ID, byte length, and evidence
kind. The source verifier checks these records against the local Git object database.
This proves that the exact referenced bytes resolve at the pinned commit; it still
does not prove the graph is complete or that the node-to-file semantic association
is correct.


## Source-to-architecture evidence verification

Repository-derived snapshots carry typed evidence records rather than unqualified
URLs. Each record binds an evidence ID and kind to an immutable GitHub blob locator,
the exact source commit, Git blob object ID and byte length.

Run the offline, read-only verifier from the repository root:

```bash
python3 tools/sysdev/verify_architecture_evidence.py \
  --repo . \
  --repository hsaidno-cpu/BIM-SALABIM \
  --model tests/sysdev/fixtures/archi-repository-snapshot.json
```

The verifier checks that the selected origin is the expected repository, the
source commit is an ancestor of the checked-out head, the locator refers to that
commit and repository, the file resolves to a Git blob, and the object ID and
byte length match. Missing/stale/mismatched evidence is BLOCKED. PASS does not
prove that a cited file semantically justifies its assigned architecture node;
independent review and domain acceptance remain separate gates.

## CI execution receipt

The SYSDEV validation workflow now runs both repository-derived assessors,
verifies source objects, executes the existing ARCHI/AEC reference test suites
(BIM domain, project planning and geometry mode/lineage), and runs SYSDEV
KM-04/KM-05/package regression paths. An always-run receipt builder records
exact head/base/run IDs, step outcomes and artifact SHA-256 digests, including
failed-run evidence where available.

The receipt identifies the execution host as GitHub Actions Runner. It does not
claim invocation inside the ARCHI desktop application, a geometry kernel, the
SYSDEV host runtime, HSO, or any product runtime.


## Merged implementation and lifecycle status — 2026-12-28

PR [#28](https://github.com/hsaidno-cpu/BIM-SALABIM/pull/28) was merged to main
as `fbd14ee4e35e400c5c3d6f591515a606cae46c8c0bf0148a5a5342148a89f959`.
The exact tested head was
`cd5d5ab7ee615718f3af22e36f6684dd199e3d6711a9ba3e06bf39a4ec19a034`.

Exact-run CI receipt: `PASS`; source verification: ARCHI 14/14, SYSDEV 13/13;
ARCHI/AEC reference suites: 64 tests PASS; SYSDEV regression: 92 tests PASS;
package migration: 5 tests PASS. See [workflow run 52327537207](https://github.com/hsaidno-cpu/BIM-SALABIM/actions/runs/52327537207)
and artifact SHA-256
`93f298b471e355dbf2364b2a478eb576532475724ef2323359f3ccb5f9de9b34`.

The associated lifecycle state is recorded in
[`docs/architecture/architecture-intelligence-lifecycle.v0.1.0.json`](../../architecture/architecture-intelligence-lifecycle.v0.1.0.json):
`stage_1 / TESTED / TEST_VERIFIED / INTERNAL_TEST / ISOLATED / VALIDATION`.
No independent review is recorded; no native product-host invocation or
ARCHI/AEC / SYSDEV/SWE domain acceptance is claimed.
