# BIM-SALABIM project baseline and source authority

**As-of:** 17 December 2026 (Asia/Makassar). Re-fetch authoritative sources before any new status, readiness, or implementation claim.

## 1. Identity and repository

- Product identity: **BIM-SALABIM — Smart-Standard Architecture & Lifecycle Autopilot for Built-Environment Intelligence Management**.
- Canonical documentation/engineering repository: `hsaidno-cpu/BIM-SALABIM`.
- Default branch: `main`.
- Observed `main` commit: `35f7c8c71d968dd522b6b8071f2489a08deef84ddcfa4d6acdfc280f985f7ee4`.
- The repository is a documentation/governance and source-snapshot baseline, not yet an implemented BIM application.

## 2. Authority partition

| Information class | Authority | GitHub's role |
|---|---|---|
| Product identity and constitution | Notion Program Control Hub and identity decision | Versioned reference and links |
| Product requirements, user/workflow discovery | Notion P0.1, WT-01 and PRD records | Requirement IDs, technical contracts, tests and implementation references |
| Roadmap, milestones, work-item state and dependencies | Notion Master Roadmap and Delivery Register | Link PRs/commits to existing records; no duplicate authoritative task state |
| Architecture proposals and decisions | Notion architecture pages and GOV-01 decision records | Accepted ADRs and implementation constraints after reconciliation |
| Prompt and execution-input contracts | Notion Prompt Library and Execution Input Contract | Versioned runtime contract only after approval and implementation |
| Evidence index and progress reviews | Notion evidence/review records | CI logs, test reports, manifests, SBOMs, digests and receipts |
| Application source, schemas, tests, build and release configuration | GitHub | Canonical implementation history |
| External standards and third-party material | Original issuer/authority, with rights and provenance recorded in Notion | References and permitted metadata/rules/tests only |

A commit or PR does not change Notion work-item status by itself. A GitHub snapshot does not supersede a Notion source. A Notion statement about implementation does not replace actual code, runtime or test evidence.

## 3. Source coverage snapshot

The reachable BIM-SALABIM Notion graph snapshot records:

