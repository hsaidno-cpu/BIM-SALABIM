# Project Planning Contracts

This directory contains provider-neutral, versioned JSON Schema contracts for the initial PBPD/BPPE/P2B-E increment.

| File | Purpose |
| --- | --- |
| project.schema.json | Project identity, brief revision, source reference, requirement, constraint and assumption records |
| planning-baseline.schema.json | Planning baseline, work tasks, Finish-to-Start dependencies, milestones, resources and cost lines |
| bim-execution.schema.json | Typed BIM work package and execution receipt with exact digest/revision binding |

All schemas use JSON Schema Draft 2020-12. They define logical contracts and do not select a production database, AI provider, BIM kernel or IFC engine.

The deterministic kernels are in `tools/project_planning/reference_engine.py`. The WT-01 candidate workflow compiler is in `workflow_compiler.py`; SQLite local reference persistence is in `reference_store.py` with migration `migrations/001_initial.sql`; `change_impact.py` traces downstream impact without mutating accepted plans. The compiler creates a reviewable S00–S13 skeleton and does not parse natural language. Supported dependencies are Finish-to-Start (FS) only with non-negative lag. Resource analysis reports over-allocation but does not level resources. Cost arithmetic requires unit, currency, region, rate date and source. SQLite is a reference adapter, not a production DB selection.

Run locally:

```bash
python -m pip install -r tools/project_planning/requirements-test.txt
python -m unittest discover -s tests/project_planning -p 'test_*.py' -v
```

Passing reference tests is not proof of a production application, live AI planner or BIM engine adapter.
