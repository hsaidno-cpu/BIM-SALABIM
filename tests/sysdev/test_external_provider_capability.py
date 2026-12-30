# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS = ROOT / "tools" / "sysdev" / "contracts"
SCHEMA_PATH = CONTRACTS / "external-provider-capability.schema.json"
PROFILE_PATH = CONTRACTS / "provider-profiles" / "composio-github-readonly.profile.json"

EXPECTED_BINDINGS = {
    "repository.metadata.read": "GITHUB_GET_A_REPOSITORY",
    "repository.commit.read": "GITHUB_GET_A_COMMIT",
    "repository.tree.read": "GITHUB_GET_A_TREE",
    "repository.content.read": "GITHUB_GET_REPOSITORY_CONTENT",
    "repository.branches.read": "GITHUB_LIST_BRANCHES",
    "pull_request.list": "GITHUB_LIST_PULL_REQUESTS",
    "pull_request.read": "GITHUB_GET_A_PULL_REQUEST",
    "ci.check_runs.read": "GITHUB_LIST_CHECK_RUNS_FOR_A_REF",
}


class ExternalProviderCapabilityProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(
            cls.schema,
            format_checker=FormatChecker(),
        )

    def errors(self, instance):
        return list(self.validator.iter_errors(instance))

    def test_composio_github_readonly_profile_validates(self):
        self.assertEqual(self.errors(self.profile), [])

    def test_profile_has_exactly_the_eight_documented_read_operations(self):
        bindings = {
            item["operation_id"]: item["provider_tool"]["tool_slug"]
            for item in self.profile["operation_bindings"]
        }
        self.assertEqual(bindings, EXPECTED_BINDINGS)
        self.assertTrue(all(
            item["effect"] == "READ_ONLY"
            for item in self.profile["operation_bindings"]
        ))

    def test_write_effect_is_rejected(self):
        invalid = copy.deepcopy(self.profile)
        invalid["operation_bindings"][0]["effect"] = "WRITE"
        self.assertTrue(self.errors(invalid))

    def test_merge_operation_cannot_enter_the_allowlist(self):
        invalid = copy.deepcopy(self.profile)
        invalid["operation_bindings"][0]["operation_id"] = "pull_request.merge"
        self.assertTrue(self.errors(invalid))

    def test_unknown_provider_tool_fields_and_raw_credentials_are_rejected(self):
        invalid = copy.deepcopy(self.profile)
        invalid["connection"]["access_token"] = "not-a-real-token"
        self.assertTrue(self.errors(invalid))

    def test_moving_refs_cannot_replace_immutable_source_identity(self):
        invalid = copy.deepcopy(self.profile)
        invalid["target_policy"]["immutable_commit_required"] = False
        self.assertTrue(self.errors(invalid))

    def test_hso_owns_retry_idempotency_and_unknown_outcome(self):
        invalid = copy.deepcopy(self.profile)
        invalid["execution_policy"]["retry_owner"] = "COMPOSIO"
        self.assertTrue(self.errors(invalid))

        invalid = copy.deepcopy(self.profile)
        invalid["execution_policy"]["blind_retry"] = True
        self.assertTrue(self.errors(invalid))

        invalid = copy.deepcopy(self.profile)
        invalid["execution_policy"]["unknown_outcome"] = "RETRY"
        self.assertTrue(self.errors(invalid))

    def test_sysdev_receipt_and_evidence_schema_references_resolve(self):
        receipt = json.loads(
            (ROOT / self.profile["receipt_mapping"]["sysdev_execution_receipt_schema"])
            .read_text(encoding="utf-8")
        )
        evidence = json.loads(
            (ROOT / self.profile["receipt_mapping"]["sysdev_evidence_schema"])
            .read_text(encoding="utf-8")
        )
        self.assertEqual(
            receipt["properties"]["contract_version"]["const"],
            "0.2.0",
        )
        self.assertEqual(
            evidence["properties"]["contract_version"]["const"],
            "0.1.0",
        )

    def test_profile_does_not_claim_runtime_or_registry_acceptance(self):
        self.assertEqual(self.profile["status"], "CANDIDATE_NOT_REGISTERED")
        self.assertEqual(self.profile["acceptance"]["runtime_invocation"], "NOT_RUN")
        self.assertEqual(self.profile["acceptance"]["host_verification"], "NOT_RUN")
        self.assertEqual(self.profile["acceptance"]["registry_registration"], "NOT_REGISTERED")

    def test_transport_account_reference_is_not_a_secret(self):
        ref = self.profile["connection"]["connection_ref"]
        self.assertTrue(ref.startswith("hso.connection."))
        self.assertFalse(self.profile["connection"]["credential_material_present"])


if __name__ == "__main__":
    unittest.main()
