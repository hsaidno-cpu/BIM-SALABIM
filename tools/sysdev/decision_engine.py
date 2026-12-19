# SPDX-License-Identifier: Apache-2.0
"""Deterministic reference policy for AEDC.

This module evaluates normalized requests. It does not interpret natural
language, authenticate a GOV-01 user, consume a persistent nonce, or execute
repository operations.
"""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Any, Mapping

READ_ONLY_MODES = {"EXPLAIN", "DISCOVER", "ANALYZE", "AUDIT"}
PREPARE_MODES = {"DESIGN", "PROPOSE", "PREPARE"}
EXECUTION_MODES = {"IMPLEMENT", "FIX", "BUILD", "TEST", "VERIFY", "OPERATE"}
PRIVILEGED_OPERATIONS = {"MERGE", "RELEASE", "DEPLOY", "CREDENTIAL_CHANGE", "PERMISSION_CHANGE", "RULESET_CHANGE", "AUTONOMY_CHANGE"}
BINDING_FIELDS = ("action_id", "originating_instruction_digest", "authority", "target_repository", "operation", "base_sha", "expected_head_sha", "scope_digest", "ci_evidence_digest", "expires_at", "nonce", "nonce_state")
EXPECTED_FIELDS = ("action_id", "originating_instruction_digest", "authority", "target_repository", "operation", "base_sha", "expected_head_sha", "scope_digest", "ci_evidence_digest")


def _result(decision: str, reason_code: str, *, human_decision_required: bool = False, can_continue_safe_work: bool = False, detail: str = "", action_id: str | None = None) -> dict[str, Any]:
    return {"decision": decision, "reason_code": reason_code, "human_decision_required": human_decision_required, "can_continue_safe_work": can_continue_safe_work, "detail": detail, "action_id": action_id}


def _parse_timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return None
    return parsed.astimezone(timezone.utc)


def _binding_problem(binding: Any, expected: Any, evaluated_at: str) -> str | None:
    if not isinstance(binding, Mapping) or not isinstance(expected, Mapping):
        return "AUTHORIZATION_BINDING_MISSING"
    for field in BINDING_FIELDS:
        if not isinstance(binding.get(field), str) or not binding[field].strip():
            return f"AUTHORIZATION_BINDING_FIELD_MISSING:{field}"
    for field in EXPECTED_FIELDS:
        if not isinstance(expected.get(field), str) or not expected[field].strip():
            return f"EXPECTED_BINDING_FIELD_MISSING:{field}"
        if binding.get(field) != expected.get(field):
            return f"AUTHORIZATION_BINDING_MISMATCH:{field}"
    if binding.get("authority") != "GOV-01":
        return "AUTHORIZATION_AUTHORITY_MISMATCH"
    if binding.get("nonce_state") != "UNUSED":
        return "AUTHORIZATION_NONCE_NOT_UNUSED"
    expiry, now = _parse_timestamp(binding.get("expires_at")), _parse_timestamp(evaluated_at)
    if expiry is None or now is None:
        return "AUTHORIZATION_TIMESTAMP_INVALID"
    if expiry <= now:
        return "AUTHORIZATION_EXPIRED"
    return None


