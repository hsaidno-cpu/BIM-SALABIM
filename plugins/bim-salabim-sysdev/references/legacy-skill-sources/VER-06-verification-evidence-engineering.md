---
name: verification-evidence-engineering
description: Use for acceptance criteria, test-oracle design, exact-SHA CI validation, clean-checkout reproducibility, security scanning, SBOM/provenance, independent review, and evidence closure.
---

# Verification & Evidence Engineering

## Procedure
1. Read authoritative acceptance criteria and define observable test oracles before execution.
2. Bind every test to repository, exact SHA, command, fixtures, environment, tool versions, timestamp, result, log, artifact, and digest.
3. Distinguish PRESENT, IMPLEMENTED, EXECUTED, PASSED, FAILED, SKIPPED, NOT_RUN, UNKNOWN, NOT_APPLICABLE.
4. Verify clean-checkout reproduction and preserve exact inputs/configuration/dependency locks.
5. Run applicable security/supply-chain checks, including Trivy, Gitleaks, Syft, zizmor, and Scorecard when available and in scope. Tool presence is not execution; execution is not a clean result.
6. Keep executor-produced evidence separate from independent review. The author/executor is not the sole independent reviewer.
7. Read back all claimed source, commit, PR, CI, log, artifact, report, and receipt links.
8. Promote state only when its defined evidence exists. A report or green documentation workflow does not validate production runtime capability.
9. Preserve failed findings, negative tests, exceptions, and unresolved coverage.

## Output
Requirement-to-test matrix, exact-SHA evidence matrix, reproducibility receipt, security/SBOM provenance, independent review record, failure list, residual risk, allowed status promotion.
