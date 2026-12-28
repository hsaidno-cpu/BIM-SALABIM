# Collective Intelligence Contracts and Validator

This package provides the first executable consumer for the engineering-experience
and cross-domain-transfer contracts.

## Implemented vertical slice

The validator binds a proposed transfer to its source experience and checks:

- the source and recipient domain are different;
- the transfer references the exact source experience, product, domain and revision;
- the source pattern is classified as a transfer candidate for the recipient domain;
- at least one source evidence item is checked;
- rights permit transfer before testing or promotion;
- recipient owner and fixtures exist before a transfer advances beyond proposal;
- verified transfers contain checked recipient test-report evidence;
- a shared standard additionally has independently verified review evidence,
  a documented rationale and an identified decision owner.

The validator is deterministic and read-only. It does not promote a record, write a
registry, create an Action Ledger, authorize code execution, verify a human's identity,
recalculate raw artifact digests, or replace an independent recipient-domain review.
A PASS means these record-level contract rules passed, not that the transferred
capability or the product itself has been accepted.

## Run locally

From the repository root:

```bash
python -m pip install -r tools/project_planning/requirements-test.txt
python -m unittest discover -s tests/collective_intelligence -p 'test_*.py' -v
python tools/collective_intelligence/transfer_validator.py \
  --experience tests/collective_intelligence/fixtures/engineering-experience.archi.json \
  --transfer tests/collective_intelligence/fixtures/cross-domain-transfer.archi-to-sysdev.proposed.json
```

The fixture demonstrates an ARCHI (AEC) to SYSDEV (SWE) proposal only. Synthetic
recipient fixtures and evidence used by negative/positive tests are not real project
acceptance records.

## Lifecycle boundary

`TRANSFER_PROPOSED` may be recorded without claiming recipient validation.
`CROSS_DOMAIN_TESTING` requires declared recipient ownership and fixtures.
`CROSS_DOMAIN_VERIFIED` requires passing recipient test-report evidence.
`SHARED_STANDARD` additionally requires independent review evidence and an
identified decision owner. The tool validates supplied states; a separate authorized
human or domain owner remains responsible for changing them.
