# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "sysdev"))
from build_ci_evidence_receipt import REQUIRED_FILES, REQUIRED_STEPS, build_receipt


class CIReceiptBuilderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.evidence_dir = Path(self.temp.name)
        for filename in REQUIRED_FILES:
            path = self.evidence_dir / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            if filename.endswith(".json"):
                if "source-evidence-verification" in filename:
                    value = {"result": "PASS", "verified_source_count": 5, "source_revision": "a" * 64}
                elif "architecture-" in filename:
                    value = {"result": "PASS", "state_changed": False}
                else:
                    value = {"result": "PASS"}
                path.write_text(json.dumps(value), encoding="utf-8")
            else:
                path.write_text("test evidence\n", encoding="utf-8")
        self.context = {
            "repository": "acme/repository",
            "head_sha": "b" * 64,
            "base_sha": "a" * 64,
            "run_id": "12345",
            "run_attempt": "1",
            "workflow": "Architecture and SYSDEV validation",
            "event": "pull_request",
            "ref": "refs/pull/1/merge",
        }
        self.steps = {key: "success" for key in REQUIRED_STEPS}

    def test_successful_receipt_binds_exact_run_and_artifact_digests(self):
        receipt = build_receipt(self.evidence_dir, self.context, self.steps)
        self.assertEqual(receipt["result"], "PASS")
        self.assertEqual(receipt["head_sha"], self.context["head_sha"])
        self.assertEqual(len(receipt["artifacts"]), len(REQUIRED_FILES))
        self.assertFalse(receipt["product_host_invocation"])
        self.assertEqual(receipt["product_runtime_acceptance"], "NOT_ESTABLISHED")
        self.assertEqual(len(receipt["receipt_sha256"]), 64)

    def test_failed_step_produces_failure_receipt_not_false_success(self):
        outcomes = dict(self.steps)
        outcomes["ARCHI_REFERENCE_WORKFLOW_OUTCOME"] = "failure"
        receipt = build_receipt(self.evidence_dir, self.context, outcomes)
        self.assertEqual(receipt["result"], "FAIL")
        self.assertTrue(any("ARCHI_REFERENCE_WORKFLOW_OUTCOME" in error for error in receipt["errors"]))

    def test_missing_evidence_artifact_produces_failure_receipt(self):
        (self.evidence_dir / "sysdev-regression-tests.log").unlink()
        receipt = build_receipt(self.evidence_dir, self.context, self.steps)
        self.assertEqual(receipt["result"], "FAIL")
        self.assertIn(
            "required evidence artifact missing: sysdev-regression-tests.log",
            receipt["errors"],
        )

    def test_non_pass_architecture_report_produces_failure_receipt(self):
        path = self.evidence_dir / "archi-architecture-repository-assessment.json"
        path.write_text(json.dumps({"result": "BLOCKED", "state_changed": False}), encoding="utf-8")
        receipt = build_receipt(self.evidence_dir, self.context, self.steps)
        self.assertEqual(receipt["result"], "FAIL")
        self.assertTrue(any("archi-architecture-repository-assessment.json" in e for e in receipt["errors"]))


if __name__ == "__main__":
    unittest.main()
