# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import copy
from pathlib import Path
import unittest

from bsa_umma import ModeRegistry, RegistryError, ResolutionRequest, resolve


ROOT = Path(__file__).resolve().parents[2]
MODE = "bsa.mode.solid"
HYBRID = "bsa.mode.hybrid_adaptive"
PROVIDER_A = "provider.test.alpha"
PROVIDER_B = "provider.test.beta"


def make_mode(mode_id=MODE, *, mode_class="EXPLICIT_GEOMETRY", providers=None, lifecycle="VERIFIED", binding="VERIFIED", default=True):
    return {
        "mode_id": mode_id,
        "display_name": "Test mode",
        "mode_class": mode_class,
        "definition_kinds": ["PARAMETRIC_FEATURE_GRAPH"],
        "derived_representation_kinds": ["BREP", "TESSELLATION"],
        "capabilities": {"operations": ["derive_representation", "boolean_union"]},
        "precision_contract": {
            "fractional_digits_preservation_target": 12,
            "preserve_source_decimal_lexeme": True,
        },
        "provider_binding": {"status": binding, "provider_ids": list(providers or [])},
        "lifecycle_status": lifecycle,
        "recommended_project_default": default,
    }


def make_provider(provider_id=PROVIDER_A, *, modes=None):
    return {
        "provider_id": provider_id,
        "provider_version": "1.0.0",
        "supported_mode_ids": list(modes or [MODE]),
        "source": {
            "kind": "UPSTREAM_REPOSITORY",
            "locator": "https://example.invalid/fixture-provider",
            "revision": "0123456789abcdef0123456789abcdef01234567",
            "digest": "sha256:" + "a" * 64,
        },
        "license": {"review_status": "REVIEWED_COMPATIBLE", "identifier": "Apache-2.0"},
        "runtime": {"execution_ready": True, "isolation": "PROCESS_ISOLATED"},
        "capabilities": {
            "operations": ["derive_representation", "boolean_union"],
            "input_definition_kinds": ["PARAMETRIC_FEATURE_GRAPH"],
            "output_representation_kinds": ["BREP", "TESSELLATION"],
        },
        "precision_contract": {
            "coordinate_storage": ["DECIMAL_STRING", "RATIONAL"],
            "predicate_precision": "FILTERED_EXACT",
            "construction_precision": "RATIONAL_EXACT",
            "fractional_digits_preservation_target": 18,
            "preserve_source_decimal_lexeme": True,
            "rounding_policy": "EXPLICIT_ONLY",
            "tolerance_policy": "PER_OPERATION",
            "approximation_error_bound_required": True,
        },
        "resource_profile": {
            "cpu_profile": "MEDIUM", "memory_profile": "LOW", "gpu_profile": "NOT_REQUIRED",
            "resource_measurement_state": "BENCHMARKED", "peak_ram_mb": 128,
        },
        "evidence": {key: "PASS" for key in (
            "schema_validation", "positive_fixtures", "negative_fixtures", "precision_benchmark",
            "performance_benchmark", "independent_review", "host_invocation",
        )},
        "lifecycle_status": "HOST_VERIFIED",
        "execution_enabled": True,
    }


def build_registry(*, mode=None, providers=None):
    mode = mode or make_mode(providers=[p["provider_id"] for p in (providers or [])])
    return ModeRegistry.from_documents({
        "schema_version": "0.1.0",
        "registry_id": "bsa.umma.test-registry",
        "status": "TEST_FIXTURE_ONLY",
        "recommended_project_default_mode_id": mode["mode_id"],
        "modes": [mode],
    }, providers or [])


def make_request(mode_id=MODE, **overrides):
    args = {
        "mode_id": mode_id,
        "operation": "derive_representation",
        "input_definition_kind": "PARAMETRIC_FEATURE_GRAPH",
        "output_representation_kind": "BREP",
    }
    args.update(overrides)
    return ResolutionRequest(**args)


