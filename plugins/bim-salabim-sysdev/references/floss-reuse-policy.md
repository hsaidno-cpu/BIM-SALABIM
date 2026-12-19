# FLOSS Reuse & Adoption Policy

**Source status:** derived from BIM-SALABIM FLOSS Repository Reuse & Integration Program v0.4 draft; not an adoption decision.

Reuse verified capability, own integration contracts and build only genuine gaps.

## Integration modes
REUSE_LIBRARY, ADAPTER, WORKER_SERVICE, OPTIONAL_PLUGIN, DATA_STANDARD, REFERENCE_ONLY, FORK, DEFER and REJECT.

## Evaluation
1. Define capability and workload: inputs/outputs, throughput, latency, availability, data boundary, hardware/resource budget and failure cost.
2. Verify official upstream/owner/release/docs/support.
3. Review root, component/package and transitive license and redistribution rights.
4. Inspect maintenance, advisories, API/data model, runtime/network coupling, isolation and resources.
5. Benchmark only reproducibly; otherwise mark NOT_RUN.
6. Compare reuse/adapt/build on fit, license, security, lifecycle cost, maintenance, performance, lock-in, portability and rollback.
7. Choose least coupling; prepare ADR, pinned version, adapter contract, migration, rollback, tests and approval.

DEFER/REJECT are adoption-path outcomes, not deletion. Preserve candidate identity, evidence, limitations, alternatives and reconsideration conditions.
