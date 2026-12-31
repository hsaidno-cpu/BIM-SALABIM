# SPDX-License-Identifier: Apache-2.0
"""Evidence-linked failure classification and root-cause hypothesis handling."""
from __future__ import annotations
import re
from typing import Any, Mapping
from .canonical import object_digest
from .contracts import validate_contract
from .evidence import build_evidence_envelope, redact_secrets

_RULES = [
    ("BASELINE_DRIFT", re.compile(r"baseline.{0,40}(?:drift|mismatch)|(?:drift|mismatch).{0,40}baseline", re.I), "SOURCE_RECONCILIATION", "PERSISTENT", "RECOVERABLE", "HIGH"),
    ("MISSING_CONFIGURATION", re.compile(r"missing (?:required )?(?:secret|variable|configuration|config|environment)|not configured|empty (?:secret|variable)|required .* (?:not set|missing)", re.I), "CONFIGURATION", "PERSISTENT", "RECOVERABLE", "HIGH"),
    ("RATE_LIMITED", re.compile(r"rate.?limit|too many requests|http 429", re.I), "ENVIRONMENT", "TRANSIENT", "RECOVERABLE", "MEDIUM"),
    ("CONTRACT_MISMATCH", re.compile(r"keyerror|unexpected field|missing field|expected .* but (?:got|found)|schema mismatch|contract mismatch", re.I), "TEST_CONTRACT", "PERSISTENT", "RECOVERABLE", "HIGH"),
    ("MERGE_DIVERGENCE", re.compile(r"merge base|behind.{0,20}main|diverg|non.fast.forward", re.I), "REPOSITORY", "PERSISTENT", "RECOVERABLE", "MEDIUM"),
    ("PARTIAL_MIGRATION", re.compile(r"partial migration|partially migrated|incomplete migration|migration interrupted", re.I), "MIGRATION", "PERSISTENT", "UNKNOWN", "CRITICAL"),
    ("DEPENDENCY_UNAVAILABLE", re.compile(r"dependency.{0,30}(?:missing|unavailable|incompatible)|module not found|package not found", re.I), "DEPENDENCY", "PERSISTENT", "RECOVERABLE", "HIGH"),
    ("ACCESS_DENIED", re.compile(r"permission denied|access denied|forbidden|http 403", re.I), "ACCESS", "PERSISTENT", "RECOVERABLE", "HIGH"),
]


def _observed_state(event: Mapping[str, Any]) -> str:
    supplied = event.get("observed_state")
    if supplied in {"PASS", "FAIL", "BLOCKED", "NOT_RUN", "UNKNOWN"}:
        return str(supplied)
    status = str(event.get("status", "FAIL")).upper()
    return {"SUCCESS": "PASS", "PASSED": "PASS", "PASS": "PASS", "BLOCKED": "BLOCKED", "SKIPPED": "NOT_RUN", "NOT_RUN": "NOT_RUN"}.get(status, "FAIL")


def _remediation(mode: str) -> list[str]:
    return {
        "MISSING_CONFIGURATION": ["Verify presence through the authorized owner; do not read or log the secret value."],
        "RATE_LIMITED": ["Inspect rate-limit metadata; bounded retry belongs to a separately authorized HSO workflow."],
        "CONTRACT_MISMATCH": ["Compare producer and consumer contracts at exact source revisions before deciding which side is canonical."],
        "MERGE_DIVERGENCE": ["Inspect base/head/merge-base and intervening changes; rerun affected validation on final exact head."],
        "BASELINE_DRIFT": ["Preserve historical baseline and generate row-level path/blob crosswalk before proposing a new baseline."],
        "PARTIAL_MIGRATION": ["Reconcile target state and receipts before retry; never blindly replay or restore a snapshot."],
        "DEPENDENCY_UNAVAILABLE": ["Inspect declared/resolved versions and license/access constraints."],
        "ACCESS_DENIED": ["Request owner-authorized least-privilege access; do not bypass access controls."],
    }.get(mode, ["Collect authoritative evidence before recommending a corrective change."])


def _verification(mode: str) -> list[str]:
    return {
        "MISSING_CONFIGURATION": ["Verify metadata-only key presence, then authorized end-to-end read-back."],
        "RATE_LIMITED": ["Test bounded backoff with idempotency and provider evidence."],
        "CONTRACT_MISMATCH": ["Add producer/consumer positive and negative contract fixtures on exact SHA."],
        "MERGE_DIVERGENCE": ["Run exact-head CI and inspect merge-base diff."],
        "BASELINE_DRIFT": ["Verify per-path/per-blob deltas and preserve both historical snapshots."],
        "PARTIAL_MIGRATION": ["Independently read back target and reconcile partial effects before recovery."],
    }.get(mode, ["Define a discriminating test with observable expected result and exact source binding."])