class RegistryTests(unittest.TestCase):
    def test_real_catalog_loads_nine_modes_without_provider_claims(self):
        path = ROOT / "docs/contracts/geometry/geometry-mode-registry.v0.1.json"
        registry = ModeRegistry.load(path)
        self.assertEqual(len(registry.modes), 9)
        self.assertFalse(registry.providers)
        self.assertEqual(registry.status, "PROPOSED")
        self.assertEqual(registry.recommended_default_mode_id, HYBRID)
        self.assertTrue(all(m["lifecycle_status"] == "PROPOSED" for m in registry.modes.values()))

    def test_duplicate_mode_id_fails(self):
        m = make_mode(providers=[], binding="UNSELECTED")
        m["recommended_project_default"] = True
        doc = {"modes": [m, copy.deepcopy(m)], "recommended_project_default_mode_id": MODE}
        with self.assertRaisesRegex(RegistryError, "Duplicate mode_id"):
            ModeRegistry.from_documents(doc)

    def test_duplicate_provider_id_fails(self):
        mode = make_mode(providers=[PROVIDER_A])
        provider = make_provider()
        with self.assertRaisesRegex(RegistryError, "Duplicate provider_id"):
            ModeRegistry.from_documents(
                {"modes": [mode], "recommended_project_default_mode_id": MODE},
                [provider, copy.deepcopy(provider)],
            )

    def test_default_pointer_must_match_exactly_one_recommended_mode(self):
        mode = make_mode(binding="UNSELECTED")
        with self.assertRaisesRegex(RegistryError, "Default pointer"):
            ModeRegistry.from_documents({"modes": [mode], "recommended_project_default_mode_id": HYBRID})

    def test_bidirectional_binding_is_enforced(self):
        mode = make_mode(providers=[PROVIDER_A])
        with self.assertRaisesRegex(RegistryError, "unknown provider"):
            ModeRegistry.from_documents({"modes": [mode], "recommended_project_default_mode_id": MODE})
        provider = make_provider(modes=[HYBRID])
        empty_mode = make_mode(binding="UNSELECTED")
        with self.assertRaisesRegex(RegistryError, "unknown modes"):
            ModeRegistry.from_documents({"modes": [empty_mode], "recommended_project_default_mode_id": MODE}, [provider])


