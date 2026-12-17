# Source of Truth and Change Governance

## 1. Purpose

Define how BIM-SALABIM moves from Notion product knowledge and governance into a GitHub engineering repository without losing source lineage, authority, decision history, or evidence.

## 2. System ownership

| Information class | Primary authority | GitHub role |
| --- | --- | --- |
| Product identity and constitution | Notion Program Control Hub and identity decision | Versioned reference snapshot and links |
| Product requirements and user/workflow discovery | Notion P0.1, WT-01 case file, PRD records | Requirement IDs, implementation references, tests, and derived technical contracts |
| Roadmap, milestones, work-item status, and dependencies | Notion Master Roadmap and Delivery Register | Pull requests and commits link to existing records; no duplicate authoritative task status |
| Architecture proposals and decisions | Notion architecture pages and GOV-01 decision records | Accepted ADRs and implementation constraints after reconciliation |
| Prompt and execution-input contracts | Notion Prompt Library and Execution Input Contract | Versioned runtime contract only after approval and implementation |
| Evidence index and progress reviews | Notion evidence and review records | Test logs, CI links, artifact manifests, SBOMs, digests, and source receipts |
| Application source, schemas, tests, build and release configuration | GitHub | Canonical version history |
| External standards and third-party source material | Original authority or issuer, with rights and provenance recorded in Notion | References, metadata, permitted machine-readable rules, and tests; do not redistribute restricted material |

Notion and GitHub are complementary. Neither should silently take over the other's authoritative responsibilities.

## 3. Controlled translation: Notion to GitHub

For every source-derived engineering artifact:

1. Identify the exact Notion page/database/work-item and source revision.
2. Inventory linked assets, child pages, database rows, decisions, and unresolved questions.
3. Classify each statement as adopted decision, proposal, user-provided requirement, observed fact, inference, assumption, or unknown.
4. Map each requirement to a repository path, code boundary, test, or explicit unresolved item.
5. Preserve source identifiers and historical aliases. Do not rewrite FBIM-PROGRAM-001, FBIM-RM-0.1.0-DRAFT, or FBIM-WI-*.
6. Record the source link and the commit or pull request that implements or snapshots it.
7. Verify the GitHub write by reading back the exact path, commit SHA, and pull request state.
8. Update Notion evidence locators only when the corresponding evidence exists and the update is authorized.

A copied page is not automatically synchronized. A file inventory is not proof that every Notion asset has been transferred.

## 4. Change and approval boundary

For a governed action, the approval package must bind at least:

- unique Action ID;
- target repository and exact operation;
- base commit SHA and exact proposed head SHA;
- scope digest covering the changed paths and content;
- CI/test evidence digest, or explicit NOT_RUN disposition;
- expiry and nonce;
- exact decision and approving authority.

Any change to the target, base, head, scope, or evidence makes the approval stale and requires re-evaluation.

GOV-01 remains the human approval authority defined by the HSMART–HSO governance context. A repository branch, pull request, passing check, or written proposal is not itself a GOV-01 approval.

No merge, release, deployment, credential or permission change, repository-ruleset change, or increase in autonomous authority is performed by this documentation baseline.

## 5. Status semantics

Use separate states for planning and proof:

- **DRAFT / PROPOSED:** documented, not approved.
- **BACKLOG / READY / BLOCKED:** work-item state from the Notion register.
- **IMPLEMENTED:** code or artifact exists at a known commit.
- **TESTED:** specified tests actually ran and have inspectable results.
- **VERIFIED:** the required evidence and independent or designated verification criteria passed.
- **ACCEPTED:** the authorized acceptance authority recorded the decision.

Do not infer a higher state from a lower one. A planned test is not a test result. A passing unit test is not independent product acceptance. A local runtime pilot is not a BIM authoring capability.

## 6. Evidence and preservation

For material engineering claims, preserve:

- source locator and revision;
- repository, branch, base/head SHA;
- file/blob or artifact digest;
- environment and tool versions;
- test command, test oracle, raw result, and failure output;
- SBOM and license/provenance data when dependencies are adopted;
- independent review or designated reviewer disposition;
- limitations, negative results, recovery plan, and history.

Never delete a failed fixture or source record merely to produce a cleaner report. Preserve it, classify it, and record the remediation or supersession path.

## 7. Conflict resolution

When Notion and GitHub disagree:

1. Freeze both snapshots and record their revisions.
2. Identify whether the conflict concerns product intent, implementation truth, or evidence state.
3. Use Notion for roadmap, scope, decision, and work-item authority.
4. Use GitHub commit history and reproducible artifacts for implementation truth.
5. Do not resolve a material conflict by silently overwriting either source.
6. Record the reconciliation decision and update the affected references.

## 8. Current synchronization maturity

The current state is an initial repository bootstrap. The Notion source inventory is enumerated in [the source registry](../source-registry/notion-source-registry.md), but the full recursive source/asset census and bidirectional synchronization mechanism have not been completed or accepted.
