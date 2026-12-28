# SPDX-License-Identifier: Apache-2.0
"""Reciprocal repository-level recipient-domain pilots.

These checks stop at the domain-contract/test-oracle boundary. They do not
invoke either product host, perform a governed write, consume an HSO nonce,
or establish operational/product acceptance.
"""
import copy
import json
import sys
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests/collective_intelligence/fixtures"
PINNED_SOURCE_REVISION = "22617bd50789fd2d092707ce84b08319b26e6069384c4166346f742c9a6e3e46"

sys.path.insert(0, str(ROOT / "tools/collective_intelligence"))
sys.path.insert(0, str(ROOT / "tools/sysdev"))
sys.path.insert(0, str(ROOT / "tests/bim_domain"))

from transfer_validator import validate_cross_domain_transfer
from validate_contracts import validate_authorization_binding
from test_domain_model_schema import validate_semantics


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_instance(instance, schema_path):
    schema = read_json(schema_path)
    Draft202012Validator.check_schema(schema)
    return list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(instance))


class ReciprocalRecipientDomainPilotTests(unittest.TestCase):
    def setUp(self):
        self.archi_schema = ROOT / "docs/contracts/bim-domain/bim-project-model.schema.json"
        self.archi_fixture = ROOT / "tests/bim_domain/fixtures/minimal_project.valid.json"
        self.sysdev_receipt_schema = ROOT / "tools/sysdev/contracts/execution-receipt.schema.json"
        self.sysdev_authorization_schema = ROOT / "tools/sysdev/contracts/authorization-reference.schema.json"
        self.sysdev_evidence_schema = ROOT / "tools/sysdev/contracts/evidence.schema.json"
        self.sysdev_binding_fixture = ROOT / "tools/sysdev/contracts/fixtures/valid/write-authorization-binding.json"

    def test_archi_to_sysdev_uses_sysdev_receipt_oracle(self):
        experience = read_json(FIXTURES / "engineering-experience.archi.pilot.json")
        transfer = read_json(FIXTURES / "cross-domain-transfer.archi-to-sysdev.pilot.json")
        self.assertEqual(experience["source"]["source_revision"], PINNED_SOURCE_REVISION)
        self.assertEqual(transfer["source"]["source_revision"], PINNED_SOURCE_REVISION)
        self.assertEqual(transfer["status"], "CROSS_DOMAIN_TESTING")
        self.assertEqual((transfer["source"]["domain"], transfer["recipient"]["domain"]), ("AEC", "SWE"))
        self.assertEqual(validate_cross_domain_transfer(transfer, experience), [])

        # Recheck the source-side ARCHI fixture; SYSDEV tests cannot substitute
        # for BIM semantics.
        model = read_json(self.archi_fixture)
        self.assertEqual(validate_instance(model, self.archi_schema), [])
        validate_semantics(model)

        # SYSDEV's recipient schema rejects unbound writes for both aliases.
        base_receipt = read_json(ROOT / "tools/sysdev/contracts/fixtures/valid/execution-receipt.json")
        for operation in ("MIGRATE", "MIGRATION"):
            valid = copy.deepcopy(base_receipt)
            valid.update({
                "receipt_kind": "GOVERNED_EXECUTION",
                "environment": "VALIDATION",
                "operation": operation,
                "authorization_reference_id": "AUTH-SYNTHETIC-ONLY",
                "action_id": "ACT-SYNTHETIC-ONLY",
                "base_sha": "a" * 64,
            })
            self.assertEqual(validate_instance(valid, self.sysdev_receipt_schema), [], operation)
            for field in ("authorization_reference_id", "action_id", "base_sha"):
                invalid = copy.deepcopy(valid)
                invalid.pop(field)
                self.assertTrue(validate_instance(invalid, self.sysdev_receipt_schema), (operation, field))

        # Cross-envelope behavior is tested using the existing explicitly
        # synthetic authorization/receipt fixture, not a real GOV-01 action.
        binding = read_json(self.sysdev_binding_fixture)
        self.assertEqual(validate_authorization_binding(
            binding["execution_receipt"], binding["authorization_reference"], [binding["ci_evidence"]]
        ), [])
        tampered = copy.deepcopy(binding)
        tampered["authorization_reference"]["nonce_state"] = "UNUSED"
        self.assertTrue(validate_authorization_binding(
            tampered["execution_receipt"], tampered["authorization_reference"], [tampered["ci_evidence"]]
        ))
        self.assertEqual(transfer["validation"]["result"], "PENDING")

    def test_sysdev_to_archi_uses_archi_bim_semantic_oracle(self):
        experience = read_json(FIXTURES / "engineering-experience.sysdev.pilot.json")
        transfer = read_json(FIXTURES / "cross-domain-transfer.sysdev-to-archi.pilot.json")
        self.assertEqual(experience["source"]["source_revision"], PINNED_SOURCE_REVISION)
        self.assertEqual(transfer["source"]["source_revision"], PINNED_SOURCE_REVISION)
        self.assertEqual(transfer["status"], "CROSS_DOMAIN_TESTING")
        self.assertEqual((transfer["source"]["domain"], transfer["recipient"]["domain"]), ("SWE", "AEC"))
        self.assertEqual(validate_cross_domain_transfer(transfer, experience), [])

        binding = read_json(self.sysdev_binding_fixture)
        self.assertEqual(validate_instance(binding["execution_receipt"], self.sysdev_receipt_schema), [])
        self.assertEqual(validate_instance(binding["authorization_reference"], self.sysdev_authorization_schema), [])
        self.assertEqual(validate_instance(binding["ci_evidence"], self.sysdev_evidence_schema), [])

        # Recipient ARCHI oracle: Native BIM schema plus BIM-only invariants.
        model = read_json(self.archi_fixture)
        self.assertEqual(validate_instance(model, self.archi_schema), [])
        validate_semantics(model)
        self.assertRegex(model["model_revision"]["revision_id"], r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-4[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$")
        self.assertRegex(model["model_revision"]["content_digest"], r"^sha256:[0-9a-fA-F]{64}$")

        duplicate = copy.deepcopy(model)
        duplicate["elements"][0]["id"] = duplicate["element_types"][0]["id"]
        with self.assertRaisesRegex(ValueError, "Duplicate domain ID"):
            validate_semantics(duplicate)
        dangling = copy.deepcopy(model)
        dangling["elements"][0]["geometry_ref"] = "550e8400-e29b-41d4-a716-446655449999"
        with self.assertRaisesRegex(ValueError, "Unknown geometry representation"):
            validate_semantics(dangling)
        non_affine = copy.deepcopy(model)
        non_affine["coordinate_system"]["transform_to_world"][15] = 0
        with self.assertRaisesRegex(ValueError, "affine final row"):
            validate_semantics(non_affine)

        self.assertEqual(transfer["validation"]["result"], "PENDING")
        self.assertTrue(any("placeholder" in item.lower() for item in transfer["validation"]["limitations"]))


if __name__ == "__main__":
    unittest.main()
