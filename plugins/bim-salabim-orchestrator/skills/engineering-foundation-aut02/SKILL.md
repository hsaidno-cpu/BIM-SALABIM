---
name: engineering-foundation-aut02
description: Use when inspecting BIM-SALABIM GitHub repository anatomy, exact commit baselines, files/manifests, workflows, CI runs, build/test readiness, security, licenses, branch protection proposals, or AUT-02 engineering foundation.
---

# Engineering Foundation — AUT-02

## Objective

Establish what the repository actually contains and what can reproducibly be checked before any coding-agent or automation write capability is considered.

## Subskills

- `ENG-02A` exact repository baseline.
- `ENG-02B` artifact anatomy.
- `ENG-02C` CI/workflow forensics.
- `ENG-02D` security and supply-chain baseline.
- `ENG-02E` build/test readiness.
- `ENG-02F` repository control recommendations.

## Procedure

1. Resolve the exact repository, owner, visibility, default branch, current branch/ref SHA, permissions and retrieval timestamp. Use the current ref read-back, not a remembered SHA.
2. Enumerate the complete repository tree at the selected commit. Capture path, file type, blob/tree identity and size where available. Inventory documentation, schemas, prompts, source code, generated snapshots, dependency manifests, build manifests, tests, workflows, templates, release files and ownership metadata.
3. Inspect `README`, contributing/governance/source-of-truth files, manifests, dependency declarations, tests, CODEOWNERS, workflow YAML, licensing and security config. Distinguish missing files from inaccessible paths.
4. Inspect each workflow's trigger, permissions, action versions/pinning, job dependencies, checkout, build/test commands, artifacts and logs. Fetch run/job/step outcomes when available. A workflow file alone is not proof of product CI; a skipped script or checkout failure is not a test pass.
5. Classify every check as `PRESENT`, `IMPLEMENTED`, `EXECUTED`, `PASSED`, `FAILED`, `SKIPPED`, `NOT_RUN`, `NOT_APPLICABLE`, or `UNKNOWN` with its exact commit/run evidence.
6. Assess secret handling, least privilege, action pinning, dependency/license provenance, supply-chain scanning, external scripts and untrusted-input execution boundaries.
7. Identify accepted stack/build/test capabilities. Do not infer a stack from incidental YAML, README examples, candidate repositories or a local pilot.
8. Define validation profiles by change class: docs, schema/contract, code, dependency, workflow, packaging/release. Name exact test oracles and commands only when they exist or are clearly proposals.
9. Recommend branch protection/ruleset and CODEOWNERS requirements. Do not mutate repository administration, permissions, branch protection or secrets through this skill.
10. Record exact base/head SHAs, workflow run IDs, CI checks, raw logs and artifacts. Verify every referenced artifact can be read back.

## Current BIM-SALABIM interpretation

The canonical GitHub repository exists, but the README says no installable BIM application, usable application UI, authoring engine, installer or application package is available. Application source baseline and technology stack are not established; BIM domain model and product CI are not accepted; existing workflows are templates/examples and previous checkout failure prevented later checks from running. The observed `main` SHA and PR #4 status are dated values in `references/project-baseline-and-authority.md`. Refresh before any write or readiness decision.

## Minimum documentation/contract check candidates

Markdown structure/lint; JSON/JSON Schema parsing; schema fixture validation; internal path/reference validation; link checking; secret detection; workflow YAML structure validation. Do not report these as implemented or passing until actual exact-SHA runs and inspectable results exist.

## Stop conditions

Stop when repository/branch/SHA is ambiguous, required files cannot be read, CI data is missing, workflow results do not match the exact head, the stack/build/test oracle is unknown, a license/security concern is unresolved, or a proposed administration change lacks separate approval.

## Outputs

Repository Baseline Manifest; path/artifact inventory; workflow/CI audit; test/readiness matrix; security/license/supply-chain gaps; least-privilege recommendations; exact evidence locators; blockers and next eligible step.
