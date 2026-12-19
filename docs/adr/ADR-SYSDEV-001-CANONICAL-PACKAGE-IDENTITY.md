# ADR-SYSDEV-001 — Canonical SYSDEV Package Identity

- **Status:** Selected architecture direction; implementation submitted for exact-head verification and review.
- **Date:** 2026-12-20 (Asia/Makassar).
- **Decision scope:** BIM-SALABIM repository SYSDEV package identity, skill source ownership, compatibility and release path only.
- **Decision authority:** Product Owner / GOV-01, under the explicit user instruction to complete SYSDEV KM-02 / MS-02 on 2026-12-20.
- **Repository baseline:** `67aacecf81a38299e5b2b65c98b7d2747fba0479a3a88efcbeb23e29cc718c1b`.

## Context

Two installable SYSDEV package manifests had been merged into the same repository:

1. `plugins/bim-salabim-sysdev` — manifest ID `bim-salabim-sysdev`, version 0.1.0; contained the original SYS-00/ARCH-01/REPO-02/CTR-03/XRE-04/MIG-05/VER-06 families, plus AEDC-01 and MREP-07.
2. `plugins/bim-salabim-sysdev-orchestrator` — manifest ID `bim-salabim-sysdev-orchestrator`, version 0.1.2; contained the broader BSO-00/SRC-01/ENG-02/CTR-03/REQ-04/SYSDEV-05/FLO-06/EXE-07/VER-08/SYN-09 set (10 skills / 60 subskills).

Both presented as the SYSDEV product distribution. This duplicated package identity, routing and skill ownership. Keeping them both installable would leave the host uncertain which distribution is canonical and allow the two taxonomies to drift.

## Decision

**The single canonical SYSDEV distribution is `bim-salabim-sysdev`.**

- Canonical path: `plugins/bim-salabim-sysdev/`.
- Human-facing product name: **BIM-SALABIM Sysdev**.
- Canonical package version for the consolidation: **0.2.0**.
- The canonical package contains 12 active skills / 77 subskills.
- BSO-00 is the only product-local Sysdev master router.
- AEDC-01 is an in-task engineering decision capability; it is not another router, scheduler, ledger or approval authority.
- MREP-07 is a specialist HSMART–HSO profile and consumes AEDC; it cannot authorize or force the merger.
- The former `bim-salabim-sysdev-orchestrator@0.1.2` package is archived as a non-loadable source snapshot. Its root manifest and app bindings are renamed to explicit legacy filenames.
- The canonical package's `skills/` directory is the only active source-of-skill location.

This choice keeps the product identifier aligned with the distribution identifier. The broader BSO/SRC/ENG/CTR/REQ/SYSDEV/FLO/EXE/VER/SYN architecture is retained. AEDC and MREP remain part of the same package rather than being split into another distribution.

## Skill decomposition and value preservation

Seven first-generation overlapping skill families are deconstructed and mapped to the canonical core:

| Legacy family | Canonical destination |
|---|---|
| SYS-00 — Sysdev Engineering | BSO-00 |
| ARCH-01 — Architecture Reconciliation | SYSDEV-05A |
| REPO-02 — Repository Engineering | SRC-01 + ENG-02 |
| legacy CTR-03 — Contract Engineering | canonical CTR-03 |
| XRE-04 — Cross-Repository Engineering | REQ-04C + EXE-07 |
| MIG-05 — Migration Engineering | SYSDEV-05D + SYSDEV-05G |
| VER-06 — Verification & Evidence Engineering | VER-08 |

The full original text of each legacy skill is retained under `plugins/bim-salabim-sysdev/references/legacy-skill-sources/`. Its original identifiers remain in the migration crosswalk. AEDC-01 and MREP-07 remain active with their established IDs and source definitions. The 10/60 skill files are carried forward by Git blob identity into the canonical package. No source skill, taxonomy, or evidence is intentionally discarded.

## Compatibility

- The old `bim-salabim-sysdev` product package ID stays unchanged; its manifest version advances from 0.1.0 to 0.2.0 to describe the consolidated active inventory.
- `bim-salabim-sysdev-orchestrator@0.1.2` is no longer a separate installable identity after this migration. Its manifest, app-binding metadata, taxonomy, skill files and references remain archived for lineage.
- Existing hosts that explicitly installed `bim-salabim-sysdev-orchestrator` must move to `bim-salabim-sysdev` using their supported package update/reload process. This repository PR does not perform that host operation.
- Archi remains a separate product line with its own domain model and acceptance oracles.

## Release and ownership

- Canonical implementation source: GitHub path `plugins/bim-salabim-sysdev/`.
- Roadmap, work items, decisions and approvals: Notion.
- Product owner: BIM-SALABIM Sysdev Product Owner.
- Human approval authority: GOV-01 within the exact instruction scope.
- Release path: canonical source change → package/taxonomy/contract validation on exact PR head → review → accepted main commit → versioned package release with digest and rollback reference.
- No release or host activation is performed by this ADR.

## Invariants and non-goals

- No second master orchestrator, scheduler, global Action Ledger or Capability Registry.
- No duplicate SYSDEV distribution manifest remains active.
- No change to HSMART/HSO authority or merger status.
- No host invocation, IDE/runtime, sandbox, adapter, production execution, or Operational MVP capability is claimed.
- No merge, release, deployment, credential, permission, ruleset or autonomy change is authorized by this ADR itself.

## Acceptance evidence required for MS-02

1. Exactly one loadable SYSDEV package manifest in `plugins/bim-salabim-sysdev/`.
2. Canonical root and Codex manifests agree on identity, version, app bindings and skill path.
3. Exactly 12 active skill manifests and 77 unique subskill IDs.
4. Legacy 8-skill content is preserved and mapped; legacy 10/60 package source is archived with no active `plugin.json`.
5. A consistency validator and tests prove the above invariants.
6. Exact-head GitHub CI succeeds and the PR is accepted into main before MS-02 is marked Lulus.

## Rollback

Revert the package consolidation commit/PR as a unit. The source snapshot and preserved legacy-skill files remain available; restore the previous root manifests and directory names only through a new version-controlled migration decision. Do not delete the historical package or overwrite source lineage.
