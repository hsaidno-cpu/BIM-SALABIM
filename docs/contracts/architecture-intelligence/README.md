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
`779c8e5e59ec083f06d6db29242ed9bab0be7c4864b9e151dff2a5a5dcf57806`:

- `tests/sysdev/fixtures/archi-repository-snapshot.json` references the ARCHI-owned native BIM model contract, geometry-mode contract/reference prototype, project-planning kernels and their tests.
- `tests/sysdev/fixtures/sysdev-repository-snapshot.json` references the canonical SYSDEV package, decision engine, read-only vertical slice, typed contract bundle and validators.

These are repository-derived, manually curated structural snapshots, not synthetic
examples and not auto-discovered graphs. Each node and each domain-oracle evidence pointer carries a typed source record:
immutable locator, exact source commit, Git blob object ID, byte length, and evidence
kind. The source verifier checks these records against the local Git object database.
This proves that the exact referenced bytes resolve at the pinned commit; it still
does not prove the graph is complete or that the node-to-file semantic association
is correct.
