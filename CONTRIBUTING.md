# Contributing to BIM-SALABIM

This document defines the proposed repository contribution workflow. It does not grant permissions or replace the governance approval required for material changes.

## 1. Before changing anything

1. Identify the relevant Notion requirement, work item, decision, or source record.
2. Confirm the source revision and current status. Do not promote a Backlog or draft item to implementation-ready by inference.
3. Define the change scope, exclusions, dependencies, acceptance criteria, risks, and rollback or recovery path.
4. Check whether a required GOV-01 decision exists and whether it covers this exact action and target.
5. Inspect existing repository content and preserve its history.

The current Notion Delivery Register baseline has 32 records and all are recorded as Backlog. A proposed task, created branch, or opened pull request does not change that status.

## 2. Branch and pull request workflow

Until repository protection and CI policy are formally configured:

- Work on a dedicated branch from a recorded base commit.
- Do not push implementation changes directly to main.
- Open a reviewable pull request; use draft status while requirements, evidence, or decisions remain incomplete.
- Record the exact base SHA and head SHA.
- Keep one bounded change objective per pull request.
- Do not merge, release, deploy, change credentials, alter permissions, change repository rulesets, or increase autonomy without the separate authorization required for that action.

The current repository baseline has an unprotected main branch and no configured GitHub Actions workflows. This is an observed condition, not a recommendation to bypass review.

## 3. Required traceability

Every material change must identify:

- Notion source page and source revision;
- stable work-item or decision identifier, where one exists;
- repository path(s) changed;
- requirements addressed and explicitly excluded;
- acceptance criteria and test oracle;
- dependencies and affected architecture boundaries;
- evidence, including test output and artifact digests where applicable;
- known failures, limitations, and unresolved risks;
- rollback or recovery considerations;
- reviewer and approval disposition.

Do not invent a work-item ID or silently rewrite legacy identifiers such as FBIM-WI-*.

## 4. Engineering quality

When the technology stack is accepted, the applicable implementation contribution must include reproducible build and test instructions, deterministic fixtures, negative tests, dependency and license provenance, and evidence appropriate to the change.

Before a stack is accepted, do not add runtime dependencies merely to make the repository look more complete. Do not invent a build command, test result, package, compatibility claim, or supported file format.

Preserve failing cases and negative evidence. A failed test is a finding to investigate, not a reason to erase the fixture or change its expected result without an approved rationale.

## 5. 9E evidence expectations

Evaluate the change against the relevant 9E dimensions: Effective, Efficient, Executable, Evaluative, Evolutionary, Ethical, Evidentiary, Explainable, and Enduring.

The 9E dimensions are not an averaged score. A critical blocker cannot be offset by a pass in an unrelated dimension. Record NOT_RUN, NOT_MEASURED, BLOCKED, CONDITIONAL, PASS, or NOT_APPLICABLE with a reason and evidence.

## 6. Notion and GitHub synchronization

Notion and GitHub are complementary systems, not competing task databases:

- Notion owns the program roadmap, requirements, work-item status, decisions, and evidence index.
- GitHub owns implementation source, versioned technical files, tests, CI definitions, and pull request history.
- A GitHub change must link back to its Notion source.
- A Notion status or decision must not be inferred from the existence of a GitHub branch, commit, issue, or pull request.
- Synchronization must be explicit, idempotent, provenance-preserving, and read-back verified.

See [Source of Truth and Change Governance](docs/governance/source-of-truth.md).

## 7. Definition of done

A change is not complete merely because files were committed. Its completion level must be reported accurately as planned, implemented, tested, verified, or accepted. The exact criteria are defined by the relevant Notion work item and approval record.
