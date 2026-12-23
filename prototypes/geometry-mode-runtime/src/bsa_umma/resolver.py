# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Any, Mapping

from .registry import ModeRegistry


_EXECUTABLE = {"VERIFIED", "HOST_VERIFIED", "ACCEPTED"}
_MODE_EXECUTABLE = {"TESTED", "VERIFIED", "HOST_VERIFIED", "ACCEPTED"}
_EVIDENCE = (
    "schema_validation", "positive_fixtures", "negative_fixtures",
    "precision_benchmark", "performance_benchmark", "independent_review", "host_invocation",
)
_SHA256 = re.compile(r"^sha256:[0-9a-fA-F]{64}$")
_COMMIT = re.compile(r"^(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})$")
_PREDICATE = {
    "FLOATING_POINT": {"FLOATING_POINT", "INTERVAL_BOUNDED", "FILTERED_EXACT", "EXACT"},
    "INTERVAL_BOUNDED": {"INTERVAL_BOUNDED", "FILTERED_EXACT", "EXACT"},
    "FILTERED_EXACT": {"FILTERED_EXACT", "EXACT"},
    "EXACT": {"FILTERED_EXACT", "EXACT"},
    "UNKNOWN": {"UNKNOWN", "FLOATING_POINT", "INTERVAL_BOUNDED", "FILTERED_EXACT", "EXACT"},
}
_CONSTRUCTION = {
    "FLOATING_POINT": {"FLOATING_POINT", "FILTERED_EXACT", "EXACT", "RATIONAL_EXACT", "ALGEBRAIC_EXACT", "APPROXIMATED"},
    "FILTERED_EXACT": {"FILTERED_EXACT", "EXACT", "RATIONAL_EXACT", "ALGEBRAIC_EXACT"},
    "RATIONAL_EXACT": {"RATIONAL_EXACT", "EXACT"},
    "ALGEBRAIC_EXACT": {"ALGEBRAIC_EXACT", "EXACT"},
    "EXACT": {"EXACT", "RATIONAL_EXACT", "ALGEBRAIC_EXACT"},
    "UNKNOWN": {"UNKNOWN", "FLOATING_POINT", "FILTERED_EXACT", "EXACT", "RATIONAL_EXACT", "ALGEBRAIC_EXACT", "APPROXIMATED"},
}


