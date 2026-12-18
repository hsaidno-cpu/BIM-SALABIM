---
name: knowledge-reconciliation
description: Use when reconciling BIM-SALABIM Notion knowledge with GitHub documentation, implementation, PRs, CI, artifacts and evidence; resolving source drift; preserving identifiers/history; or proposing evidence-backed status updates.
---

# Knowledge Reconciliation

## Objective

Keep source intent, implementation truth and evidence lineage synchronized without creating duplicate authorities or losing rejected, deferred, incomplete or failed knowledge.

## Subskills

- `SYN-09A` authority partition.
- `SYN-09B` traceability mapping.
- `SYN-09C` drift/conflict resolution.
- `SYN-09D` status/evidence reconciliation.
- `SYN-09E` continuous value preservation.
- `SYN-09F` read-back audit.

## Authority map

- Notion: live product identity/constitution, requirements, roadmap, milestone/work-item state, dependencies, decisions, approvals, prompt/input contracts and evidence index.
- GitHub: implementation files, source code, schemas, tests, CI/workflows, branches, commits, PRs, releases and machine-readable artifact evidence.
- External issuer: the authoritative standard, license, regulation or third-party source itself.
- HSMART–HSO canonical governance/Action Ledger: shared ecosystem control contracts where accepted and available; do not clone them in BIM-SALABIM or this plugin.

## Procedure

1. Read the authoritative Notion source and current GitHub destination. Capture exact page/record IDs, revisions, current branch/head SHA, retrieval times and permissions.
2. Classify content as requirement, adopted decision, proposal, observed fact, inference, assumption, unknown, superseded or historical. Do not let a newer edit time automatically override a formally accepted decision.
3. Map every material source to destination path(s), commit/PR, test, CI run, artifact digest and receipt. Preserve original identifiers and historical aliases, including `FBIM-PROGRAM-001`, `FBIM-RM-0.1.0-DRAFT` and official `FBIM-WI-*` records.
4. Detect missing mappings, stale snapshots, orphaned destination files, untracked sources, duplicate records, digest mismatches, missing evidence locators and source conflicts.
5. If sources disagree, freeze both versions, identify the conflict type (product intent, work-item state, implementation truth, evidence state, license/authority) and apply the correct source-of-truth boundary. Never silently overwrite or choose whichever text looks newest.
6. Propose a reconciliation record with source identity/revision, destination commit/path, digest, difference, chosen disposition, reviewer/approval requirement and rollback/history locator.
7. Update Notion/GitHub only when explicitly requested and the operation is within connector permissions and exact authorization. A filled Evidence Locator is not itself acceptance; a GitHub commit/PR does not mutate Notion state automatically.
8. Preserve all incomplete, inaccessible, deferred, rejected, superseded and failed source material, along with its lineage and reason. Route reusable information to a valid destination under its license/rights; do not delete it merely because it is not adopted.
9. Read back both source and destination and compare the persisted identifiers, digests, relationships, status and evidence URLs.

## Status discipline

Do not infer `Implemented`, `Tested`, `Verified` or `Accepted` from a copied document, open PR, filled evidence locator or agent narrative. Use the contract status semantics and require authorization for status mutations. Never convert `AUT-01`, `AUT-02`, or `AUT-03` draft labels into actual Delivery Register IDs without a reconciled and approved action.

## Output

Source-to-artifact mapping, mismatch/drift register, source-of-truth decision, exact GitHub commit/PR/CI evidence, Notion status evidence, proposed or completed changes, preserved historical dispositions and a reconciliation read-back receipt.
