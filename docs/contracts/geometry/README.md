# UMMA Geometry Contracts

This directory contains the machine-readable contracts and reference prototype entry points for BSA's Universal Modeling Mode Architecture.

| Artifact | Purpose |
|---|---|
| geometry-mode-manifest.schema.json | Defines a versioned user-facing geometry mode and its requirements |
| geometry-provider-manifest.schema.json | Defines provider source, license, runtime, precision, resource and evidence declarations |
| geometry-mode-registry.v0.1.json | Nine-mode catalog; every mode remains PROPOSED and has no bound providers |
| provider-candidate-assessment.v0.1.json | Machine-readable research assessment; candidates are not executable or production-adopted |
| fixtures/provider-example.proposed.json | Non-executable example-only provider manifest |

The mode catalog is deliberately provider-neutral. It does not select a geometry kernel or establish a production runtime. The Native BIM Domain Model remains authoritative for BIM semantics and object identity.

Related implementation and research:
- [FLOSS provider evaluation](../../research/umma-floss-provider-evaluation-v0.1.md)
- [Mode Registry / Resolver reference prototype](../../prototypes/geometry-mode-runtime/README.md)

Validate contracts and runtime reference tests from the repository root:

    python -m pip install -r tools/project_planning/requirements-test.txt
    python -m unittest discover -s tests/geometry -p 'test_*.py' -v
    PYTHONPATH=prototypes/geometry-mode-runtime/src python -m unittest discover -s tests/geometry_runtime -p 'test_*.py' -v

A future mode/provider must pass source and license review, manifest validation, adapter compatibility, precision/performance tests, independent review and host invocation before promotion. The runtime package currently checks eligibility and lineage metadata only; it invokes no geometry kernel.