@dataclass(frozen=True)
class ResolutionRequest:
    mode_id: str
    operation: str
    input_definition_kind: str
    output_representation_kind: str
    required_predicate_precision: str = "FLOATING_POINT"
    required_construction_precision: str = "FLOATING_POINT"
    minimum_fractional_digits: int = 0
    preserve_source_decimal_lexeme: bool = True
    maximum_peak_ram_mb: int | None = None
    gpu_available: bool = True
    explicit_provider_id: str | None = None

    def __post_init__(self) -> None:
        for name in ("mode_id", "operation", "input_definition_kind", "output_representation_kind"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")
        if self.minimum_fractional_digits < 0:
            raise ValueError("minimum_fractional_digits cannot be negative")
        if self.maximum_peak_ram_mb is not None and self.maximum_peak_ram_mb < 0:
            raise ValueError("maximum_peak_ram_mb cannot be negative")


@dataclass(frozen=True)
class ProviderDecision:
    provider_id: str
    eligible: bool
    reasons: tuple[str, ...] = ()


@dataclass(frozen=True)
class Resolution:
    status: str
    mode_id: str
    selected_provider_id: str | None
    eligible_provider_ids: tuple[str, ...]
    decisions: tuple[ProviderDecision, ...]
    reasons: tuple[str, ...] = ()
    hybrid_ready: bool = False


def _provider_reasons(mode: Mapping[str, Any], provider: Mapping[str, Any], request: ResolutionRequest) -> list[str]:
    reasons: list[str] = []
    source = provider.get("source", {})
    license_doc = provider.get("license", {})
    runtime = provider.get("runtime", {})
    evidence = provider.get("evidence", {})
    caps = provider.get("capabilities", {})
    precision = provider.get("precision_contract", {})
    resources = provider.get("resource_profile", {})

    if provider.get("lifecycle_status") not in _EXECUTABLE:
        reasons.append("PROVIDER_LIFECYCLE_NOT_VERIFIED")
    if license_doc.get("review_status") != "REVIEWED_COMPATIBLE":
        reasons.append("LICENSE_NOT_CLEARED")
    if source.get("kind") not in {"UPSTREAM_REPOSITORY", "VENDORED_SOURCE"}:
        reasons.append("SOURCE_KIND_NOT_REPRODUCIBLE")
    for key in ("locator", "revision", "digest"):
        if not source.get(key):
            reasons.append(f"SOURCE_{key.upper()}_MISSING")
    if source.get("revision") and not _COMMIT.fullmatch(str(source["revision"])):
        reasons.append("SOURCE_REVISION_NOT_IMMUTABLE_COMMIT")
    if source.get("digest") and not _SHA256.fullmatch(str(source["digest"])):
        reasons.append("SOURCE_DIGEST_NOT_SHA256")
    if runtime.get("execution_ready") is not True or provider.get("execution_enabled") is not True:
        reasons.append("EXECUTION_NOT_ENABLED_OR_READY")
    if runtime.get("isolation") in {None, "NOT_DECLARED"}:
        reasons.append("RUNTIME_ISOLATION_NOT_DECLARED")
    for key in _EVIDENCE:
        if evidence.get(key) != "PASS":
            reasons.append(f"EVIDENCE_{key.upper()}_NOT_PASS")

    if request.mode_id not in provider.get("supported_mode_ids", []):
        reasons.append("MODE_NOT_SUPPORTED")
    mode_caps = mode.get("capabilities", {})
    if request.operation not in mode_caps.get("operations", []):
        reasons.append("MODE_OPERATION_NOT_DECLARED")
    if request.input_definition_kind not in mode.get("definition_kinds", []):
        reasons.append("MODE_INPUT_DEFINITION_KIND_NOT_DECLARED")
    if request.output_representation_kind not in mode.get("derived_representation_kinds", []):
        reasons.append("MODE_OUTPUT_REPRESENTATION_KIND_NOT_DECLARED")
    if request.operation not in caps.get("operations", []):
        reasons.append("OPERATION_NOT_SUPPORTED")
    if request.input_definition_kind not in caps.get("input_definition_kinds", []):
        reasons.append("INPUT_DEFINITION_KIND_NOT_SUPPORTED")
    if request.output_representation_kind not in caps.get("output_representation_kinds", []):
        reasons.append("OUTPUT_REPRESENTATION_KIND_NOT_SUPPORTED")

    predicate = precision.get("predicate_precision", "UNKNOWN")
    construction = precision.get("construction_precision", "UNKNOWN")
    if predicate not in _PREDICATE.get(request.required_predicate_precision, set()):
        reasons.append("PREDICATE_PRECISION_INSUFFICIENT")
    if construction not in _CONSTRUCTION.get(request.required_construction_precision, set()):
        reasons.append("CONSTRUCTION_PRECISION_INSUFFICIENT")
    mode_precision = mode.get("precision_contract", {})
    digits = max(request.minimum_fractional_digits, int(mode_precision.get("fractional_digits_preservation_target", 0)))
    if precision.get("fractional_digits_preservation_target", -1) < digits:
        reasons.append("DECIMAL_PRESERVATION_TARGET_INSUFFICIENT")
    if request.preserve_source_decimal_lexeme and precision.get("preserve_source_decimal_lexeme") is not True:
        reasons.append("SOURCE_DECIMAL_LEXEME_NOT_PRESERVED")
    if request.preserve_source_decimal_lexeme:
        storage = set(precision.get("coordinate_storage", []))
        if not storage.intersection({"DECIMAL_STRING", "FIXED_POINT_INTEGER", "ARBITRARY_INTEGER", "RATIONAL", "EXACT_NUMBER"}):
            reasons.append("SOURCE_COORDINATE_STORAGE_CANNOT_PRESERVE_LEXEME")
    if precision.get("rounding_policy") != "EXPLICIT_ONLY":
        reasons.append("ROUNDING_POLICY_NOT_EXPLICIT_ONLY")
    if precision.get("approximation_error_bound_required") is not True:
        reasons.append("APPROXIMATION_ERROR_BOUND_NOT_REQUIRED")
    if precision.get("tolerance_policy") not in {"PER_OPERATION", "PER_GEOMETRY_CLASS"}:
        reasons.append("TOLERANCE_POLICY_TOO_BROAD")

    if request.maximum_peak_ram_mb is not None:
        peak = resources.get("peak_ram_mb")
        if resources.get("resource_measurement_state") != "BENCHMARKED" or not isinstance(peak, int):
            reasons.append("RESOURCE_PROFILE_NOT_BENCHMARKED")
        elif peak > request.maximum_peak_ram_mb:
            reasons.append("RAM_BUDGET_EXCEEDED")
    if not request.gpu_available and resources.get("gpu_profile") == "REQUIRED":
        reasons.append("GPU_REQUIRED_BUT_UNAVAILABLE")
    return reasons


def resolve(registry: ModeRegistry, request: ResolutionRequest) -> Resolution:
    mode = registry.get_mode(request.mode_id)
    if mode is None:
        return Resolution("BLOCKED", request.mode_id, None, (), (), ("UNKNOWN_MODE",))

    global_reasons: list[str] = []
    if mode.get("lifecycle_status") not in _MODE_EXECUTABLE:
        global_reasons.append("MODE_LIFECYCLE_NOT_EXECUTABLE")
    binding = mode.get("provider_binding", {})
    if binding.get("status") not in {"VERIFIED", "HOST_VERIFIED"}:
        global_reasons.append("MODE_PROVIDER_BINDING_NOT_VERIFIED")

    decisions = tuple(
        ProviderDecision(str(p.get("provider_id", "")), not bool(why), tuple(why))
        for p in sorted(registry.providers_for_mode(request.mode_id), key=lambda p: str(p.get("provider_id", "")))
        for why in [_provider_reasons(mode, p, request)]
    )
    eligible = tuple(d.provider_id for d in decisions if d.eligible)
    if request.explicit_provider_id is not None:
        if request.explicit_provider_id not in eligible:
            global_reasons.append("EXPLICIT_PROVIDER_NOT_ELIGIBLE")
        else:
            eligible = (request.explicit_provider_id,)

    is_hybrid = mode.get("mode_class") == "MULTI_REPRESENTATION"
    hybrid_ready = len(eligible) >= 2
    if is_hybrid and not hybrid_ready:
        global_reasons.append("HYBRID_REQUIRES_TWO_ELIGIBLE_PROVIDERS")

    if eligible and not global_reasons:
        def ranking(provider_id: str) -> tuple[int, str]:
            peak = registry.providers[provider_id].get("resource_profile", {}).get("peak_ram_mb")
            return (peak if isinstance(peak, int) else 2**31 - 1, provider_id)
        return Resolution("RESOLVED", request.mode_id, min(eligible, key=ranking), eligible, decisions, (), hybrid_ready)

    if not eligible and not global_reasons:
        global_reasons.append("NO_ELIGIBLE_PROVIDER")
    return Resolution("BLOCKED", request.mode_id, None, eligible, decisions, tuple(global_reasons), hybrid_ready)
