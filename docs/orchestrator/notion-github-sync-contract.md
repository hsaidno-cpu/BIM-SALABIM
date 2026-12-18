# Notion ↔ GitHub Continuous Synchronization Contract

**Status:** executable policy core and tests prepared; hosted event adapters not yet connected or activated.  
**Project:** `hsaidno-cpu/BIM-SALABIM`  
**Target plugin source:** `plugins/bim-salabim-orchestrator/`  
**Notion control page:** [Migration & Synchronization Control](https://app.notion.com/p/43a99868397f8113b65cc94dba546bd4)

## 1. Meaning of multidirectional synchronization

“Multidirectional” means that a change in either system is detected, re-fetched from its authoritative provider, classified, reconciled, and reflected as a permitted mirror or evidence reference in the other system. It does **not** mean that every field is overwritten in both directions.

| Data class | Canonical owner | Propagation |
| --- | --- | --- |
| Product concepts, requirements, architecture intent, prompt/SOP knowledge, roadmap, work-item definitions | Notion | Notion → versioned GitHub snapshot / generated draft PR; source ID and revision retained |
| Live work-item status, priorities, dependencies, decisions and approvals | Notion | GitHub receives read-only references/snapshots. GitHub events never overwrite these fields |
| Plugin skills, source code, schemas, tests, workflows, manifests and configuration | GitHub | GitHub → Notion implementation/evidence links, commit SHA and digest; do not duplicate source-of-code content into Notion |
| Commits, PRs, reviews, CI runs, build artifacts and releases | GitHub | GitHub → Notion evidence index; update only allowlisted evidence metadata |
| External standards, licenses and third-party assets | Original issuer/rightsholder | Notion records source, applicability, rights and status; GitHub stores only permitted metadata/derived artifacts |

## 2. Event-to-reconciliation pipeline

`Receive event → authenticate → deduplicate → fetch live source → paginate fully → normalize → digest → classify authority → evaluate policy → prepare bounded change → validate → write permitted mirror/evidence → read back → persist receipt → reconcile drift`

Events are change signals, not trusted source snapshots and not authorization. The provider's live object must be re-fetched. A webhook retry must not create duplicate side effects.

## 3. Event sources and hosted automation

Candidate Activepieces triggers/actions were discovered for:
- Notion updated page, new database item and updated database item.
- GitHub push, pull request, new commit and repository operations.
- Authenticated webhook intake for providers that can deliver signed event payloads.

The existing hosted Activepieces project is `Hary's Project` (`Bb1LS56nRCqh8XkI0I9Hl`). Current read-back found **zero flows, zero folders and zero provider connections**. Thus there is no live event subscription or workflow to claim as active. The Notion and GitHub ChatGPT connectors used in this session are not automatically reusable as Activepieces OAuth/API connections.

Required setup before activation:
1. Connect Notion to the Activepieces project using its OAuth connection or an internal integration secret, and share only the BIM-SALABIM root/pages/databases required by the manifest.
2. Connect GitHub using an OAuth/App connection scoped to `hsaidno-cpu/BIM-SALABIM`; minimum contents read/write for approved PR preparation, pull-request read/write as required, and Actions read for validation evidence. Do not grant administration, secrets, rulesets or deployment permissions for this synchronizer.
3. Configure event sources for the declared Notion root and selected databases, plus GitHub push/PR/check-run/release events.
4. Configure authenticated delivery (provider signatures or an HMAC secret stored in the automation platform secret store). Never place tokens/secrets in Notion, source code, logs or receipts.
5. Build and validate event-intake, reconciliation and reverse-evidence flows; test duplicate delivery, stale revisions, denied permissions, partial pages, retries and conflicts before publishing.

## 4. Automated actions allowed after connection

- Re-fetch and inventory mapped Notion pages, database rows, child pages, linked objects and permitted attachments within the declared BIM-SALABIM scope.
- Prepare a versioned GitHub knowledge snapshot and draft PR under `docs/notion-snapshots/`; do not merge it.
- Detect GitHub source changes, commits, PRs and CI runs, then update existing Notion evidence-index fields with links, SHA, digest and observed validation status.
- Reconcile both sides using source revision/digest, provider IDs and last successful receipts.
- Create a conflict record and HOLD when the source identity, ownership, digest, path mapping, rights or target baseline is uncertain.

## 5. Actions that remain human-gated

- Any change to source code, plugin behavior, skill routing, schemas or execution workflows beyond a source snapshot requires a scoped Task Contract and GOV-01 Authorization Envelope bound to exact repository, operation, base SHA, expected head SHA, scope digest, test evidence, expiry and nonce.
- Merge, release, deployment, repository permissions/secrets/rulesets, branch-protection changes, unattended code execution and autonomy escalation always require separate explicit authority.
- Notion roadmap, work-item status, approval, priority and dependency fields are never auto-promoted from a GitHub event.
- A CI pass cannot set `VERIFIED` or `ACCEPTED`; independent review and designated human acceptance are required.

## 6. Reliability model

Use a transport receipt store only. It records provider event IDs, payload digests, cursors, attempts, leases/fencing metadata, result, and retry/disposition. It is not a project task database and must never be presented as the canonical Action Ledger.

- Idempotency key: provider + stable event ID + source object ID + source revision/digest + target + operation.
- Pagination: persist cursor and prove the terminal state; never infer full coverage from a first page.
- Ordering: reject or quarantine stale/out-of-order events after a live source re-fetch.
- Retries: retry only classified transient faults; permission, identity, signature, scope, license and stale-approval failures stop.
- Conflicts: retain both source revisions and report `CONFLICTED`; never last-write-wins across different authorities.
- Deletion: preserve tombstone/provenance and require explicit review; never silently delete mirrored knowledge or negative evidence.
- Read-back: every write is re-fetched from the target and compared with expected IDs, revision, digest, fields and locator.

## 7. Operational states

`DISCOVERED → FETCHED → PAGINATION_COMPLETE → DIGESTED → RECONCILED`

Additional states: `ACCESS_DENIED`, `INCOMPLETE`, `SOURCE_MISSING`, `STALE`, `CONFLICTED`, `RETRYABLE_FAILURE`, `PERMANENT_FAILURE`, `NOT_APPLICABLE`.

## 8. Evidence required to declare synchronization active

- Notion and GitHub connections are read back and their allowed scopes documented.
- Notion and GitHub event triggers are enabled for the exact declared scope.
- Initial recursive baseline has pagination-complete receipts and per-object digests.
- A Notion page change produces one GitHub draft snapshot PR, with a source ID/revision mapping and duplicate-event test.
- A GitHub commit/PR/CI change updates only the mapped Notion evidence index, preserving status and approval fields.
- Reverse reconciliation identifies and preserves conflicting edits.
- Retry, idempotency, access-denied, stale-event, signature and rollback tests pass.
- Independent review accepts the synchronization behavior; runtime receipts and exact tested workflow version are inspectable.

Until all criteria are met, report `AUTOMATION_PREPARED` or `PARTIAL`, never `ACTIVE` or `VERIFIED`.
