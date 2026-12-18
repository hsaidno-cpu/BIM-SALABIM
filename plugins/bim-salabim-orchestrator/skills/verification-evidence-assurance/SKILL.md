---
name: verification-evidence-assurance
description: Use when BIM-SALABIM needs acceptance criteria, test-oracle design, exact-commit CI validation, reproducibility checks, independent review, provenance/SBOM evidence, artifact read-back, or verified/accepted status assessment.
---

# Verification & Evidence Assurance

## Objective

Determine what the available evidence actually proves, at what revision, under what conditions and with what limitations. A claim, planned test, CI file or agent self-review is not proof of verified capability.

## Subskills

- `VER-08A` acceptance/test-oracle review.
- `VER-08B` exact-SHA validation.
- `VER-08C` reproducibility.
- `VER-08D` independent review.
- `VER-08E` provenance/assurance.
- `VER-08F` read-back and closure.

## Procedure

1. Read the acceptance criteria before inspecting outcomes. Ensure each is observable, scoped, testable and linked to a requirement/source.
2. Define the test oracle: expected behavior, allowed tolerance, fixtures, environment, input version, failure condition and responsible test/reviewer.
3. Confirm the exact repository/ref/commit and calculate/record the changed scope. Run only supported checks; distinguish planned, implemented, executed, passed, failed, skipped and not-run.
4. Bind every check to the exact tested SHA, workflow run ID, job/step, command, environment/tool version, timestamp, result and artifact digest. Any source or head change after the run makes its result stale for the new head.
5. For reproducibility, preserve test inputs, fixtures, commands, configuration, dependency versions, environment metadata and raw logs. Record limitations and nondeterminism.
6. For third-party dependencies, evaluate provenance, source identity, license evidence, version pinning, relevant security checks and SBOM/attestation needs.
7. Keep executor-produced checks distinct from independent review. A person or component that authored/executed a change cannot be presented as an independent reviewer of that same change. Route architectural, structural, MEP, standards or statutory review to an appropriately qualified reviewer.
8. Fetch/read back code/artifact, commit, PR, CI run, logs, reports and receipts. Check that the references resolve and the artifact digest matches the claimed value.
9. Assess state without skipping levels: `IMPLEMENTED` requires an identifiable artifact; `TESTED` requires actual required tests at exact SHA; `VERIFIED` requires the required evidence and independent/designated checks; `ACCEPTED` requires an authorized human acceptance record.
10. Report negative results, missing coverage, unsupported claims, stale evidence and unresolved risk. Do not delete or conceal a failed fixture to make the result look clean.

## Assurance dimensions

Use the currently authoritative BIM-SALABIM/HSMART evidence rubric and its source/version. Do not invent or silently redefine a 9E dimension, threshold, or acceptance rule. State when an assurance rubric is proposed, incomplete or not loaded.

## Stop conditions

Wrong or missing SHA, missing required run, failed check, skipped step, inaccessible log/artifact, missing test oracle, incomplete source coverage, insufficient license/security evidence, absent independent review or absent acceptance decision prevents the corresponding status promotion.

## Output

Requirement-to-check matrix, exact tested SHA, reproducibility manifest, CI/run/log/artifact references, provenance/SBOM/security evidence where relevant, independent reviewer disposition, failed/NOT_RUN list, allowed status level and residual risk.
