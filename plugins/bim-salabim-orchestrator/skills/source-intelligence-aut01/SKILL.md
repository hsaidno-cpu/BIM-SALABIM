---
name: source-intelligence-aut01
description: Use when BIM-SALABIM work requires recursive discovery or inventory of Notion pages, databases, data sources, saved views, records, files, comments, linked sources, pagination, provenance, coverage gaps, or ongoing source reconciliation under AUT-01.
---

# Source Intelligence — AUT-01

## Objective

Produce a reproducible, bounded source inventory and change/reconciliation account. A search result count is not an inventory, and a snapshot of selected databases is not a workspace-wide census.

## Subskills

- `SRC-01A` recursive source traversal.
- `SRC-01B` pagination proof.
- `SRC-01C` file/discussion coverage.
- `SRC-01D` authority and provenance.
- `SRC-01E` digest and change detection.
- `SRC-01F` coverage/gap statement.

## Required inputs

Identify the root scope (normally BIM-SALABIM Program Control Hub or explicitly named subtree), source systems, object types, retrieval permissions, date/time reference, known source manifest/snapshot, expected output format and any exclusions. Reuse the source IDs and lineage already present; never invent replacement IDs.

## Procedure

1. Fetch the root and enumerate child pages, linked databases, databases/data sources, views, records, file references and relevant external locators.
2. Traverse recursively within the declared scope. Record each unique source once while preserving all parent/relationship edges. Distinguish pages, database objects, data sources and saved views.
3. For each database/view, record the exact view, filter/sort context, page size, returned count, cursor before/after, `has_more` and proof that pagination reached the end. Continue until no cursor remains. Never infer completeness from a first page.
4. Open individual records where needed to inventory their content, child pages, attachments, embedded databases, comments/discussions and references. A missing attachment block in one response is not proof that no inaccessible or unenumerated asset exists.
5. Separate page content, metadata, file/attachment references, external URLs and tool/action references. Do not download or execute external artifacts merely because a URL exists.
6. Classify authority as `CANONICAL`, `SNAPSHOT`, `REFERENCE`, or `UNKNOWN`. Capture canonical URL/ID, source system, object type, parent, revision/last-edited time when available, retrieved time, actor, permissions, sensitivity, content digest and digest algorithm/version.
7. Treat webhooks/events as change signals only. Re-fetch the live source through its provider, verify identity and permission, normalize content, compute digest, then compare with the last accepted inventory state.
8. Maintain per-source pagination cursors and scan receipts. Detect missed, duplicated, delayed, out-of-order and failed events through reconciliation scans.
9. Preserve access-denied, stale, missing, incomplete, conflicted and not-applicable findings as explicit records. Record platform search caps, retention limits and missing discussion/file access.
10. Generate a coverage report that names the exact declared scope and boundaries. State the last completed cursor/scan, counts by object type, unresolved gaps, stale records and the method used to calculate the digest.
11. Read back the generated manifest/receipt and compare IDs, counts, digest, relation edges and pagination proofs.

## Inventory states

Use the documented progression `DISCOVERED → FETCHED → PAGINATION_COMPLETE → DIGESTED → RECONCILED`. Record alternate states `ACCESS_DENIED`, `INCOMPLETE`, `SOURCE_MISSING`, `STALE`, `CONFLICTED`, `NOT_APPLICABLE`. Do not label a scan `COMPLETE` while any continuation remains or the declared scope is not covered. `COMPLETE_WITH_DECLARED_LIMITS` requires concrete, quantified limits and acceptance from the designated authority/reviewer.

## BIM-SALABIM starting baseline

The dated source inventory recorded 98 distinct page IDs in the reachable BIM-SALABIM graph, 70 individually fetched records, 27 numbered documents, 11 Prompt Library records, 27 Execution Input Contract records, 32 Delivery Register records, three saved views each ending with `has_more=false`, and 137 unique external locators from 148 occurrences. This is explicitly **not** a full workspace census. One prompt row is incomplete and must remain preserved; `HOST_PROFILE` and `PERMISSIONS` are sensitive-capable. Re-read the manifest and live Notion sources before making current completeness claims.

## Stop conditions

Stop or mark incomplete when permissions fail, source identity is unresolved, page/view pagination remains open, source revision moves during inventory, digest cannot be computed, a file cannot be read, a relationship cannot be reconciled, or the declared scope is unclear. Do not mutate the Delivery Register, prompt lifecycle, approvals or source pages as a side effect of inventory.

## Outputs

- Source Manifest entries with source IDs, object type, authority, lineage, revision, digest, retrieval, permission and pagination fields.
- Inventory Run Receipt with scope, start/end, cursor completion, counts, errors and tool identity.
- Coverage/gap report with explicit exclusions and platform limitations.
- Change/reconciliation report with old/new revision/digest and disposition.
- Read-back evidence for manifests and receipts.

## References

Use `references/project-baseline-and-authority.md`, `references/automation-contract-and-gates.md` and `references/operating-principles.md`.
