# SPDX-License-Identifier: Apache-2.0
"""UMMA registry, resolver and BIM lineage reference prototype."""

from .registry import ModeRegistry, RegistryError
from .resolver import Resolution, ResolutionRequest, resolve
from .identity import (
    BimObjectState, GeometryRepresentationRecord, ProposedGeometryEdit,
    RepresentationSelection, parameter_lexeme_digest, propose_edit_switch,
    validate_representation_lineage, view_switch,
)

__all__ = [
    "ModeRegistry", "RegistryError", "Resolution", "ResolutionRequest", "resolve",
    "BimObjectState", "GeometryRepresentationRecord", "ProposedGeometryEdit",
    "RepresentationSelection", "parameter_lexeme_digest", "propose_edit_switch",
    "validate_representation_lineage", "view_switch",
]
