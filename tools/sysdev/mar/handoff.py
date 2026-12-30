# SPDX-License-Identifier: Apache-2.0
"""Non-executable HSO review packet builder; contains no connector or dispatch path."""
from __future__ import annotations
from typing import Any, Mapping
from .canonical import object_digest
from .preflight import validate_migration_plan


def build_hso_review_packet(plan: Mapping[str, Any]) -> dict[str, Any]:
    validate_migration_plan(plan)
    if plan.get("execution_mode") != "PLAN_ONLY":
        raise ValueError("MAR may hand off PLAN_ONLY artifacts only")
    if (plan.get("dispatch_allowed") is not False or plan.get("execution_authorized") is not False
            or plan.get("action_id") is not None or plan.get("authorization_reference_id") is not None):
        raise ValueError("MAR plan violates the no-Action/no-authorization/no-dispatch boundary")
    if plan.get("decision") not in {"ELIGIBLE_FOR_HSO_REVIEW","BLOCKED","DENIED","READY_FOR_DRY_RUN"}:
        raise ValueError("unknown MAR preflight decision")
    packet = {"schema_version":"0.1.0","packet_type":"HSO_REVIEW_ONLY","plan_id":plan.get("plan_id"),
        "plan_digest":plan.get("plan_digest"),"requested_decision":"REVIEW_ONLY","mar_preflight_decision":plan.get("decision"),
        "source_refs":plan.get("source_refs",[]),"target_ref":plan.get("target_ref"),"scope_digest":plan.get("scope_digest"),
        "hard_blockers":plan.get("hard_blockers",[]),"warnings":plan.get("warnings",[]),
        "verification_requirements":plan.get("verification_requirements",[]),"recovery_constraints":plan.get("recovery_constraints",[]),
        "execution_authority":"HSO/HACP","canonical_action_id":None,"authorization_requested":False,
        "execution_authorized":False,"dispatch_allowed":False,"external_side_effects":False,
        "note":"HSO review only. HSO must independently evaluate policy, source freshness, approvals, and Action lifecycle requirements."}
    packet["packet_digest"] = object_digest(packet)
    return packet
