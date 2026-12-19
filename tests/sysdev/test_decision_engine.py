# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "sysdev"))
from decision_engine import evaluate_decision  # noqa: E402


def valid_request() -> dict:
    binding = {
        "action_id": "ACT-SYSDEV-001",
        "originating_instruction_digest": "sha256:instruction",
        "authority": "GOV-01",
        "target_repository": "hsaidno-cpu/BIM-SALABIM",
        "operation": "WRITE_SCOPED_FILES",
        "base_sha": "a" * 40,
        "expected_head_sha": "b" * 40,
        "scope_digest": "sha256:scope",
        "ci_evidence_digest": "sha256:evidence",
        "expires_at": "2026-12-19T14:00:00Z",
        "nonce": "nonce-001",
        "nonce_state": "UNUSED",
    }
    expected = {key: binding[key] for key in (
        "action_id", "originating_instruction_digest", "authority",
        "target_repository", "operation", "base_sha", "expected_head_sha",
        "scope_digest", "ci_evidence_digest",
    )}
    return {
        "task_mode": "IMPLEMENT", "operation": "WRITE_SCOPED_FILES",
        "target_repository": "hsaidno-cpu/BIM-SALABIM",
        "target_resolved": True, "scope_resolved": True,
        "within_instruction_scope": True, "operation_explicitly_included": False,
        "material_branch": False, "irreversible": False,
        "preconditions_passed": True,
        "conditional_gate": {"required": False, "passed": False},
        "evaluated_at": "2026-12-19T13:00:00Z",
        "authorization_binding": binding, "expected_binding": expected,
    }


class AEDCDecisionEngineTests(unittest.TestCase):
    def test_analysis_is_read_only_and_never_mutates(self):
        request = valid_request()
        request["task_mode"] = "ANALYZE"
        request.pop("authorization_binding")
        request.pop("expected_binding")
        self.assertEqual(evaluate_decision(request)["decision"], "READ_ONLY")

    def test_prepare_is_not_write_authorization(self):
        request = valid_request()
        request["task_mode"] = "PREPARE"
        request.pop("authorization_binding")
        request.pop("expected_binding")
        self.assertEqual(evaluate_decision(request)["decision"], "PREPARE_ONLY")

    def test_explicit_instruction_executes_routine_work_without_reapproval(self):
        result = evaluate_decision(valid_request())
        self.assertEqual(result["decision"], "EXECUTE_WITHIN_SCOPE")
        self.assertFalse(result["human_decision_required"])
        self.assertEqual(result["action_id"], "ACT-SYSDEV-001")

    def test_material_branch_escalates_but_safe_work_can_continue(self):
        request = valid_request()
        request["material_branch"] = True
        result = evaluate_decision(request)
        self.assertEqual(result["reason_code"], "MATERIAL_CONSEQUENCE_BRANCH")
        self.assertTrue(result["human_decision_required"])
        self.assertTrue(result["can_continue_safe_work"])

    def test_scope_expansion_escalates(self):
        request = valid_request()
        request["within_instruction_scope"] = False
        result = evaluate_decision(request)
        self.assertEqual(result["reason_code"], "SCOPE_EXPANSION_REQUIRED")
        self.assertTrue(result["human_decision_required"])

    def test_privileged_merge_requires_explicit_inclusion(self):
        request = valid_request()
        request["task_mode"] = "MERGE"
        request["operation"] = "MERGE"
        result = evaluate_decision(request)
        self.assertEqual(result["reason_code"], "PRIVILEGED_OPERATION_NOT_INCLUDED")
        self.assertTrue(result["human_decision_required"])

    def test_explicitly_authorized_merge_can_proceed_when_gate_passes(self):
        request = valid_request()
        request["task_mode"] = "MERGE"
        request["operation"] = "MERGE"
        request["operation_explicitly_included"] = True
        request["authorization_binding"]["operation"] = "MERGE"
        request["expected_binding"]["operation"] = "MERGE"
        request["conditional_gate"] = {"required": True, "passed": True, "evidence_ref": "ci://exact-head"}
        self.assertEqual(evaluate_decision(request)["decision"], "EXECUTE_WITHIN_SCOPE")

    def test_unpassed_conditional_gate_holds_without_reapproval(self):
        request = valid_request()
        request["conditional_gate"] = {"required": True, "passed": False}
        result = evaluate_decision(request)
        self.assertEqual(result["reason_code"], "CONDITIONAL_GATE_NOT_PASSED")
        self.assertFalse(result["human_decision_required"])
        self.assertTrue(result["can_continue_safe_work"])

    def test_irreversible_operation_not_included_escalates(self):
        request = valid_request()
        request["irreversible"] = True
        result = evaluate_decision(request)
        self.assertEqual(result["reason_code"], "IRREVERSIBLE_OPERATION_NOT_INCLUDED")
        self.assertTrue(result["human_decision_required"])

    def test_mismatched_head_sha_holds_authorization(self):
        request = valid_request()
        request["authorization_binding"]["expected_head_sha"] = "c" * 40
        result = evaluate_decision(request)
        self.assertEqual(result["reason_code"], "AUTHORIZATION_BINDING_MISMATCH:expected_head_sha")

    def test_used_nonce_cannot_be_replayed(self):
        request = valid_request()
        request["authorization_binding"]["nonce_state"] = "USED"
        self.assertEqual(evaluate_decision(request)["reason_code"], "AUTHORIZATION_NONCE_NOT_UNUSED")

    def test_expired_instruction_binding_holds(self):
        request = valid_request()
        request["authorization_binding"]["expires_at"] = "2026-12-19T12:59:59Z"
        self.assertEqual(evaluate_decision(request)["reason_code"], "AUTHORIZATION_EXPIRED")

    def test_unknown_target_fails_closed(self):
        request = valid_request()
        request["target_resolved"] = False
        result = evaluate_decision(request)
        self.assertEqual(result["reason_code"], "TARGET_UNRESOLVED")
        self.assertEqual(result["decision"], "HOLD")


if __name__ == "__main__":
    unittest.main()
