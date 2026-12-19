# Canonical SYSDEV Package Identity & Migration Contract

**Decision:** `bim-salabim-sysdev`  
**Canonical path:** `plugins/bim-salabim-sysdev/`  
**Target package version:** `0.2.0`  
**Human-facing product name:** BIM-SALABIM Sysdev  
**As of:** 20 December 2026

## Decision

The sole active SYSDEV distribution is `bim-salabim-sysdev`. It owns the package manifest, skill source, compatibility metadata, package validator and release path.

The previous `bim-salabim-sysdev-orchestrator@0.1.2` package is retained as a source snapshot only. Its root `plugin.json` is archived as `plugin.legacy.json`; its app bindings are archived as `.app.legacy.json`. It is no longer an independently loadable package. Its historical skills, taxonomy, references, manifest and README are preserved in Git history and the archive directory.

## Canonical composition

One active package contains:
- BSO-00: the only product-local Sysdev task router;
- SRC-01, ENG-02, CTR-03, REQ-04, SYSDEV-05, FLO-06, EXE-07, VER-08 and SYN-09: the shared 10/60 core skill architecture;
- AEDC-01: the in-task engineering decision capability, not an orchestrator or approval authority;
- MREP-07: HSMART–HSO merger-readiness specialist profile, consuming AEDC.

Total active package inventory: 12 skills / 77 subskills. There is no second master router, scheduler, Action Ledger, Capability Registry or GOV-01 authority.

## Source-of-skill ownership

The canonical skill source is exclusively `plugins/bim-salabim-sysdev/skills/`. The active manifest discovers only that directory. Legacy source material is retained under `references/legacy-skill-sources/` and the archived package directory; those locations are documentation/source lineage, not active skill-discovery locations.

The legacy 8-skill families are decomposed and mapped in `skill-taxonomy.md`. Seven overlapping skill definitions are preserved verbatim as migration sources; AEDC-01 and MREP-07 remain active with their original source text. The 10/60 core definitions are copied by Git blob identity into the canonical path, retaining exact content provenance.

## Compatibility and migration

- Canonical package ID: `bim-salabim-sysdev`.
- Canonical product display name: `BIM-SALABIM Sysdev`.
- Canonical manifest version in this migration: `0.2.0`.
- Existing `bim-salabim-sysdev@0.1.0` keeps its identity; the minor version introduces the consolidated 12/77 skill inventory and package-level migration contract.
- `bim-salabim-sysdev-orchestrator@0.1.2` is not a supported installable identity after this migration. Its old manifest and app binding remain archived for forensic comparison; hosts must migrate to the canonical package ID through their own supported package-update path.
- No external host installation, automatic update, or runtime activation is claimed by this repository change.

## Version and release path

1. Change canonical source in `plugins/bim-salabim-sysdev/`.
2. Run package validator, taxonomy/manifest consistency tests, AEDC/MREP contract tests, and repository CI on exact PR head.
3. Require source review and verify compatibility with the target host.
4. Publish a release only from an accepted main-branch commit with a matching package version and evidence.
5. Record release artifact, digest, version, host compatibility and rollback reference.
6. Do not publish or activate through this ADR; release/host activation remains a separately governed operation.

## Ownership and authority

- Product and canonical identity owner: BIM-SALABIM Sysdev Product Owner.
- Human decision authority: GOV-01, within the exact instruction scope.
- Engineering source of truth: GitHub canonical package path.
- Roadmap, work-item state, decisions and approvals: Notion.
- HSMART–HSO retains its own ecosystem orchestration and canonical Action Ledger authority.

## Non-claims

This decision consolidates source identity and skill distribution. It does not make SYSDEV a deployed IDE/runtime, activate host invocation, provide an execution sandbox, connect new tools, implement a scheduler, merge HSMART with HSO, or prove end-to-end engineering capability.
