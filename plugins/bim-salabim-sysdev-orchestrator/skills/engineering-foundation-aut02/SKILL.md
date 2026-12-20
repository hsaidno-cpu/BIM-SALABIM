---
name: engineering-foundation-aut02
description: Inspect Sysdev repository baselines, code/service anatomy, manifests, build/test, workflows, CI, security, licenses and supply-chain evidence.
---

# Engineering Foundation — ENG-02 / AUT-02

## Subskills
- **ENG-02A:** Exact repo identity, branch/ref, commit SHA, tree and permissions.
- **ENG-02B:** Code/module/service/worker/artifact anatomy, APIs, schemas, dependencies and migrations.
- **ENG-02C:** CI triggers, permissions, action pinning, exact-SHA jobs/steps, logs and artifacts.
- **ENG-02D:** Secrets, threat boundaries, licenses, provenance, SBOM and supply-chain risk.
- **ENG-02E:** Accepted stack/build/test readiness, fixtures and missing oracles.
- **ENG-02F:** Least-privilege, CODEOWNERS, branch and required-check recommendations only.

## Procedure
Reread exact repository baseline. Inventory source/build/test/dependency/security assets. Inspect workflow triggers, permissions, checkout/build/test, logs and artifacts. Distinguish template, present, implemented, executed, passed, failed, skipped and NOT_RUN. Never infer stack or product CI from examples. Do not mutate repo administration. Bind all checks to exact SHA.

## Output
Repository baseline manifest, artifact map, CI/readiness report, security/license gaps and evidence locators.
