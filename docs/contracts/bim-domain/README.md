# Native BIM Domain Contracts

This directory contains the BIM-SALABIM Archi-owned native semantic contract.

| Artifact | Purpose |
|---|---|
| [bim-project-model.schema.json](bim-project-model.schema.json) | Versioned project envelope, model revision, units, coordinates, spatial entities, BIM elements, typed relationships, geometry references and source lineage |

The schema is intentionally independent of a production geometry kernel, IFC SDK, UI toolkit and physical database. It defines the logical BIM model, not a binary project-file specification.

Run the contract validation:

```bash
python -m pip install -r tools/project_planning/requirements-test.txt
python -m unittest discover -s tests/bim_domain -p 'test_*.py' -v
```

JSON Schema validates record shape. Domain tests validate cross-record references and selected semantic constraints. Production implementation still requires deterministic serialization, persistence/migration, IFC mapping, geometry adapter and host-runtime evidence.

**Status:** GOV-01 model direction accepted; schema and positive/negative contract tests are being established. This does not mean a BIM authoring application or geometry runtime exists.
