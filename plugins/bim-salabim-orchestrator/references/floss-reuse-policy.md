# FLOSS reuse, adoption and value-preservation policy

**Source:** BIM-SALABIM FLOSS Repository Reuse & Integration Program v0.4.0-draft. It is a research proposal, not an adoption decision.

## Strategic principle

Reuse proven capability; own the integration contracts; build only the gaps that cannot be safely and economically reused.

Do not confuse a repository's existence, stars, popularity, demo, license badge or marketing claim with validated suitability. Do not adopt a whole heavyweight application where a narrow library/adapter is enough. Avoid duplicate project, geometry, job, capability or governance authorities.

## Candidate integration modes

| Mode | Definition | Typical use |
|---|---|---|
| `REUSE_LIBRARY` | Depend on a maintained library/package through a versioned API | IFC parser, geometry, data model, formats |
| `ADAPTER` | Maintain a boundary around an external tool | Native application/engine interoperability |
| `WORKER_SERVICE` | Run an external engine as an isolated, qualified process/service | Structural solver, energy simulation, large conversion |
| `OPTIONAL_PLUGIN` | Separately installable module/extension | Specialist workflows and application integrations |
| `DATA_STANDARD` | Adopt a public specification/schema/dictionary/test corpus | IFC, IDS, BCF, bSDD, classification |
| `REFERENCE_ONLY` | Study design, UX, algorithms or workflows without adopting code | Mature full applications and patterns |
| `FORK` | Controlled branch only when upstream cannot meet a necessary requirement | Narrow patches with upstream strategy; exceptional |
| `DEFER` | Retain for future evaluation pending evidence, rights, maturity or dependency resolution | Unclear/early candidates |
| `REJECT` | Exclude with a recorded reason | Incompatible rights, unsafe code, duplicate authority or irrelevance |

`DEFER` and `REJECT` are decisions about the current adoption path, not permission to discard knowledge. Preserve source identity, reason, evidence, unresolved questions, alternatives and re-entry conditions. Reassess or transform useful knowledge/assets where possible instead of deleting them.

## Candidate evaluation sequence

1. Define the required capability and real workload, not a favored project name.
2. Identify official repository, documentation, release and maintainer.
3. Verify license at root, relevant subdirectories/packages and transitive dependency level; record uncertainty.
4. Inspect maintenance, bus factor where evidence exists, issue/PR activity, releases, security advisories, dependency health and supported platforms.
5. Inspect architecture, interfaces, data model, file formats, interoperability, performance claims and resource profile.
6. Run a reproducible spike or benchmark on declared reference hardware when performance or feasibility matters. If not run, mark `NOT_RUN`.
7. Evaluate data boundary, isolation, network behavior, supply-chain risk, build reproducibility, upgrade path and rollback.
8. Select the least coupling integration mode and quantify adapter/maintenance cost.
9. Compare reuse vs adapt vs build, including lifecycle cost and exit strategy.
10. Prepare an ADR with evidence, trade-offs, rights, version pinning, migration, rollback, tests and approval requirement.
11. Do not call a candidate adopted/implemented/verified until the relevant rights, integration and acceptance gates pass.

## Minimum evidence record

- stable candidate ID and canonical upstream URL;
- owner/maintainer and retrieval time;
- exact release/tag/commit digest;
- root and component license evidence, plus dependency license inventory;
- official documentation and support policy;
- maintenance/security observations and limitations;
- capabilities actually tested and workload/benchmark details;
- integration mode and boundary contract;
- adapter/fork delta and upstream contribution plan;
- data/security/resource implications;
- migration, rollback, deprecation and exit strategy;
- decision state, reviewer and approval evidence.

## Decision state separation

Use explicit distinctions such as `DISCOVERED`, `SOURCE_REVIEWED`, `LICENSE_REVIEWED`, `ANALYZED`, `SPIKE_NOT_RUN`, `SPIKE_PASSED`, `PROPOSED`, `APPROVED`, `INTEGRATED`, `TESTED`, `VERIFIED`, and `ACCEPTED` only where evidence supports them. The candidate program's exact canonical lifecycle/schema must be re-read before updating source records.
