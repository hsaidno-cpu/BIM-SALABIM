# SYSDEV Typed Engineering Contracts v0.1.0

**Status:** Candidate bundle; independent technical review and gate acceptance pending.
**Canonical package:** \`bim-salabim-sysdev@0.2.0\`

KM-04 contains nine machine-readable envelopes, positive/negative fixtures, source-of-truth ownership mapping and a 12-domain acceptance-oracle mapping.

| Contract | Responsibility |
|---|---|
| Intent | Instruction, objective, scope, stage and acceptance intent |
| Source | Authority, revision, access, completeness and digest |
| Requirement | Atomic source-linked requirement and domain oracle |
| Work Package | Bounded task, dependency, permission and recovery |
| Decision | Alternatives, rationale and authority boundary |
| Authorization Reference | Exact GOV-01 decision binding, never a credential |
| Execution Receipt | Attempt, exact revision, outcome and read-back |
| Evidence | Oracle, fixture, environment, digest and reviewer independence |
| Lifecycle State | Four independent status axes |

Run from repository root:

\`\`\`bash
python3 -m pip install -r tools/sysdev/requirements-contracts.txt
python3 tools/sysdev/validate_contracts.py
python3 -m unittest discover -s tests/sysdev -p "test_*.py" -v
\`\`\`

The read-only slice command is \`python3 -B tools/sysdev/readonly_vertical_slice.py --repo .\`; optional report output must be outside the target repository. It does not install dependencies, run builds/tests against the target, mutate refs or write target files.

These contracts do not prove host-native plugin invocation, an operational HSO Action Ledger connection, sandbox capability, production deployment or independent acceptance.

## External provider capability profiles (separate from the nine SYSDEV envelopes)

External provider capability profiles are adapter configuration descriptors, not new SYSDEV execution envelopes. The canonical nine-envelope contract index remains unchanged. The first candidate profile is:

- Schema: \`external-provider-capability.schema.json\`
- Example: \`provider-profiles/composio-github-readonly.profile.json\`
- Tests: \`tests/sysdev/test_external_provider_capability.py\`

The profile records a provider-neutral operation contract and a versioned provider-tool binding. It contains a connection reference only; it must not contain credentials. HSO/HACP owns authorization, the Action Ledger, idempotency, retries, read-back, verification and capability registration. The profile is deliberately \`CANDIDATE_NOT_REGISTERED\`.
