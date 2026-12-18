# Orchestrator Migration and Release Log

## 2026-12-18 — Candidate migration preparation

- Source plugin `bim-salabim-orchestrator` v0.1.0, release `splugrel_6b23b3969e808191bdf7f24225bcdc4f`, inventoried as 21 files.
- All 21 files were returned by the source package interface; all 10 `SKILL.md` files and all 11 other package/config/reference files were read back.
- Original source files are copied without semantic edits into `plugins/bim-salabim-orchestrator/`; license, migration metadata, sync policy and tests are separate additions.
- Apache-2.0 selected for first-party material; third-party rights and BIM-SALABIM trademarks excluded.
- Added a deterministic synchronization policy core, SQLite event-receipt store, package validation script, unit tests and read-only CI workflow.
- Candidate parent: `e82fee53e4299a8bbec4cf7aa1cd98e116139137ea9c5eb9fee8cb8d16ebe1d6`.
- Candidate objects are prepared without moving a branch ref. The candidate commit and tree digest are recorded in the Notion control page after Git object creation.
- Existing PR #4 was observed merged into main before this candidate was prepared.

## Status discipline

A source mirror is not a runtime, a unit test is not an end-to-end synchronization proof, and a draft PR is not acceptance. Each release must bind to source release, exact base/head SHA, path scope, test run, reviewer disposition and Notion read-back receipt.
