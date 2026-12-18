# Project Planning Contracts

This directory contains provider-neutral, versioned JSON Schema contracts for the initial PBPD/BPPE/P2B-E increment.

| File | Purpose |
| --- | --- |
| project.schema.json | Project identity, brief revision, source reference, requirement, constraint and assumption records |
| planning-baseline.schema.json | Planning baseline, work tasks, Finish-to-Start dependencies, milestones, resources and cost lines |
| bim-execution.schema.json | Typed BIM work package and execution receipt with exact digest/revision binding |

All schemas use JSON Schema Draft 2020-12. They define logical contracts and do not select a production database, AI provider, BIM kernel or IFC engine.

The portable reference engine is in `tools/project_planning/reference_engine.py`. Its supported dependency type is Finish-to-Start (FS) only, with non-negative lag. Resource analysis reports over-allocation; it does not level resources. Cost arithmetic requires a single currency per aggregation and source, region, rate date and unit for every line.

Run locally:

```bash
python -m pip install -r tools/project_planning/requirements-test.txt
python -m unittest discover -s tests/project_planning -p 'test_*.py' -v
```

Passing reference tests is not proof of a production application, live AI planner or BIM engine adapter.
