# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "tools" / "sysdev" / "contracts" / "lifecycle-state.schema.json"
RECORD = ROOT / "docs" / "architecture" / "architecture-intelligence-lifecycle.v0.1.0.json"


class ArchitectureIntelligenceLifecycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        cls.record = json.loads(RECORD.read_text(encoding="utf-8"))

    def test_lifecycle_record_matches_existing_canonical_schema(self):
        Draft202012Validator.check_schema(self.schema)
        validator = Draft202012Validator(self.schema, format_checker=FormatChecker())
        errors = list(validator.iter_errors(self.record))
        self.assertEqual([], errors, "; ".join(error.message for error in errors))

    def test_four_lifecycle_axes_remain_orthogonal_and_conservative(self):
        self.assertEqual(self.record["stage_id"], "stage_1")
        self.assertEqual(self.record["development_maturity"], "TESTED")
        self.assertEqual(self.record["evidence_confidence"], "TEST_VERIFIED")
        self.assertEqual(self.record["authorization_scope"], "INTERNAL_TEST")
        self.assertEqual(self.record["deployment_state"], "ISOLATED")
        self.assertEqual(self.record["environment"], "VALIDATION")
        self.assertNotEqual(self.record["evidence_confidence"], "INDEPENDENTLY_VERIFIED")
        self.assertGreaterEqual(len(self.record["evidence_ids"]), 8)

    def test_unaccepted_runtime_and_review_boundaries_are_explicit(self):
        limitations = " ".join(self.record["limitations"]).lower()
        self.assertIn("no independent technical review", limitations)
        self.assertIn("host invocation is not established", limitations)
        self.assertIn("domain-owner acceptance is pending", limitations)


if __name__ == "__main__":
    unittest.main()
