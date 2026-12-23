# Project Brief & Planning Intelligence — Reference Prototype

**Version:** 0.1.0  
**Maturity:** executable reference prototype; not a production BIM application or accepted product baseline.  
**Dependencies:** Python 3.11+ standard library only.

This prototype establishes testable contracts for:

- Project Brief & Planning Database (PBPD) logical data model and SQLite reference persistence;
- Brief-to-Project Planning Engine (BPPE) WT-01 WBS/workflow skeleton;
- dependency graph validation and critical-path scenario scheduling;
- resource-capacity assessment and evidence-bound cost estimation;
- change-impact analysis;
- typed BIM-IR proposal and fail-closed Planning-to-BIM gateway contract.

## Run tests

From the repository root:

```bash
PYTHONPATH=prototypes/project-planning-intelligence/src python3 -m unittest discover -s tests/planning -p 'test_*.py' -v
```

No network, BIM authoring engine, external model provider, or credential is required.

## Important limitations

1. Multimodal extraction and natural-language interpretation are interfaces to AIIL, not implemented model calls in this prototype.
2. WT-01 is a user-provided north-star workflow. Every project must explicitly confirm stage scope; durations, resources, prices and standards are not guessed.
3. The scheduler returns relative working-day scenarios, not committed calendar dates. It does not yet model holidays, calendars, resource leveling, procurement lead times or uncertainty distributions.
4. Cost lines without a traceable price source, date, region and currency are UNPRICED, never zero.
5. The SQLite adapter is a local reference implementation. P0.3 technology comparison and P0.4 data-contract acceptance remain authoritative prerequisites before production adoption.
6. Planning-to-BIM only creates/validates a typed proposal contract. No native BIM adapter is included, and no authoritative model is mutated.
7. Engineering checks, code compliance, structural safety, MEP sizing, quantity certification and professional sign-off remain outside this prototype.

See `docs/architecture/project-brief-planning-intelligence-v0.1.md` for architecture boundaries and acceptance gates.
