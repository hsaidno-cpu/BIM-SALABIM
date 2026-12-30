# Composio ↔ SYSDEV Integration Contract

**Document ID:** BSB-SYSDEV-COMP-001
**Version:** 0.1.0
**Status:** CANDIDATE / NOT RUNTIME-ACCEPTED
**Repository baseline:** \`hsaidno-cpu/BIM-SALABIM\`
**Inspected main SHA:** \`56d60724bc06247ebca7bf4fbab536feeada8008100c9c26ec17db80e6520a69\`

## 1. Purpose

Define how BIM-SALABIM SYSDEV consumes an HSO-governed external provider capability without acquiring provider credentials, creating a second orchestrator, or bypassing HSO/HACP.

Composio is one connector implementation behind the provider-neutral operation contract. SYSDEV sees a typed capability profile, stable operation IDs, exact source identity, a normalized execution receipt and verification evidence. It does not see raw Composio tokens or use Composio as its own executor.

## 2. Authority boundary

| Concern | Owner |
|---|---|
| Master orchestration, Action identity, policy and canonical Action Ledger | HSO/HACP |
| Human approval and consequential-operation authorization | GOV-01 |
| Composio connection and provider-tool dispatch | HSO Composio adapter |
| GitHub repository, commit, PR and CI record truth | GitHub |
| SYSDEV repository intelligence, requirement/workpackage analysis and engineering-specific oracles | BIM-SALABIM SYSDEV |
| Execution receipt normalization and independent verification | HSO/HACP; SYSDEV consumes the typed result |
| Capability eligibility and registration | HSO Capability Registry |

No SYSDEV local event store, outbox, inbox, or provider execution table may be represented as the canonical Action Ledger. A local transport receipt store is allowed only where separately designed, bounded and reconciled to HSO Action identity.

## 3. Integration topology

\`SYSDEV source/requirement context → HSO Action request → HSO policy + authorization → HSO Action Ledger → provider-neutral adapter → Composio toolkit binding → GitHub\`

The return path is:

\`GitHub observation → Composio adapter normalization → HACP execution receipt → HSO independent target read-back → HSO verification decision → SYSDEV execution-receipt/evidence consumer\`

SYSDEV does not call Composio directly. It cannot choose arbitrary tool slugs or connection aliases. HSO resolves the profile and provider binding from its own accepted capability configuration.

## 4. Existing SYSDEV contracts reused

The integration reuses the current SYSDEV schemas:

- \`tools/sysdev/contracts/authorization-reference.schema.json\` v0.2.0;
- \`tools/sysdev/contracts/execution-receipt.schema.json\` v0.2.0;
- \`tools/sysdev/contracts/evidence.schema.json\` v0.1.0;
- the existing HSO HACP execution-receipt schema;
- the existing Notion↔GitHub source-authority and synchronization policy.

The nine canonical SYSDEV envelope definitions and their contract index remain unchanged. The new external-provider capability profile is a separate adapter configuration descriptor, not a tenth SYSDEV execution envelope.

## 5. First profile: GitHub read-only

The example profile is \`tools/sysdev/contracts/provider-profiles/composio-github-readonly.profile.json\`. It binds these semantic operations:

| SYSDEV-facing operation | Composio tool |
|---|---|
| \`repository.metadata.read\` | \`GITHUB_GET_A_REPOSITORY\` |
| \`repository.commit.read\` | \`GITHUB_GET_A_COMMIT\` |
| \`repository.tree.read\` | \`GITHUB_GET_A_TREE\` |
| \`repository.content.read\` | \`GITHUB_GET_REPOSITORY_CONTENT\` |
| \`repository.branches.read\` | \`GITHUB_LIST_BRANCHES\` |
| \`pull_request.list\` | \`GITHUB_LIST_PULL_REQUESTS\` |
| \`pull_request.read\` | \`GITHUB_GET_A_PULL_REQUEST\` |
| \`ci.check_runs.read\` | \`GITHUB_LIST_CHECK_RUNS_FOR_A_REF\` |

The profile allowlists only read operations. Write, branch mutation, PR merge, release, deployment, permission, ruleset, secret and autonomy operations are denied. Unknown operation IDs fail closed.

Repository owner/repository allowlists are explicit. Content retrieval and CI checks must bind to an immutable commit SHA. A branch name can locate a revision but is not itself evidence of which bytes were inspected.

## 6. Authentication and connection references

The profile carries only a logical HSO connection reference (for example, \`hso.connection.github.readonly\`). The reference is resolved by the HSO authentication boundary. It is not a token, secret, OAuth response, or proof of authorization.

Credentials must not appear in:
- SYSDEV task/requirement/workpackage payloads;
- provider capability profiles committed to Git;
- HACP envelopes or receipts;
- SYSDEV evidence records, logs or Notion documentation.

A user-connected Composio account does not constitute a GOV-01 approval. Provider OAuth scopes and HSO PolicyDecision are independent gates.

## 7. Idempotency, retries and error handling

- HSO Action Ledger owns Action-level idempotency and correlation.
- HSO/HACP is the single retry owner.
- The adapter must reconcile before any retry when a request may have reached the provider.
- A repeated key with a different argument digest is a conflict.
- Ambiguous execution is \`OUTCOME_UNKNOWN\` and is quarantined; blind resubmission is forbidden.
- Provider rate limits and transient errors are normalized but do not authorize retry by themselves.
- Per-Action provider-call and duration budgets are mandatory. Exact Composio plan cost/quotas remain unverified and must be established before production activation.

## 8. Evidence contract

The Composio tool response is an observation, not proof of verification. The adapter must preserve provider-native identifiers and operation context and emit an HACP-compatible receipt. HSO then performs independent target read-back and checks:

1. repository owner/name and requested resource identity;
2. exact commit SHA and content/tree digest where applicable;
3. PR head/base and PR identity where applicable;
4. CI check-run head SHA, run identity and conclusion;
5. evidence URI, digest and source revision;
6. policy, scope and Action binding.

Only HSO Verification Engine can set the canonical verified state. SYSDEV stores/consumes the normalized receipt and evidence in its existing typed contracts; it does not promote an HSO execution result into VERIFIED on its own.

## 9. Relationship to the current SYSDEV read-only vertical slice

\`tools/sysdev/readonly_vertical_slice.py\` is a local Git repository inspection tool that intentionally invokes a small set of read-only Git commands and reports host invocation as \`NOT_VERIFIED\`. It remains unchanged.

The Composio integration is a separate HSO-mediated source acquisition path. It may provide a source snapshot or immutable evidence references to a later SYSDEV analysis. It does not replace local Git structural inspection, mutate a target repository, run arbitrary code, or imply that the SYSDEV package has a deployed runtime.

## 10. Verification and maturity

The profile schema and negative tests validate the declared boundary. They do not prove:
- an HSO-deployed Composio runtime adapter;
- HACP Action Ledger dispatch or distributed idempotency;
- a host-invoked Composio connector from SYSDEV;
- live Notion/Slack synchronization;
- production credential isolation;
- provider pricing/quotas;
- Capability Registry acceptance.

Current disposition:
- profile: \`CANDIDATE_NOT_REGISTERED\`;
- runtime invocation: \`NOT_RUN\`;
- host verification: \`NOT_RUN\`;
- registry registration: \`NOT_REGISTERED\`.

WP-06 must prove negative, replay, permission, schema drift, timeout, retry, rate-limit, read-back, security and cost/resource behavior. WP-07 is blocked until those proofs and the GOV-01 review/acceptance record exist.
