---
name: floss-reuse-intelligence
description: Use when BIM-SALABIM needs to discover, evaluate, compare, reuse, adapt, wrap, host, defer or reject FLOSS repositories, libraries, BIM/CAD engines, standards, data schemas or engineering tools with evidence-backed license and architecture analysis.
---

# FLOSS Reuse Intelligence

## Objective

Maximize verified reuse while keeping BIM-SALABIM's integration contracts, project authority, geometry/data ownership and security boundaries under explicit control.

## Subskills

- `FLO-06A` discovery.
- `FLO-06B` provenance and license.
- `FLO-06C` capability/architecture fit.
- `FLO-06D` integration-mode selection.
- `FLO-06E` reuse/adapt/build analysis.
- `FLO-06F` adoption ADR package.

## Procedure

1. Start with a capability requirement and real workload, not a preferred vendor/repository. Establish inputs, outputs, tolerances, scale, formats, hardware/resource budget, data boundary and failure cost.
2. Discover candidates through official repositories, official documentation, maintainers, package registries, standards issuers and credible domain sources. Mark discovery scope and date; do not call a bounded search exhaustive.
3. Verify the official upstream identity, owner, release/tag/commit, activity/maintenance, supported environments, docs, known limitations and security advisories.
4. Inspect license at root, component/subdirectory, package and transitive-dependency level. Distinguish a declared SPDX badge from a full component license audit. If rights are unclear, mark `UNKNOWN` and block adoption/redistribution.
5. Inspect API/data model, file-format compatibility, extension points, dependency weight, runtime coupling, network behavior, isolation, resource consumption, performance evidence, upgrade path and exit strategy.
6. Run a small reproducible spike/benchmark only when feasibility or performance claims require it. Record hardware, software versions, inputs, commands, measurements and result. Use `NOT_RUN` when unavailable; never replace missing measures with marketing numbers.
7. Choose the least-coupled integration mode: `REUSE_LIBRARY`, `ADAPTER`, `WORKER_SERVICE`, `OPTIONAL_PLUGIN`, `DATA_STANDARD`, `REFERENCE_ONLY`, `FORK`, `DEFER` or `REJECT`.
8. Compare reuse, adapt and build paths across capability fit, license, security, integration effort, lifecycle cost, maintenance, performance, lock-in, data portability and rollback.
9. Prepare an ADR proposal with candidate identity, evidence, alternatives, decision drivers, license and security impact, integration boundary, version pinning, migration, rollback, tests, owner/reviewer roles and approval requirement.
10. Call a candidate `ADOPTED`, `INTEGRATED`, `TESTED`, `VERIFIED` or `ACCEPTED` only after the corresponding evidence and authorized decision exist.

## Candidate state and value preservation

A candidate may be `DISCOVERED`, `SOURCE_REVIEWED`, `LICENSE_REVIEWED`, `ANALYZED`, `SPIKE_NOT_RUN`, `SPIKE_PASSED`, `PROPOSED`, `APPROVED`, `INTEGRATED`, `TESTED`, `VERIFIED` or `ACCEPTED` only where the selected canonical schema/source supports it. Re-read the authoritative lifecycle before mutating records.

`DEFER` and `REJECT` do not mean delete the candidate record or erase useful knowledge. Preserve source identity, reason, evidence, unresolved questions, alternatives, constraints and conditions for reconsideration. Reuse design knowledge, interfaces, schemas or tests when licensing permits. Preserve the rejected/deferred disposition and provenance in accordance with the program's value-preservation principle.

## Outputs

A candidate comparison, source/license/provenance dossier, integration mode recommendation, build-vs-reuse trade-off, benchmark/spike evidence or `NOT_RUN` record, risks, dependencies, migration/rollback, ADR proposal and explicit approval gate.

## References

Use `references/floss-reuse-policy.md`, `references/project-baseline-and-authority.md` and `references/operating-principles.md`.
