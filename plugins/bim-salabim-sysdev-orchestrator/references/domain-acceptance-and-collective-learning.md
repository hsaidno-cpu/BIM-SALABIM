# SYSDEV Domain Acceptance & Collective Learning

## Authority/status
Derived from [Federated Domain Architecture v0.1.0](https://app.notion.com/p/43b99868397f81ffa1b3deca318ee36e), [UEI Core & Domain Acceptance Contract](https://app.notion.com/p/43999868397f81749c3fd64b202b2fed), [P0 Mapping](https://app.notion.com/p/43999868397f81108aa3ebe8150dd07f), [GOV-01 Direction](https://app.notion.com/p/43999868397f81a7a2a5d262abc2fbae) and [10 Skills / 60 Subskills Audit](https://app.notion.com/p/43999868397f814d97d6c162dac2bfd1). These are architecture/contract sources, not proof of runtime or product acceptance.

## SWE acceptance oracle families
Unit/integration/regression/property/fuzz tests; API/schema compatibility; reproducible build/package; static/dynamic security; secrets scans; dependency/license/provenance/SBOM; maintainability/reliability. Bind each result to exact artifact and environment.

## SYS acceptance oracle families
- service/interface contract conformance;
- state-machine and event invariants;
- fault injection and partial-failure handling;
- idempotency/deduplication/replay/lease/fencing;
- load/capacity/resource isolation;
- service-level measures (availability, latency, error rate, throughput) with thresholds and windows;
- backup/restore, migration, rollback/forward-recovery and disaster-recovery drills;
- logs, metrics, traces, correlation and incident diagnosis.

A unit-test pass is not proof of distributed-system correctness. A design diagram is not a deployed topology. An SLO without workload, window and threshold is not measured.

## AIE and ECO remain separate
AIE oracles cover model/dataset/prompt/retrieval/agent correctness, robustness, safety, privacy, exact model/config, latency, throughput and cost. ECO oracles cover adapter contracts, source lineage, exact Action/target/scope/revision authorization, receipt read-back and no duplicate Action Ledger.

## Product boundaries
Archi owns BIM/AEC/geometry/IFC semantics and professional oracles. Sysdev owns SWE/SYS system/software models and oracles. Shared envelopes do not collapse domain payloads.

## Evidence-bound transfer
A cross-product pattern must retain source product/domain/case, context, constraints, preconditions, exact revision/artifact, inputs/digests, intervention, outcomes, failures, limitations, rights and classification. Transfer sequence:
`OBSERVED → PRESERVED → DECONSTRUCTED → VALUE_EXTRACTED → TRANSFER_CANDIDATE → RECIPIENT_ADAPTED → RECIPIENT_TESTED → RECIPIENT_VERIFIED → AUTHORIZED_PROMOTION`.
Source-domain success is only a candidate until the recipient checks applicability and tests against its own fixtures/oracle. Failed/non-transferable results remain preserved.
