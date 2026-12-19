# SPDX-License-Identifier: Apache-2.0
"""Contract and semantic-boundary tests for collective intelligence records.

These tests validate draft schemas and sample invariants only. They do not
implement a production knowledge repository or runtime transfer service.
"""
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[2]
CONTRACTS = ROOT / "docs" / "contracts" / "collective-intelligence"


def load_schema(name):
    with (CONTRACTS / name).open(encoding="utf-8") as stream:
        return json.load(stream)


def evidence(evidence_id="EV-001"):
    return {
        "evidence_id": evidence_id,
        "kind": "test-report",
        "locator": "https://example.org/evidence/" + evidence_id.lower(),
        "digest": {"algorithm": "sha256", "value": "a" * 64},
        "verification_status": "CHECKED",
    }


def experience_record():
    return {
        "schema_version": "0.1.0",
        "record_id": "BSE-CASE-0001",
        "status": "EVIDENCE_CAPTURED",
        "source": {
            "product": "BIM-SALABIM Archi",
            "domain": "AEC",
            "component": "semantic-reconstruction",
            "source_locator": "https://github.com/hsaidno-cpu/BIM-SALABIM",
            "source_revision": "main@a4e73af",
        },
        "observed_at": "2026-12-19T02:00:00Z",
        "context": {
            "product_version": "0.1.0-draft",
            "execution_environment": "synthetic-contract-fixture",
            "fixture_refs": ["https://example.org/fixtures/case-001"],
            "reproducibility": "REPRODUCIBLE",
        },
        "problem": {
            "summary": "Example semantic reconstruction issue",
            "expected": "Source semantics remain traceable",
            "observed": "A derived representation loses one semantic relation",
            "severity": "MEDIUM",
        },
        "outcome": {"result": "PARTIAL", "summary": "Issue reproduced and evidence captured"},
        "evidence": [evidence()],
        "access": {
            "classification": "INTERNAL",
            "cross_domain_allowed": True,
            "redaction_required": False,
            "rights_basis": "Synthetic contract fixture",
        },
    }


def assert_cross_domain_scope(record):
    """Enforce the cross-product/cross-domain rule beyond JSON Schema."""
    source = record["source"]
    recipient = record["recipient"]
    if source["product"] == recipient["product"]:
        raise ValueError("A cross-domain transfer must cross product ownership.")
    if source["domain"] == recipient["domain"]:
        raise ValueError("A cross-domain transfer must cross domain ownership.")


def transfer_record():
    return {
        "schema_version": "0.1.0",
        "transfer_id": "BDT-CASE-0001",
        "status": "CROSS_DOMAIN_VERIFIED",
        "source": {
            "experience_record_id": "BSE-CASE-0001",
            "product": "BIM-SALABIM Archi",
            "domain": "AEC",
            "source_revision": "main@a4e73af",
        },
        "recipient": {
            "product": "BIM-SALABIM Sysdev",
            "domain": "SWE",
            "product_version": "0.1.0-draft",
            "execution_environment": "synthetic-contract-fixture",
        },
        "pattern_mapping": {
            "summary": "Transfer provenance-preserving partial reconstruction",
            "recipient_problem": "Reconstruct legacy software architecture with incomplete source evidence",
            "adaptation": "Represent inferred components with confidence and retained source links",
            "preserved_invariants": ["Do not invent unavailable source facts"],
            "known_differences": ["Software behavior requires execution-based tests"],
            "limitations": ["Static inspection alone cannot prove runtime behavior"],
        },
        "test_plan": {
            "fixture_refs": ["https://example.org/fixtures/sysdev-transfer"],
            "acceptance_oracles": ["Every inferred node links to source evidence"],
            "negative_cases": ["Reject untraceable inferred nodes"],
        },
        "validation": {
            "result": "PASS",
            "evidence": [evidence("EV-002")],
            "reviewer": "independent-review-fixture",
            "verified_at": "2026-12-19T02:30:00Z",
        },
        "decision": {"rationale": "Synthetic fixture demonstrates contract shape"},
        "access": {
            "classification": "INTERNAL",
            "cross_domain_allowed": True,
            "redaction_required": False,
            "rights_basis": "Synthetic contract fixture",
        },
        "created_at": "2026-12-19T02:00:00Z",
    }


class CollectiveIntelligenceContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.experience_schema = load_schema("engineering-experience.schema.json")
        cls.transfer_schema = load_schema("cross-domain-transfer.schema.json")
        cls.format_checker = FormatChecker()

    def assert_valid(self, schema, instance):
        validator = Draft202012Validator(schema, format_checker=self.format_checker)
        errors = sorted(validator.iter_errors(instance), key=lambda error: list(error.path))
        self.assertEqual([], errors, "; ".join(error.message for error in errors))

    def test_json_schemas_are_valid_draft_2020_12(self):
        Draft202012Validator.check_schema(self.experience_schema)
        Draft202012Validator.check_schema(self.transfer_schema)

    def test_evidence_captured_experience_requires_evidence(self):
        record = experience_record()
        self.assert_valid(self.experience_schema, record)
        record["evidence"] = []
        validator = Draft202012Validator(self.experience_schema, format_checker=self.format_checker)
        self.assertTrue(list(validator.iter_errors(record)))

    def test_failure_outcome_requires_preserved_failure_record(self):
        record = experience_record()
        record["outcome"] = {"result": "FAILURE", "summary": "Synthetic failure"}
        validator = Draft202012Validator(self.experience_schema, format_checker=self.format_checker)
        self.assertTrue(list(validator.iter_errors(record)))

    def test_pattern_candidate_requires_pattern_definition(self):
        record = experience_record()
        record["status"] = "PATTERN_CANDIDATE"
        validator = Draft202012Validator(self.experience_schema, format_checker=self.format_checker)
        self.assertTrue(list(validator.iter_errors(record)))

    def test_cross_domain_transfer_verified_requires_recipient_evidence(self):
        record = transfer_record()
        self.assert_valid(self.transfer_schema, record)
        record["validation"]["evidence"] = []
        validator = Draft202012Validator(self.transfer_schema, format_checker=self.format_checker)
        self.assertTrue(list(validator.iter_errors(record)))

    def test_verified_transfer_requires_pass_and_reviewer(self):
        record = transfer_record()
        record["validation"]["result"] = "PARTIAL"
        validator = Draft202012Validator(self.transfer_schema, format_checker=self.format_checker)
        self.assertTrue(list(validator.iter_errors(record)))

    def test_cross_domain_transfer_must_change_product_and_domain(self):
        record = transfer_record()
        assert_cross_domain_scope(record)

        same_domain = transfer_record()
        same_domain["recipient"]["domain"] = same_domain["source"]["domain"]
        with self.assertRaises(ValueError):
            assert_cross_domain_scope(same_domain)

        same_product = transfer_record()
        same_product["recipient"]["product"] = same_product["source"]["product"]
        with self.assertRaises(ValueError):
            assert_cross_domain_scope(same_product)


if __name__ == "__main__":
    unittest.main()
