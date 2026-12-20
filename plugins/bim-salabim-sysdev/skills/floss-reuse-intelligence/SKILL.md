---
name: floss-reuse-intelligence
description: Evaluate FLOSS libraries, frameworks, databases, queues, workflow engines, infrastructure and developer tools for Sysdev reuse/adaptation with license and provenance evidence.
---

# FLOSS Reuse Intelligence — FLO-06

## Subskills
- **FLO-06A:** Discover official candidates for a defined capability/workload.
- **FLO-06B:** Verify owner/release, root/component/transitive licenses, provenance and advisories.
- **FLO-06C:** Compare API/data model/runtime/performance/resource/security/failure behavior.
- **FLO-06D:** Select REUSE_LIBRARY, ADAPTER, WORKER_SERVICE, OPTIONAL_PLUGIN, DATA_STANDARD, REFERENCE_ONLY, FORK, DEFER or REJECT.
- **FLO-06E:** Compare reuse/adapt/build lifecycle cost, risk, lock-in, maintenance and exit.
- **FLO-06F:** Prepare ADR, version pinning, migration, rollback, tests and approval gates.

Define real workload first. Check upstream, rights, maintenance, APIs, isolation and resources. Benchmark reproducibly or mark NOT_RUN. DEFER/REJECT do not mean delete: preserve source, evidence, limitations and reconsideration criteria.

## OHPI-SYSDEV domain contribution

FLO-06 supports SD-05 technology/dependency selection and provenance; SD-06 build/release tooling; SD-10 license/lifecycle/TCO comparisons; and SD-12 reusable value, compatibility shims, successor components and exit/migration paths.

Separate candidate, selected option, implemented dependency and verified suitability. Preserve deferred/rejected rationale and reconsideration criteria. Discovery or favorable license does not imply production approval.