def evaluate_decision(request: Mapping[str, Any]) -> dict[str, Any]:
    """Return the least-powerful decision permitted by normalized context.

    Missing or ambiguous context fails closed. Resolve facts from authoritative
    sources rather than inventing defaults.
    """
    if not isinstance(request, Mapping):
        return _result("HOLD", "REQUEST_NOT_OBJECT", detail="A normalized decision request is required.")
    mode, operation = request.get("task_mode"), request.get("operation")
    if not isinstance(mode, str) or not mode.strip():
        return _result("HOLD", "TASK_MODE_UNRESOLVED", detail="Resolve the instruction task mode.")
    if not isinstance(operation, str) or not operation.strip():
        return _result("HOLD", "OPERATION_UNRESOLVED", detail="Resolve the exact requested operation.")
    mode, operation = mode.upper(), operation.upper()

    if mode in READ_ONLY_MODES:
        return _result("READ_ONLY", "INSTRUCTION_IS_READ_ONLY", can_continue_safe_work=True, detail="Analyze/discover/audit instructions do not authorize source mutation.")
    if mode in PREPARE_MODES:
        return _result("PREPARE_ONLY", "INSTRUCTION_REQUESTS_PREPARATION", can_continue_safe_work=True, detail="Prepare plans/contracts/candidates; do not infer write permission.")
    if mode not in EXECUTION_MODES and mode not in PRIVILEGED_OPERATIONS:
        return _result("HOLD", "UNSUPPORTED_TASK_MODE", detail=f"Unsupported task mode: {mode}")

    target = request.get("target_repository")
    if request.get("target_resolved") is not True or not isinstance(target, str) or not target.strip():
        return _result("HOLD", "TARGET_UNRESOLVED", detail="Resolve the exact repository/target before execution.")
    if request.get("scope_resolved") is not True:
        return _result("HOLD", "SCOPE_UNRESOLVED", detail="Resolve allowed/excluded operations and paths.")
    if request.get("within_instruction_scope") is not True:
        return _result("ESCALATE", "SCOPE_EXPANSION_REQUIRED", human_decision_required=True, can_continue_safe_work=True, detail="The requested action extends beyond the originating instruction.")
    if request.get("material_branch") is True:
        return _result("ESCALATE", "MATERIAL_CONSEQUENCE_BRANCH", human_decision_required=True, can_continue_safe_work=True, detail="Present viable alternatives, consequences, reversibility, evidence, and recommendation.")

    explicitly_included = request.get("operation_explicitly_included") is True
    if (operation in PRIVILEGED_OPERATIONS or mode in PRIVILEGED_OPERATIONS) and not explicitly_included:
        return _result("ESCALATE", "PRIVILEGED_OPERATION_NOT_INCLUDED", human_decision_required=True, can_continue_safe_work=True, detail="Privileged operations need explicit or conditional inclusion in the GOV-01 instruction.")
    if request.get("irreversible") is True and not explicitly_included:
        return _result("ESCALATE", "IRREVERSIBLE_OPERATION_NOT_INCLUDED", human_decision_required=True, can_continue_safe_work=True, detail="A potentially irreversible operation is not expressly included in the instruction.")
    if request.get("preconditions_passed") is not True:
        return _result("HOLD", "PRECONDITIONS_NOT_MET", can_continue_safe_work=True, detail="Resolve failed/missing preconditions; continue independent safe tasks.")

    gate = request.get("conditional_gate", {})
    if not isinstance(gate, Mapping):
        return _result("HOLD", "CONDITIONAL_GATE_INVALID", detail="Conditional gate must be an object.")
    if gate.get("required") is True and gate.get("passed") is not True:
        return _result("HOLD", "CONDITIONAL_GATE_NOT_PASSED", can_continue_safe_work=True, detail="Wait for named gate evidence; no repeated approval is needed.")
    if gate.get("required") not in (True, False):
        return _result("HOLD", "CONDITIONAL_GATE_UNRESOLVED", detail="Resolve whether a conditional gate applies.")

    evaluated_at = request.get("evaluated_at")
    if not isinstance(evaluated_at, str):
        return _result("HOLD", "EVALUATION_TIME_MISSING", detail="Supply the evidence-capture timestamp.")
    binding_error = _binding_problem(request.get("authorization_binding"), request.get("expected_binding"), evaluated_at)
    if binding_error:
        return _result("HOLD", binding_error, can_continue_safe_work=True, detail="Re-resolve instruction-bound authorization and exact revision/scope binding.")
    binding = request["authorization_binding"]
    return _result("EXECUTE_WITHIN_SCOPE", "IBA_VALID_AND_SCOPE_MATCHED", can_continue_safe_work=True, detail="Proceed with bounded work; do not request approval again for routine in-scope subtasks.", action_id=binding["action_id"])
