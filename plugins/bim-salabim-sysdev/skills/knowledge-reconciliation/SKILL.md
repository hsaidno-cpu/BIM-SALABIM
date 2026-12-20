---
name: knowledge-reconciliation
description: Reconcile Sysdev Notion sources with GitHub implementation, tests, CI, operational evidence, lineage, source drift and status proposals.
---

# Knowledge Reconciliation — SYN-09

## Subskills
- **SYN-09A:** Notion/GitHub/external issuer/HSMART–HSO authority partition.
- **SYN-09B:** Trace source IDs/revisions to paths, commits, PRs, tests, CI, artifacts and receipts.
- **SYN-09C:** Freeze/classify drift and conflict; preserve both histories and reconcile explicitly.
- **SYN-09D:** Propose evidence-backed status change; mutation requires separate authority.
- **SYN-09E:** Continuous value preservation for deferred/rejected/incomplete/superseded/failed knowledge.
- **SYN-09F:** Read back both sides and compare IDs, digests, relations, state and evidence URLs.

Notion owns live product/roadmap/work-item/decision/approval state. GitHub owns implementation. External issuers own their content. HSMART–HSO owns accepted ecosystem Action Ledger authority. Never create a second ledger. A commit, open PR or evidence link is not itself VERIFIED/ACCEPTED.

## OHPI-SYSDEV domain contribution

SYN-09 reconciles SD-06 source SHA/build/artifact/SBOM/release evidence; SD-07 instruction-to-source-to-requirement-to-work-to-evidence lineage; SD-11 incident/operational/restore evidence; and SD-12 source/target lineage, transformation history, failures, deferred paths and CVR.

Preservation begins at the first Stage-I repository read, not when SD-12 is fully implemented. Preserve safe failure knowledge and recovery; reconcile Notion decisions/roadmap with GitHub code/revision/CI. A PR or document is not runtime verification.
