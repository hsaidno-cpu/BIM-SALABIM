# SPDX-License-Identifier: Apache-2.0
import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[2]
CONTRACT_ROOT = ROOT / "docs" / "contracts" / "geometry"
MODE_SCHEMA_PATH = CONTRACT_ROOT / "geometry-mode-manifest.schema.json"
PROVIDER_SCHEMA_PATH = CONTRACT_ROOT / "geometry-provider-manifest.schema.json"
REGISTRY_PATH = CONTRACT_ROOT / "geometry-mode-registry.v0.1.json"
PROVIDER_FIXTURE_PATH = CONTRACT_ROOT / "fixtures" / "provider-example.proposed.json"
FORMAT_CHECKER = FormatChecker()

EXPECTED_MODE_IDS = {
    "bsa.mode.cad",
    "bsa.mode.solid",
    "bsa.mode.mesh",
    "bsa.mode.frep",
    "bsa.mode.dpgg",
    "bsa.mode.im_sdf",
    "bsa.mode.shvm",
    "bsa.mode.csg",
    "bsa.mode.hybrid_adaptive",
}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_registry_semantics(registry):
    mode_ids = [mode["mode_id"] for mode in registry["modes"]]
    if len(mode_ids) != len(set(mode_ids)):
        raise ValueError("Duplicate mode_id in geometry mode registry")
    if set(mode_ids) != EXPECTED_MODE_IDS:
        raise ValueError("Initial UMMA catalog must contain the nine declared mode IDs")
    if registry["recommended_project_default_mode_id"] != "bsa.mode.hybrid_adaptive":
        raise ValueError("Hybrid/Adaptive is the recommended project default")
    if registry["provider_bindings"]:
        raise ValueError("No provider binding may be asserted in the initial proposal")
    for mode in registry["modes"]:
        if mode["lifecycle_status"] != "PROPOSED":
            raise ValueError("Initial mode catalog entries must remain PROPOSED")
        if mode["provider_binding"]["status"] != "UNSELECTED":
            raise ValueError("Initial provider selection must remain UNSELECTED")
        if mode["provider_binding"]["provider_ids"]:
            raise ValueError("Initial catalog must not claim an installed provider")


def validate_provider_references(provider, registry):
    registered_modes = {mode["mode_id"] for mode in registry["modes"]}
    unknown = set(provider["supported_mode_ids"]) - registered_modes
    if unknown:
        raise ValueError(f"Provider references unregistered modes: {sorted(unknown)}")
    if provider["lifecycle_status"] == "ACCEPTED" and provider["execution_enabled"] is False:
        raise ValueError("Accepted provider cannot remain execution-disabled")


class GeometryModeContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mode_schema = load_json(MODE_SCHEMA_PATH)
        cls.provider_schema = load_json(PROVIDER_SCHEMA_PATH)
        cls.registry = load_json(REGISTRY_PATH)
        cls.mode_validator = Draft202012Validator(cls.mode_schema, format_checker=FORMAT_CHECKER)
        cls.provider_validator = Draft202012Validator(cls.provider_schema, format_checker=FORMAT_CHECKER)

    def test_schemas_are_valid_draft_2020_12(self):
        Draft202012Validator.check_schema(self.mode_schema)
        Draft202012Validator.check_schema(self.provider_schema)

    def test_nine_mode_registry_entries_validate(self):
        self.assertEqual(len(self.registry["modes"]), 9)
        for mode in self.registry["modes"]:
            self.mode_validator.validate(mode)
        validate_registry_semantics(self.registry)

    def test_hybrid_adaptive_is_recommended_default(self):
        selected = [mode["mode_id"] for mode in self.registry["modes"] if mode["recommended_project_default"]]
        self.assertEqual(selected, ["bsa.mode.hybrid_adaptive"])

    def test_initial_mode_catalog_does_not_claim_provider_installation(self):
        self.assertEqual(self.registry["status"], "PROPOSED")
        self.assertEqual(self.registry["provider_bindings"], [])
        self.assertTrue(all(mode["provider_binding"]["status"] == "UNSELECTED" for mode in self.registry["modes"]))

    def test_provider_example_validates_but_is_not_executable(self):
        provider = load_json(PROVIDER_FIXTURE_PATH)
        self.provider_validator.validate(provider)
        validate_provider_references(provider, self.registry)
        self.assertFalse(provider["execution_enabled"])
        self.assertFalse(provider["runtime"]["execution_ready"])
        self.assertEqual(provider["source"]["kind"], "EXAMPLE_ONLY")
        self.assertEqual(provider["license"]["review_status"], "NOT_REVIEWED")

    def test_duplicate_mode_id_is_rejected(self):
        bad = copy.deepcopy(self.registry)
        bad["modes"][1]["mode_id"] = bad["modes"][0]["mode_id"]
        with self.assertRaisesRegex(ValueError, "Duplicate mode_id"):
            validate_registry_semantics(bad)

    def test_unknown_provider_mode_reference_is_rejected(self):
        provider = load_json(PROVIDER_FIXTURE_PATH)
        provider["supported_mode_ids"] = ["bsa.mode.future_unregistered"]
        with self.assertRaisesRegex(ValueError, "unregistered modes"):
            validate_provider_references(provider, self.registry)

    def test_precision_contract_never_allows_silent_rounding(self):
        for mode in self.registry["modes"]:
            precision = mode["precision_contract"]
            self.assertTrue(precision["preserve_source_decimal_lexeme"])
            self.assertEqual(precision["rounding_policy"], "EXPLICIT_ONLY")
            self.assertGreaterEqual(precision["fractional_digits_preservation_target"], 12)
            self.assertTrue(precision["approximation_error_bound_required"])


if __name__ == "__main__":
    unittest.main()