def classify_event(event: Mapping[str, Any]) -> dict[str, Any]:
    """Classify observed evidence; pattern matching never confirms root cause."""
    safe = redact_secrets(dict(event))
    text = " ".join(str(safe.get(key, "")) for key in ("message", "error", "step", "job", "failure_text"))
    match = next((row for row in _RULES if row[1].search(text)), None)
    if match:
        mode, domain, persistence, recoverability, severity = match[0], match[2], match[3], match[4], match[5]
    else:
        mode, domain, persistence, recoverability, severity = "UNCLASSIFIED", "UNKNOWN", "UNKNOWN", "UNKNOWN", "INFO"
    refs = sorted(set(str(item) for item in safe.get("evidence_refs", []) if isinstance(item, str) and item))
    hypotheses = []
    root_status = "NOT_INVESTIGATED"
    if match and refs:
        hypotheses = [{"hypothesis_id": "MAR-HYP-" + object_digest({"event": safe, "refs": refs}).split(":", 1)[1][:16],
                       "description": f"Observed evidence matches {mode}; causal confirmation remains required.",
                       "evidence_refs": refs, "contradicting_evidence_refs": [], "confidence": None,
                       "confidence_method": None, "status": "HYPOTHESIS"}]
        root_status = "HYPOTHESIS"
    finding = {
        "schema_version": "0.1.0", "failure_id": "MAR-FND-" + object_digest(safe).split(":", 1)[1][:20],
        "domain": domain, "failure_mode": mode, "observed_state": _observed_state(safe), "severity": severity,
        "persistence": persistence, "recoverability": recoverability,
        "affected_targets": sorted(set(str(item) for item in safe.get("affected_targets", []) if isinstance(item, str))),
        "evidence_refs": refs, "causal_hypotheses": hypotheses, "root_cause_status": root_status,
        "confidence": None, "confidence_method": None, "recommended_remediation": _remediation(mode),
        "required_verification": _verification(mode),
        "limitations": [] if refs else ["No evidence_refs supplied; no causal hypothesis emitted."],
    }
    validate_contract("failure_finding", finding)
    finding["evidence"] = build_evidence_envelope(analysis_type="FAILURE_DIAGNOSIS", input_refs=refs,
        result_payload={key: value for key, value in finding.items() if key != "evidence"}, execution_mode="READ_ONLY",
        limitations=finding["limitations"])
    return finding


def confirm_root_cause(finding: Mapping[str, Any], confirmation: Mapping[str, Any]) -> dict[str, Any]:
    """Confirm only with causal mechanism, deterministic reproduction, alternatives review, and evidence."""
    required = ("causal_mechanism", "deterministic_reproduction", "alternative_hypotheses_reviewed", "confirmation_evidence_refs")
    missing = [key for key in required if key not in confirmation]
    if missing:
        raise ValueError("root-cause confirmation missing: " + ", ".join(missing))
    refs = confirmation.get("confirmation_evidence_refs")
    if not isinstance(refs, list) or not refs or not all(isinstance(x, str) and x for x in refs):
        raise ValueError("root-cause confirmation requires evidence references")
    if confirmation.get("deterministic_reproduction") is not True or confirmation.get("alternative_hypotheses_reviewed") is not True:
        raise ValueError("confirmation requires deterministic reproduction and alternative-hypothesis review")
    if not isinstance(confirmation.get("causal_mechanism"), str) or not confirmation["causal_mechanism"].strip():
        raise ValueError("causal mechanism must be described")
    result = dict(finding)
    result.pop("evidence", None)
    result["root_cause_status"] = "CONFIRMED"
    confirmation_refs = sorted(set(refs))
    hypotheses = []
    for hypothesis in result.get("causal_hypotheses", []):
        item = dict(hypothesis)
        item["status"] = "CONFIRMED"
        item["evidence_refs"] = sorted(set(item.get("evidence_refs", [])) | set(confirmation_refs))
        hypotheses.append(item)
    result["causal_hypotheses"] = hypotheses
    result["root_cause_confirmation"] = {"causal_mechanism": confirmation["causal_mechanism"],
        "deterministic_reproduction": True, "alternative_hypotheses_reviewed": True, "evidence_refs": sorted(set(refs))}
    result["evidence"] = build_evidence_envelope(analysis_type="ROOT_CAUSE_CONFIRMATION",
        input_refs=sorted(set(result.get("evidence_refs", []) + refs)), result_payload=result,
        execution_mode="READ_ONLY", limitations=["Root-cause confirmation is an evidence-linked diagnostic finding, not HSO Action verification."])
    validate_contract("failure_finding", result)
    return result