class ResolverTests(unittest.TestCase):
    def test_current_catalog_fails_closed(self):
        path = ROOT / "docs/contracts/geometry/geometry-mode-registry.v0.1.json"
        result = resolve(ModeRegistry.load(path), make_request(MODE))
        self.assertEqual(result.status, "BLOCKED")
        self.assertIn("MODE_LIFECYCLE_NOT_EXECUTABLE", result.reasons)
        self.assertIn("MODE_PROVIDER_BINDING_NOT_VERIFIED", result.reasons)

    def test_fully_verified_provider_resolves(self):
        registry = build_registry(providers=[make_provider()])
        result = resolve(registry, make_request())
        self.assertEqual(result.status, "RESOLVED")
        self.assertEqual(result.selected_provider_id, PROVIDER_A)

    def test_unknown_mode_blocks(self):
        result = resolve(build_registry(providers=[make_provider()]), make_request("bsa.mode.unknown"))
        self.assertEqual(result.reasons, ("UNKNOWN_MODE",))

    def test_license_not_cleared_blocks(self):
        provider = make_provider()
        provider["license"]["review_status"] = "NOT_REVIEWED"
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("LICENSE_NOT_CLEARED", result.decisions[0].reasons)

    def test_unpinned_source_blocks(self):
        provider = make_provider()
        provider["source"]["digest"] = None
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("SOURCE_DIGEST_MISSING", result.decisions[0].reasons)

    def test_missing_negative_test_evidence_blocks(self):
        provider = make_provider()
        provider["evidence"]["negative_fixtures"] = "NOT_RUN"
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("EVIDENCE_NEGATIVE_FIXTURES_NOT_PASS", result.decisions[0].reasons)

    def test_runtime_not_ready_blocks(self):
        provider = make_provider()
        provider["runtime"]["execution_ready"] = False
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("EXECUTION_NOT_ENABLED_OR_READY", result.decisions[0].reasons)

    def test_wrong_operation_input_and_output_block(self):
        registry = build_registry(providers=[make_provider()])
        self.assertIn("OPERATION_NOT_SUPPORTED", resolve(registry, make_request(operation="mesh_decimate")).decisions[0].reasons)
        self.assertIn("INPUT_DEFINITION_KIND_NOT_SUPPORTED", resolve(registry, make_request(input_definition_kind="IMPLICIT_FIELD")).decisions[0].reasons)
        self.assertIn("OUTPUT_REPRESENTATION_KIND_NOT_SUPPORTED", resolve(registry, make_request(output_representation_kind="SPARSE_VOLUME")).decisions[0].reasons)

    def test_exact_predicate_and_rational_construction_requirements(self):
        registry = build_registry(providers=[make_provider()])
        result = resolve(registry, make_request(required_predicate_precision="EXACT", required_construction_precision="EXACT"))
        self.assertEqual(result.status, "RESOLVED")
        result = resolve(registry, make_request(required_construction_precision="ALGEBRAIC_EXACT"))
        self.assertIn("CONSTRUCTION_PRECISION_INSUFFICIENT", result.decisions[0].reasons)

    def test_decimal_source_lexeme_requires_non_binary_storage(self):
        provider = make_provider()
        provider["precision_contract"]["coordinate_storage"] = ["BINARY64"]
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("SOURCE_COORDINATE_STORAGE_CANNOT_PRESERVE_LEXEME", result.decisions[0].reasons)

    def test_digit_preservation_target_must_meet_request(self):
        result = resolve(build_registry(providers=[make_provider()]), make_request(minimum_fractional_digits=19))
        self.assertIn("DECIMAL_PRESERVATION_TARGET_INSUFFICIENT", result.decisions[0].reasons)

    def test_silent_rounding_is_rejected(self):
        provider = make_provider()
        provider["precision_contract"]["rounding_policy"] = "ROUND_HALF_EVEN"
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("ROUNDING_POLICY_NOT_EXPLICIT_ONLY", result.decisions[0].reasons)

    def test_ram_budget_requires_benchmark_and_capacity(self):
        registry = build_registry(providers=[make_provider()])
        result = resolve(registry, make_request(maximum_peak_ram_mb=64))
        self.assertIn("RAM_BUDGET_EXCEEDED", result.decisions[0].reasons)
        provider = make_provider()
        provider["resource_profile"]["resource_measurement_state"] = "ESTIMATED"
        result = resolve(build_registry(providers=[provider]), make_request(maximum_peak_ram_mb=512))
        self.assertIn("RESOURCE_PROFILE_NOT_BENCHMARKED", result.decisions[0].reasons)

    def test_gpu_required_but_unavailable_blocks(self):
        provider = make_provider()
        provider["resource_profile"]["gpu_profile"] = "REQUIRED"
        result = resolve(build_registry(providers=[provider]), make_request(gpu_available=False))
        self.assertIn("GPU_REQUIRED_BUT_UNAVAILABLE", result.decisions[0].reasons)

    def test_explicit_override_cannot_bypass_registry(self):
        result = resolve(build_registry(providers=[make_provider()]), make_request(explicit_provider_id="provider.not.registered"))
        self.assertIn("EXPLICIT_PROVIDER_NOT_ELIGIBLE", result.reasons)

    def test_hybrid_requires_two_eligible_providers(self):
        one = make_provider(modes=[HYBRID])
        mode = make_mode(HYBRID, mode_class="MULTI_REPRESENTATION", providers=[PROVIDER_A])
        result = resolve(build_registry(mode=mode, providers=[one]), make_request(HYBRID))
        self.assertIn("HYBRID_REQUIRES_TWO_ELIGIBLE_PROVIDERS", result.reasons)
        two = make_provider(PROVIDER_B, modes=[HYBRID])
        mode2 = make_mode(HYBRID, mode_class="MULTI_REPRESENTATION", providers=[PROVIDER_A, PROVIDER_B])
        result = resolve(build_registry(mode=mode2, providers=[one, two]), make_request(HYBRID))
        self.assertEqual(result.status, "RESOLVED")
        self.assertTrue(result.hybrid_ready)

    def test_hybrid_provider_selection_is_deterministic_by_measured_ram_then_id(self):
        a = make_provider(PROVIDER_A, modes=[HYBRID])
        b = make_provider(PROVIDER_B, modes=[HYBRID])
        a["resource_profile"]["peak_ram_mb"] = 256
        b["resource_profile"]["peak_ram_mb"] = 64
        mode = make_mode(HYBRID, mode_class="MULTI_REPRESENTATION", providers=[PROVIDER_A, PROVIDER_B])
        result = resolve(build_registry(mode=mode, providers=[a, b]), make_request(HYBRID))
        self.assertEqual(result.selected_provider_id, PROVIDER_B)

    def test_invalid_resolution_request_is_rejected(self):
        with self.assertRaises(ValueError):
            ResolutionRequest("", "eval", "SKETCH", "BREP")


if __name__ == "__main__":
    unittest.main()
