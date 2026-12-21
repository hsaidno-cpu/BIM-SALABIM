# SPDX-License-Identifier: Apache-2.0
"""Metadata/lineage guards; this module does not generate or convert geometry."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import json
import re
from types import MappingProxyType
from typing import Mapping


_SHA = re.compile(r"^sha256:[0-9a-fA-F]{64}$")
_UUID4 = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-4[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$")


def parameter_lexeme_digest(parameters: Mapping[str, str]) -> str:
    """Hash exact decimal lexemes; preserve spelling and scale without float conversion."""
    if not parameters:
        raise ValueError("At least one source parameter is required")
    for name, value in parameters.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Parameter names must be non-empty strings")
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Parameter {name} must retain a non-empty source lexeme")
        try:
            number = Decimal(value)
        except InvalidOperation as exc:
            raise ValueError(f"Parameter {name} is not a valid decimal lexeme") from exc
        if not number.is_finite():
            raise ValueError(f"Parameter {name} must be finite")
    payload = json.dumps(dict(sorted(parameters.items())), ensure_ascii=False, separators=(",", ":"))
    return "sha256:" + sha256(payload.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class BimObjectState:
    element_id: str
    model_revision_id: str
    source_definition_ref: str
    parameters: Mapping[str, str]
    units_signature: str
    coordinate_system_id: str

    def __post_init__(self) -> None:
        if not _UUID4.fullmatch(self.element_id) or not _UUID4.fullmatch(self.model_revision_id):
            raise ValueError("element_id and model_revision_id must be UUIDv4 values")
        for name in ("source_definition_ref", "units_signature", "coordinate_system_id"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty")
        if not _SHA.fullmatch(self.units_signature):
            raise ValueError("units_signature must use sha256:<64 hex>")
        parameter_lexeme_digest(self.parameters)
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))

    @property
    def parameter_digest(self) -> str:
        return parameter_lexeme_digest(self.parameters)


@dataclass(frozen=True)
class GeometryRepresentationRecord:
    representation_id: str
    element_id: str
    model_revision_id: str
    source_definition_ref: str
    parameter_digest: str
    units_signature: str
    coordinate_system_id: str
    representation_kind: str
    geometry_adapter: str
    adapter_version: str
    payload_digest: str
    precision_tolerance_m: str
    approximation_error_bound_m: str | None = None
    derived_from_ref: str | None = None

    def __post_init__(self) -> None:
        for name in ("representation_id", "element_id", "model_revision_id"):
            if not _UUID4.fullmatch(getattr(self, name)):
                raise ValueError(f"{name} must be UUIDv4")
        if self.representation_kind not in {"PARAMETRIC", "CURVE", "SURFACE", "BREP", "TESSELLATION", "BOUNDING_BOX"}:
            raise ValueError(f"Unsupported representation_kind: {self.representation_kind}")
        if not _SHA.fullmatch(self.parameter_digest) or not _SHA.fullmatch(self.payload_digest):
            raise ValueError("parameter_digest and payload_digest must be SHA-256 digests")
        for name in (
            "source_definition_ref", "units_signature", "coordinate_system_id",
            "geometry_adapter", "adapter_version", "precision_tolerance_m",
        ):
            if not getattr(self, name).strip():
                raise ValueError(f"{name} must be non-empty")
        try:
            tolerance = Decimal(self.precision_tolerance_m)
        except InvalidOperation as exc:
            raise ValueError("precision_tolerance_m must be a decimal string") from exc
        if not tolerance.is_finite() or tolerance <= 0:
            raise ValueError("precision_tolerance_m must be finite and positive")
        if self.approximation_error_bound_m is not None:
            try:
                bound = Decimal(self.approximation_error_bound_m)
            except InvalidOperation as exc:
                raise ValueError("approximation_error_bound_m must be a decimal string") from exc
            if not bound.is_finite() or bound < 0:
                raise ValueError("approximation_error_bound_m must be finite and non-negative")


@dataclass(frozen=True)
class RepresentationSelection:
    element_id: str
    selected_representation_id: str
    object_state: BimObjectState


@dataclass(frozen=True)
class ProposedGeometryEdit:
    element_id: str
    base_model_revision_id: str
    source_definition_ref: str
    expected_parameter_digest: str
    proposed_parameters: Mapping[str, str]


def validate_representation_lineage(
    object_state: BimObjectState,
    representations: tuple[GeometryRepresentationRecord, ...] | list[GeometryRepresentationRecord],
) -> None:
    if not representations:
        raise ValueError("At least one geometry representation is required")
    seen: set[str] = set()
    for item in representations:
        if item.representation_id in seen:
            raise ValueError(f"Duplicate representation_id: {item.representation_id}")
        seen.add(item.representation_id)
        checks = (
            (item.element_id == object_state.element_id, "BIM element identity"),
            (item.model_revision_id == object_state.model_revision_id, "model revision"),
            (item.source_definition_ref == object_state.source_definition_ref, "canonical source definition"),
            (item.parameter_digest == object_state.parameter_digest, "exact source parameter lexemes"),
            (item.units_signature == object_state.units_signature, "unit contract"),
            (item.coordinate_system_id == object_state.coordinate_system_id, "coordinate system"),
        )
        for valid, label in checks:
            if not valid:
                raise ValueError(f"Representation changed or detached from {label}")
        if item.representation_kind == "TESSELLATION" and item.approximation_error_bound_m is None:
            raise ValueError("Tessellation requires an explicit approximation error bound")


def view_switch(object_state, representations, target_representation_id: str) -> RepresentationSelection:
    """Select an existing derivative without mutating source BIM state."""
    validate_representation_lineage(object_state, representations)
    target = next((r for r in representations if r.representation_id == target_representation_id), None)
    if target is None:
        raise ValueError(f"Unknown representation_id: {target_representation_id}")
    return RepresentationSelection(object_state.element_id, target.representation_id, object_state)


def propose_edit_switch(object_state: BimObjectState, parameter_patch: Mapping[str, str]) -> ProposedGeometryEdit:
    """Return a proposed parameter change set; do not mutate the source object."""
    if not parameter_patch:
        raise ValueError("parameter_patch must not be empty")
    proposed = dict(object_state.parameters)
    for name, value in parameter_patch.items():
        if not isinstance(name, str) or not name.strip() or not isinstance(value, str) or not value.strip():
            raise ValueError("Patch parameters require non-empty names and source decimal lexemes")
        proposed[name] = value
    parameter_lexeme_digest(proposed)
    return ProposedGeometryEdit(
        object_state.element_id, object_state.model_revision_id, object_state.source_definition_ref,
        object_state.parameter_digest, MappingProxyType(proposed),
    )
