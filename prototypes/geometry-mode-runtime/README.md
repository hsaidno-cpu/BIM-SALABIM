# UMMA Geometry Mode Runtime — Reference Prototype

**Version:** 0.1.0  
**Maturity:** executable reference prototype; not a production BSA runtime.  
**Dependencies:** Python 3.11+ standard library only.

This isolated package implements:
- machine-readable mode registry loading and stable identity validation;
- provider manifest registration with bidirectional mode/provider binding checks;
- deterministic, fail-closed provider resolution;
- source pin, license, runtime, capability, precision, evidence and resource eligibility checks;
- a Hybrid/Adaptive eligibility gate requiring at least two independently eligible providers;
- BIM element identity and representation-lineage guards;
- VIEW_SWITCH and non-mutating EDIT_SWITCH proposal semantics.

The current nine-mode catalog intentionally remains PROPOSED, with no provider manifests or verified bindings. Real requests against that catalog must therefore resolve to BLOCKED. Synthetic manifests in tests exercise the resolver algorithm only; they are not real providers and do not change catalog status.

## Explicit limitations

This package does not load native libraries, launch workers, invoke a geometry kernel, create CAD authoring UI, evaluate DPGG, calculate geometry, mutate BIM-IR, create model revisions, or perform source conversion. It validates metadata and routing eligibility only. It does not implement Hybrid geometry composition.

The implementation is an executable contract prototype, not a production language/runtime decision. The preferred Rust shared-core baseline remains a benchmark direction, not an adopted production stack.

## Run

From the repository root:

    PYTHONPATH=prototypes/geometry-mode-runtime/src python -m unittest discover -s tests/geometry_runtime -p 'test_*.py' -v

## Fail-closed eligibility

A provider needs a pinned upstream or vendored source and SHA-256 digest, compatible license review, declared isolated runtime readiness, VERIFIED-or-higher lifecycle, all required evidence fields PASS, exact operation/input/output compatibility, required precision guarantees, and benchmarked resource data where a resource budget is requested. Explicit provider overrides cannot bypass eligibility. No silent precision downgrade or fallback is allowed.
