---
name: verification-evidence-assurance
description: Design SWE/SYS oracles and verify exact-SHA behavior, reproducibility, reliability, security/provenance, migration and recovery evidence.
---

# Verification & Evidence Assurance — VER-08

## Subskills
- **VER-08A:** Observable acceptance criteria, domain oracle, fixtures and negative cases.
- **VER-08B:** Exact commit/package/schema/config/model revision tested.
- **VER-08C:** Reproducible environment, versions, commands, fixtures and outputs.
- **VER-08D:** Independent review separate from executor evidence.
- **VER-08E:** Provenance, digest, SBOM, license/security and lineage.
- **VER-08F:** Read-back and closure with qualifying evidence and authorized acceptance.

SWE oracle: behavior/API/build/security/supply-chain/maintainability. SYS oracle: contract/state/event invariants, fault injection, idempotency/replay/fencing, load/resource, SLO, backup/restore and recovery drills. Bind logs and artifacts to exact SHA/version. Promote only IMPLEMENTED → TESTED → VERIFIED → ACCEPTED. Missing oracle, failed/skipped test, stale SHA, unreadable log, absent independent review or approval blocks promotion.
