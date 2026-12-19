---
name: source-intelligence-aut01
description: Source discovery and inventory for Notion/GitHub records, pagination, lineage, files, discussions, digest tracking and reconciliation.
---

# Source Intelligence — SRC-01 / AUT-01

## Subskills
- **SRC-01A:** Recursive Notion/GitHub traversal with stable IDs and relation edges.
- **SRC-01B:** Pagination proof: page size, cursor, counts, has_more and end receipt.
- **SRC-01C:** Files, attachments, folders, comments, discussions and embedded data sources.
- **SRC-01D:** Authority class, owner, revision, retrieval, permissions and provenance.
- **SRC-01E:** Normalized digest/version, freshness and source drift.
- **SRC-01F:** Missing, inaccessible, incomplete, restricted, stale, conflicted and excluded gaps.

## Procedure
Declare scope; traverse recursively; exhaust cursors; inspect material artifacts; classify CANONICAL/SNAPSHOT/REFERENCE/UNKNOWN; compute normalized digest; refetch webhook-changed sources; preserve gaps; read back inventory receipts. A search result count is not an inventory. No implicit status or approval mutation.

## Output
Source Manifest, Inventory Run Receipt, explicit coverage/gap report and reconciliation map.
