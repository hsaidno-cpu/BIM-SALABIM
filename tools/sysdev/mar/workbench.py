# SPDX-License-Identifier: Apache-2.0
"""Read-only evidence workbench projection; no independent persistence or lifecycle."""
from __future__ import annotations
from typing import Any
from .canonical import object_digest
from .evidence import contains_secret_fields, redact_secrets


def build_workbench_projection(*, evidence_artifacts: list[dict[str, Any]], findings: list[dict[str, Any]] | None = None,
                                plans: list[dict[str, Any]] | None = None, hso_read_model_refs: list[str] | None = None) -> dict[str, Any]:
    evidence_ids = [item.get("evidence_id") for item in evidence_artifacts]
    if any(not item for item in evidence_ids) or len(evidence_ids) != len(set(evidence_ids)):
        raise ValueError("evidence artifacts require unique evidence_id values")
    projection = {"schema_version":"0.1.0","projection_type":"SYSDEV_MAR_EVIDENCE_READ_MODEL",
        "evidence_artifacts":sorted([redact_secrets(item) for item in evidence_artifacts],key=lambda item:item["evidence_id"]),
        "findings":sorted([redact_secrets(item) for item in (findings or [])],key=lambda item:item.get("failure_id","")),
        "plans":sorted([redact_secrets(item) for item in (plans or [])],key=lambda item:item.get("plan_id","")),
        "hso_read_model_refs":sorted(set(hso_read_model_refs or [])),
        "persistence_owner":"EXTERNAL_CANONICAL_SOURCES","owns_action_ledger":False,
        "owns_lifecycle_state":False,"can_write_hso_state":False,"projection_digest":None}
    if contains_secret_fields(projection):
        raise ValueError("workbench projection contains unredacted secret material")
    projection["projection_digest"] = object_digest(projection)
    return projection
