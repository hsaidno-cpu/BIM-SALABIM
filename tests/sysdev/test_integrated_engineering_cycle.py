# SPDX-License-Identifier: Apache-2.0
"""Tests for the SIEAA read-only integrated-cycle proof and fail-closed boundary."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "sysdev"))
from integrated_engineering_cycle import (
    ALLOWED_PATHS,
    MANDATORY_CHECKS,
    CapabilityBlocked,
    admit_operation,
    compile_work_package,
    effective_checks,
)


class IntegratedEngineeringCycleTests(unittest.TestCase):
    def test_work_package_binds_exact_revisions_and_scope_digest(self):
        changed = sorted(ALLOWED_PATHS)
        work_package = compile_work_package(
            "hsaidno-cpu/BIM-SALABIM", "a" * 40, "b" * 40, changed
        )
        self.assertEqual(work_package["target"]["base_sha"], "a" * 40)
        self.assertEqual(work_package["target"]["head_sha"], "b" * 40)
        self.assertEqual(work_package["scope"]["allowed_paths"], changed)
        self.assertTrue(work_package["scope"]["scope_digest"].startswith("sha256:"))
        self.assertEqual(work_package["authorization"]["hso_hacp_authorization"], "NOT_IMPLEMENTED")
        self.assertEqual(work_package["authorization"]["write_capability"], "BLOCKED")

    def test_work_package_rejects_paths_outside_exact_allowlist(self):
        with self.assertRaises(CapabilityBlocked):
            compile_work_package(
                "hsaidno-cpu/BIM-SALABIM", "a" * 40, "b" * 40, ["README.md"]
            )

    def test_work_package_requires_exact_commit_shas(self):
        with self.assertRaises(ValueError):
            compile_work_package(
                "hsaidno-cpu/BIM-SALABIM", "main", "b" * 40, sorted(ALLOWED_PATHS)
            )

    def test_read_only_operations_are_admitted_without_fabricated_authority(self):
        self.assertEqual(admit_operation("VERIFY"), "ADMITTED_READ_ONLY")
        self.assertEqual(admit_operation("observe"), "ADMITTED_READ_ONLY")

    def test_write_like_operations_are_blocked_even_with_synthetic_approval(self):
        fake_approval = {
            "authority": "GOV-01",
            "decision": "APPROVED",
            "action_id": "SYNTHETIC-NOT-A-REAL-ACTION",
            "nonce_state": "CONSUMED",
        }
        for operation in ("WRITE", "MERGE", "DEPLOY", "CREDENTIAL_CHANGE"):
            with self.subTest(operation=operation):
                with self.assertRaisesRegex(CapabilityBlocked, "WRITE_CAPABILITY_BLOCKED"):
                    admit_operation(operation, fake_approval)

    def test_unknown_operation_fails_closed(self):
        with self.assertRaisesRegex(CapabilityBlocked, "UNKNOWN_OPERATION_BLOCKED"):
            admit_operation("DO_WHATEVER")

    def test_adaptive_selection_cannot_remove_mandatory_checks(self):
        selected = effective_checks(list(MANDATORY_CHECKS), ["extra_security_check"])
        self.assertTrue(set(MANDATORY_CHECKS).issubset(set(selected)))
        self.assertIn("extra_security_check", selected)
