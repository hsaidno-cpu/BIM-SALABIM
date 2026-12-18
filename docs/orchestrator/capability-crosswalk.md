# BIM-SALABIM Orchestrator Capability Crosswalk

**Source package:** `bim-salabim-orchestrator` v0.1.0  
**Release:** `splugrel_6b23b3969e808191bdf7f24225bcdc4f`  
**Taxonomy total:** 60 plugin-local subskill identifiers across 10 skills.  
**Maturity:** source-defined; untested until this repository's validation workflow runs on an exact commit. A taxonomy identifier is not a runtime invocation or verified capability.

| Skill ID | Skill directory | Subskill IDs | Count | Primary responsibility |
| --- | --- | --- | ---: | --- |
| BSO-00 | `bim-master-orchestrator` | BSO-01–BSO-05 | 5 | Intent/domain routing, current source resolution, dependency/gate planning, minimal skill composition and claim/status classification |
| SRC-01 | `source-intelligence-aut01` | SRC-01A–SRC-01F | 6 | Recursive source graph traversal, pagination proof, file/discussion inventory, authority/provenance, digest/change detection and gap accounting |
| ENG-02 | `engineering-foundation-aut02` | ENG-02A–ENG-02F | 6 | Exact repository baseline, artifact anatomy, CI/workflow forensics, security/supply chain, build/test readiness and repository controls |
| CTR-03 | `integration-contract-aut03` | CTR-03A–CTR-03F | 6 | Event envelope, source manifest, task contract, authorization envelope, receipts and reliability controls |
| REQ-04 | `requirement-task-intelligence` | REQ-04A–REQ-04F | 6 | Intent extraction, requirement decomposition, dependency graph, eligibility, prioritization and non-mutating work proposals |
| BIM-05 | `bim-lifecycle-aiil` | BIM-05A–BIM-05G | 7 | WT-01 stages, multimodal intake, intent compiler, BIM-IR, capability routing, preview/approval boundary and professional review |
| FLO-06 | `floss-reuse-intelligence` | FLO-06A–FLO-06F | 6 | Discovery, provenance/license, architecture fit, integration-mode selection, reuse/adapt/build and adoption ADR |
| EXE-07 | `bounded-engineering-execution` | EXE-07A–EXE-07F | 6 | Preflight, scope lock, approval validation, bounded GitHub mutation, failure/rollback and authority escalation |
| VER-08 | `verification-evidence-assurance` | VER-08A–VER-08F | 6 | Acceptance/test oracle, exact-SHA validation, reproducibility, independent review, provenance and read-back closure |
| SYN-09 | `knowledge-reconciliation` | SYN-09A–SYN-09F | 6 | Authority partition, traceability, drift/conflict resolution, status/evidence reconciliation, value preservation and read-back audit |
| **TOTAL** | **10 skill files** | **60 identifiers** | **60** | **Plugin-local reasoning/router design; no runtime capability claimed** |

## Explicit source defect preserved

The source taxonomy defines BSO-01–BSO-05, but the source master `skills/bim-master-orchestrator/SKILL.md` does not list these five entries in its own subskill section. The v0.1.0 source is mirrored without alteration. The discrepancy is recorded as an issue to repair in a new plugin version, with dedicated trigger, input/output and negative tests. The migration does not silently rewrite an immutable source release.

## Scope boundary

- BSO-00 is the only plugin master router.
- Notion remains authority for product requirements, roadmap, decisions, approvals and live work-item state.
- GitHub remains authority for source code, skill files, schemas, tests, workflows, branches, commits, PRs and CI evidence.
- The plugin does not own a second project database, scheduler, canonical Action Ledger, engineering solver or approval authority.
- A skill being present or selected is not proof that a host invoked it; a successful documentation test is not BIM product capability evidence.
