# Collective Intelligence Contracts and Validator

This package provides a deterministic, read-only consumer for the engineering-experience
and cross-domain-transfer contracts.

## Validator boundary

The validator checks schema validity, source-record identity and revision linkage,
source/recipient domain separation, declared transferability, declared evidence state,
rights metadata, recipient ownership/fixture declarations and lifecycle-specific
record requirements.

It does not calculate raw artifact digests, authenticate a reviewer, resolve GOV-01
approval, consume an HSO nonce, execute product hosts, verify recipient behavior or
promote lifecycle state. A PASS means only that the supplied transfer record satisfies
the declared metadata rules.

## Reciprocal repository-level recipient-domain pilots

The reciprocal tests are in
`tests/collective_intelligence/test_recipient_domain_pilots.py`.

| Direction | Source evidence | Recipient-owned oracle |
|---|---|---|
| ARCHI → SYSDEV | ARCHI Native BIM Project Model schema and semantic sample | SYSDEV ExecutionReceipt schema, authorization-binding logic and KM-04 tests |
| SYSDEV → ARCHI | SYSDEV ExecutionReceipt, AuthorizationReference and Evidence contracts | ARCHI Native BIM Project Model schema and BIM semantic tests |

Both transfer records deliberately remain `CROSS_DOMAIN_TESTING` with validation
result `PENDING`. The tests run the repository-owned receiving contracts and
negative cases, but the available BIM project and SYSDEV authorization fixtures are
sample/synthetic data. They are not actual customer projects, GOV-01 approvals,
consumed HSO nonces, real migration/write operations, product-host invocations,
geometry-kernel runs, IFC round trips or operational acceptance evidence.

The receiving product owns its own correctness:
- SYSDEV SWE/SYS tests do not certify BIM geometry, units, spatial topology or AEC meaning.
- ARCHI BIM semantic tests do not certify software receipt execution, authorization or runtime behavior.

## Run locally

```bash
python -m pip install -r tools/project_planning/requirements-test.txt
python -m unittest discover -s tests/collective_intelligence -p 'test_*.py' -v
python -m unittest discover -s tests/sysdev -p 'test_km04_contracts.py' -v
python -m unittest discover -s tests/bim_domain -p 'test_*.py' -v
python tools/collective_intelligence/transfer_validator.py \
  --experience tests/collective_intelligence/fixtures/engineering-experience.archi.pilot.json \
  --transfer tests/collective_intelligence/fixtures/cross-domain-transfer.archi-to-sysdev.pilot.json
python tools/collective_intelligence/transfer_validator.py \
  --experience tests/collective_intelligence/fixtures/engineering-experience.sysdev.pilot.json \
  --transfer tests/collective_intelligence/fixtures/cross-domain-transfer.sysdev-to-archi.pilot.json
```

## Lifecycle boundary

`TRANSFER_PROPOSED` is a proposal only. `CROSS_DOMAIN_TESTING` records a recipient
test phase; it does not mean the transferred capability has been verified.
`CROSS_DOMAIN_VERIFIED` requires checked recipient test-report evidence and an
independently reviewed evidence package. `SHARED_STANDARD` additionally requires
independently verified review evidence, a documented rationale and an identified
decision owner. The validator never promotes a record; only the authorized domain
owner may change its lifecycle state.
