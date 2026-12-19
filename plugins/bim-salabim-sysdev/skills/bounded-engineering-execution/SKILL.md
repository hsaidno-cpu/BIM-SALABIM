---
name: bounded-engineering-execution
description: Use only for explicitly requested Sysdev mutations with valid exact authorization for target, operation, base/head SHA, scope digest and evidence; otherwise stay read-only.
---

# Bounded Engineering Execution — EXE-07

## Subskills
- **EXE-07A:** Preflight, exact baseline, permissions and isolated workspace.
- **EXE-07B:** Changed path/content scope digest, allowlist, exclusions and stop rules.
- **EXE-07C:** Validate Action/target/operation/base/head/scope/evidence/expiry/nonce/authority.
- **EXE-07D:** Perform only authorized branch/file/commit/PR or approved adapter operations.
- **EXE-07E:** Preserve failure/rollback evidence; recover only with authorized idempotent paths.
- **EXE-07F:** Block unauthorized merge/release/deploy/credentials/permissions/ruleset/autonomy escalation.

Require explicit user intent, live source/repo baseline, deterministic scope, dependencies, permissions, acceptance oracle, rollback and exact authorization. Recheck head before writing. Read back actual files/commit/PR; test exact head SHA; preserve failures. Never mutate Notion status without separate authorization.