- 27 numbered documents (#01–#27) identified and indexed;
- 98 distinct page IDs in the core graph;
- 70 individually fetched record pages;
- Prompt Library: 11 records (10 named P-01–P-10, one incomplete record preserved);
- Execution Input Contract: 27 records (26 required, one optional);
- Delivery & Milestone Register: 32 records (30 work items, two milestones);
- three saved database views, each read to `has_more=false`;
- 137 unique external source locators from 148 occurrences;
- Delivery Register snapshot: 32/32 Backlog.

This is a bounded inventory of the reachable BIM-SALABIM graph and the selected database views. It is not a census of the whole Notion workspace. The broad search was capped at 50 results; version-history retention and suggested-edit access were limited; no attachment found in fetched pages is not proof that hidden/inaccessible attachments do not exist; external locators have not thereby passed license or content review.

## 4. Execution input dictionary

Reuse the existing BIM-SALABIM Execution Input Contract. It defines 27 fields, including `PROJECT_ID`, `APPROVAL`, `ROADMAP_REVISION`, `ROADMAP_ID`, `HOST_PROFILE`, `HOST_MODE`, `WORK_ITEM_ID`, `TASK_MODE`, `SCOPE_IN`, `SCOPE_OUT`, `OBJECTIVE`, `INPUTS`, `REPOSITORY`, `BASELINE`, `HARDWARE_CLASS`, `ENVIRONMENT`, `LICENSE_CONTEXT`, `STANDARDS_CONTEXT`, `DEPENDENCIES`, `PERMISSIONS`, `ROLLBACK`, `STOP_CONDITIONS`, `ACCEPTANCE`, `OUTPUTS`, `VERIFICATION`, `DOCUMENTATION`, and `AS_OF`.

`HOST_PROFILE` and `PERMISSIONS` are sensitive-capable. Never export actual secrets, credentials, private values, tokens, or secret-manager contents into Notion snapshots, prompts, logs, or plugin artifacts. Reuse the dictionary; do not create a competing one.

## 5. Current maturity observed in repository README and Notion records

- No installable BIM-SALABIM application, usable UI, authoring engine, installer or application package is established.
- Application source baseline has not been established; technology stack is not selected.
- BIM domain model is not accepted; reference hardware and benchmarks are not accepted/run.
- Application build/runtime is not implemented/verified.
- Existing GitHub Actions files are not accepted as product CI; observed workflows include generic/template examples and a failed checkout run.
- WT-01 is a documented north-star workflow; field validation and MVP selection remain pending.
- AIIL v0.3 is a draft proposal; model/provider and runtime/agent framework are not selected; acceptance is not tested.
- FLOSS candidate inventories are research seeds, not adoption decisions.

Never describe any of these proposals as live application capability.

## 6. AUT-01–AUT-03 and PR #4

The Notion page **BIM-SALABIM Smart Automation Architecture & Engineering Execution Contract v0.1** (`BSB-AUTO-ARCH-001`, version `0.1.0-draft`) states that the automation design is **DRAFT / PROPOSAL / NOT APPROVED FOR RUNTIME IMPLEMENTATION**. AUT-01–AUT-03 are provisional work-package labels, not actual Delivery Register IDs. It does not authorize runtime automation, coding-agent activation, merge, release, deployment, credential/permission changes, ruleset changes or autonomy increases.

The documentation proposal was represented by GitHub PR #4:
- PR: https://github.com/hsaidno-cpu/BIM-SALABIM/pull/4
- Base: `main` at `35f7c8c71d968dd522b6b8071f2489a08deef84ddcfa4d6acdfc280f985f7ee4`.
- Observed PR head: `4242ce14a8dc65eed73e19dfa8767409aa83bf27b83652c1c6c94bd04914480c`.
- Observed state: OPEN / DRAFT / NOT MERGED.
- Changed files: `docs/README.md`, `docs/automation/smart-automation-architecture-and-execution-contract-v0.1.md`, `docs/contracts/automation/automation-contract.schema.json`.
- The PR states that full runtime contract tests were NOT_RUN, product/runtime tests were NOT_RUN / NOT_APPLICABLE, and existing generic CI is not an accepted product validation pipeline.

Re-read the current PR and exact head before relying on these values in later work; they are a dated observation, not a permanent baseline.

## 7. Key Notion sources

- Program Control Hub: https://app.notion.com/p/42c99868397f81a69f83f5762d80f37e
- Smart Automation Architecture & Engineering Execution Contract v0.1: https://app.notion.com/p/43999868397f813eb776c84efc309819
- Engineering Workflows & SOP Handbook: https://app.notion.com/p/42c99868397f81c89792eb51185b6584
- Execution Input Contract database: https://app.notion.com/p/42c99868397f8159a859e3809a076a77
- AIIL Architecture v0.3 draft: https://app.notion.com/p/43899868397f81ddabcfecf44dc0c3d2
- FLOSS Repository Reuse & Integration Program v0.4 draft: https://app.notion.com/p/43899868397f81d7aa3ee925cdf41a7b
- Program Progress & PRE Formative Review, 16 Dec 2026: https://app.notion.com/p/43899868397f810aa90bf108976989b9
- WT-01 Project Reconstruction Evidence File: https://app.notion.com/p/43699868397f814aa269c10213fed34d

## 8. Key GitHub sources

- Repository: https://github.com/hsaidno-cpu/BIM-SALABIM
- README: https://github.com/hsaidno-cpu/BIM-SALABIM/blob/main/README.md
- Source-of-truth policy: https://github.com/hsaidno-cpu/BIM-SALABIM/blob/main/docs/governance/source-of-truth.md
- Execution input contract: https://github.com/hsaidno-cpu/BIM-SALABIM/blob/main/docs/contracts/execution-input-contract.md
- WT-01 workflow snapshot: https://github.com/hsaidno-cpu/BIM-SALABIM/blob/main/docs/workflows/WT-01.md
- PR #4: https://github.com/hsaidno-cpu/BIM-SALABIM/pull/4

## 9. Conflict and freshness protocol

When Notion and GitHub disagree:
1. Freeze/read both source revisions and record retrieval times.
2. Identify whether the conflict concerns product intent, work-item/decision authority, implementation truth, or evidence state.
3. Use Notion for roadmap, scope, decision and work-item authority.
4. Use Git history, exact artifacts and reproducible CI for implementation truth.
5. Never silently overwrite either source; record the reconciliation decision and update only authorized references.
