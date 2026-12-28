---
name: architecture-reconciliation
description: Use when comparing software/system architectures, identifying incompatible boundaries, duplicate capabilities, ownership conflicts, coupling, event/data flows, or preparing compatibility reports and ADRs.
---

# Architecture Reconciliation

## Procedure
1. Identify each system, repository, owner, purpose, runtime/data boundary, and source revision.
2. Build context maps from evidence; label observed, documented, proposed, inferred, and unknown elements.
3. Compare responsibility, data ownership, control flow, trust boundaries, failure behavior, lifecycle, and operational assumptions.
4. Identify duplicate capability claims; distinguish legitimate local implementation from duplicate canonical/global ownership.
5. Produce a capability ownership matrix: stable identity, canonical owner, consumers, interface, source, status, overlap, and disposition.
6. Preserve intentional federated ownership; do not force a unified design.
7. Evaluate alternatives with consequences, reversibility, migration cost, failure modes, and testability.
8. Select routine reversible choices within scope. Escalate materially different architecture branches.
9. Produce an Architecture Compatibility Report with traceable findings, evidence, unresolved questions, decisions, and recommendations.

## Output
System context maps, responsibility matrix, dependency graph, capability ownership matrix, incompatibility register, alternatives/ADR package, target architecture proposal, acceptance criteria.

## Stop conditions
Stop affected decisions when canonical ownership is disputed, source evidence conflicts, a choice changes governance/control-plane ownership, or alternatives have materially different irreversible consequences.


## Executable structural assessment companion

When a bounded, typed architecture graph is available, run the SYSDEV reference
assessor from the repository root:

```bash
python3 -m pip install -r tools/sysdev/requirements-contracts.txt
python3 tools/sysdev/architecture_intelligence.py --model path/to/architecture-model.json
```

The input must follow
`docs/contracts/architecture-intelligence/architecture-model.schema.json`.
The report checks declared node/edge integrity, canonical capability ownership,
domain acceptance-oracle coverage, external interface contracts, dependency
cycles, and bounded downstream impact. It reports a complexity vector rather
than an uncalibrated aggregate score.

This companion assesses declared structure only. It does not discover the
architecture automatically, validate AEC/BIM semantics, certify software
behavior, apply transformations, or replace domain acceptance. Synthetic
fixtures are test inputs, never production evidence.
