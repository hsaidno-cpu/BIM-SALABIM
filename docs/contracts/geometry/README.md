# UMMA Geometry Contracts

This directory contains the initial machine-readable contracts for BSA's Universal Modeling Mode Architecture.

| Artifact | Purpose |
|---|---|
| geometry-mode-manifest.schema.json | Defines a versioned user-facing geometry mode and its requirements |
| geometry-provider-manifest.schema.json | Defines a pluggable provider/adapter, source/license/runtime/precision/resource and evidence declarations |
| geometry-mode-registry.v0.1.json | Initial nine-mode catalog; all entries are PROPOSED and have no bound providers |
| fixtures/provider-example.proposed.json | Non-executable schema fixture that demonstrates an example-only provider declaration |

The mode catalog is deliberately provider-neutral. It does not select a geometry kernel or establish a production runtime. The Native BIM Domain Model remains authoritative for BIM semantics and object identity.

Validate these contracts with:

    python -m pip install -r tools/project_planning/requirements-test.txt
    python -m unittest discover -s tests/geometry -p 'test_*.py' -v

A future mode/provider must pass source and license review, manifest validation, adapter compatibility, precision/performance tests, independent review and host invocation before promotion.
