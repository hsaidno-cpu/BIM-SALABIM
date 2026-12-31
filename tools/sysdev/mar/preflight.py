# SPDX-License-Identifier: Apache-2.0
"""Dependency planning and fail-closed preflight; never authorizes execution."""
from __future__ import annotations
import heapq
from typing import Any, Mapping
from .canonical import object_digest
from .contracts import validate_contract
from .evidence import build_evidence_envelope
from .profiles import get_profile, validate_profile_inputs


class PreflightError(ValueError):
    """A migration plan is malformed or cannot be evaluated safely."""


def topological_order(nodes: list[dict[str, Any]], edges: list[dict[str, Any]]) -> list[str]:
    required_node_fields = ("node_id", "node_type", "target_ref", "operation_intent", "precondition_refs", "verification_refs")
    for index, node in enumerate(nodes):
        if not isinstance(node, dict) or any(key not in node for key in required_node_fields):
            raise PreflightError(f"dependency node {index} lacks required identity, target, intent, or verification fields")
    identifiers = [node.get("node_id") for node in nodes]
    if any(not isinstance(item, str) or not item for item in identifiers):
        raise PreflightError("every dependency node requires a nonempty node_id")
    if len(set(identifiers)) != len(identifiers):
        raise PreflightError("dependency graph contains duplicate node IDs")
    known = set(identifiers)
    adjacency = {item: set() for item in known}
    indegree = {item: 0 for item in known}
    allowed_relations = {"REQUIRES", "MUST_PRECEDE", "DATA_DEPENDENCY", "SCHEMA_COMPATIBILITY", "SOURCE_PROVENANCE", "VERIFICATION_DEPENDENCY"}
    for edge in edges:
        source, target = edge.get("from"), edge.get("to")
        if source not in known or target not in known:
            raise PreflightError("dependency edge references a missing node")
        if source == target:
            raise PreflightError("dependency graph contains a self-cycle")
        if edge.get("relation") not in allowed_relations:
            raise PreflightError("dependency edge must declare a recognized relation type")
        evidenced = bool(edge.get("evidence_refs"))
        declared_assumption = bool(edge.get("assumption_reason")) and edge.get("relation_basis") == "ASSUMPTION"
        if not evidenced and not declared_assumption:
            raise PreflightError("dependency edges require evidence_refs or an explicit assumption_reason")
        if target not in adjacency[source]:
            adjacency[source].add(target)
            indegree[target] += 1
    ready = [item for item, count in indegree.items() if count == 0]
    heapq.heapify(ready)
    ordered = []
    while ready:
        item = heapq.heappop(ready)
        ordered.append(item)
        for target in sorted(adjacency[item]):
            indegree[target] -= 1
            if indegree[target] == 0:
                heapq.heappush(ready, target)
    if len(ordered) != len(known):
        cyclic = sorted(item for item, count in indegree.items() if count > 0)
        raise PreflightError("dependency graph contains a cycle involving: " + ", ".join(cyclic))
    return ordered


def decide_preflight(checks: list[dict[str, Any]], *, policy_denied: bool = False,
                     request_dry_run: bool = False, dry_run_isolated: bool = False) -> dict[str, Any]:
    if policy_denied:
        decision, rationale = "DENIED", "A declared policy prohibition prevents this plan from being eligible."
    else:
        invalid = [item for item in checks if item.get("mandatory", True) and item.get("status") != "PASS"]
        if invalid:
            decision, rationale = "BLOCKED", "A mandatory check is FAIL, BLOCKED, NOT_RUN, or UNKNOWN."
        elif request_dry_run and not dry_run_isolated:
            decision, rationale = "BLOCKED", "Dry-run requested without proof of synthetic-only isolation and no external side effects."
        elif request_dry_run:
            decision, rationale = "READY_FOR_DRY_RUN", "Mandatory checks pass for synthetic-only isolated dry-run; no external target mutation is permitted."
        else:
            decision, rationale = "ELIGIBLE_FOR_HSO_REVIEW", "Technical preconditions pass for HSO review only; this is not authorization."
    return {"decision": decision, "rationale": rationale, "authorization_granted": False,
            "dispatch_allowed": False, "canonical_action_created": False}


def validate_migration_plan(plan: Mapping[str, Any]) -> None:
    """Validate schema plus fail-closed and no-authority invariants."""
    validate_contract("migration_plan", dict(plan))
    checks = list(plan.get("checks", []))
    for item in checks:
        validate_contract("preflight_check", item)
    if plan.get("dispatch_allowed") is not False or plan.get("execution_authorized") is not False:
        raise PreflightError("MAR migration plans are never executable or dispatchable")
    if plan.get("action_id") is not None or plan.get("authorization_reference_id") is not None:
        raise PreflightError("MAR must not author an HSO Action ID or authorization reference")
    blockers = [item for item in checks if item.get("mandatory", True) and item.get("status") != "PASS"]
    expected_blockers = sorted(item["check_id"] for item in blockers)
    if sorted(plan.get("hard_blockers", [])) != expected_blockers:
        raise PreflightError("hard_blockers does not match mandatory check outcomes")
    expected_warnings = sorted(item["check_id"] for item in checks if not item.get("mandatory", True) and item.get("status") != "PASS")
    if sorted(plan.get("warnings", [])) != expected_warnings:
        raise PreflightError("warnings does not match optional check outcomes")
    decision = plan.get("decision")
    graph = plan.get("dependency_graph", {})
    try:
        recomputed_order = topological_order(list(graph.get("nodes", [])), list(graph.get("edges", [])))
    except PreflightError:
        if graph.get("acyclic") is not False or graph.get("ordered_node_ids") != []:
            raise PreflightError("dependency graph state/order does not truthfully represent a blocked graph")
    else:
        if graph.get("acyclic") is not True or graph.get("ordered_node_ids") != recomputed_order:
            raise PreflightError("dependency graph order is not the deterministic topological order for this graph")
    if plan.get("scope_digest") != object_digest(plan.get("scope", {})):
        raise PreflightError("scope_digest does not match the plan scope")
    decision_profile = plan.get("profile_id")
    profile = get_profile(str(decision_profile))
    by_id = {item.get("check_id"): item for item in checks}
    missing_profile = set(profile.get("mandatory_checks", [])) - set(by_id)
    downgraded_profile = {key for key in profile.get("mandatory_checks", []) if key in by_id and by_id[key].get("mandatory") is not True}
    if decision in {"ELIGIBLE_FOR_HSO_REVIEW", "READY_FOR_DRY_RUN"} and (missing_profile or downgraded_profile):
        raise PreflightError("positive preflight decision lacks mandatory profile checks")
    if decision in {"ELIGIBLE_FOR_HSO_REVIEW", "READY_FOR_DRY_RUN"} and blockers:
        raise PreflightError("positive preflight decision conflicts with mandatory blockers")
    target = plan.get("target_ref", {})
    if plan.get("profile_id") == "SOURCE_MIGRATION":
        object_format = target.get("object_format")
        expected_length = 40 if object_format == "sha1" else 64 if object_format == "sha256" else 0
        import re
        if (not expected_length or not re.fullmatch(r"[a-f0-9]{%d}" % expected_length, str(target.get("commit_sha", "")))
                or not re.fullmatch(r"[a-f0-9]{%d}" % expected_length, str(target.get("tree_sha", "")))):
            raise PreflightError("source migration plan is not bound to full exact commit/tree SHAs and object format")
    elif not (target.get("target_id") and target.get("revision_id")):
        raise PreflightError("non-source migration plan is missing stable target identity/revision")
    if plan.get("decision") == "READY_FOR_DRY_RUN":
        isolation = plan.get("dry_run_isolation")
        if not isinstance(isolation, dict) or isolation.get("environment") != "SYNTHETIC_ONLY" or isolation.get("external_side_effects") is not False:
            raise PreflightError("READY_FOR_DRY_RUN requires synthetic-only isolation and external_side_effects=false")
    if decision == "ELIGIBLE_FOR_HSO_REVIEW" and plan.get("execution_mode") != "PLAN_ONLY":
        raise PreflightError("HSO review eligibility is plan-only and non-authorizing")
    expected_digest = object_digest({key: value for key, value in plan.items() if key not in {"plan_digest", "evidence"}})
    if plan.get("plan_digest") != expected_digest:
        raise PreflightError("migration plan digest does not match its immutable plan content")
    target = plan.get("target_ref", {})
    freshness = plan.get("freshness_bindings", {})
    if freshness.get("target_revision_digest") != object_digest(target):
        raise PreflightError("target revision freshness binding does not match target_ref")
    if freshness.get("scope_digest") != plan.get("scope_digest"):
        raise PreflightError("scope freshness binding does not match plan scope digest")
    if freshness.get("source_refs") != plan.get("source_refs") or freshness.get("profile_id") != plan.get("profile_id"):
        raise PreflightError("source/profile freshness bindings do not match the plan")
    for digest_name in ("target_revision_digest", "profile_inputs_digest", "toolchain_digest"):
        if not isinstance(freshness.get(digest_name), str) or not freshness[digest_name].startswith("sha256:"):
            raise PreflightError(f"{digest_name} freshness binding is missing")


def compile_migration_plan(spec: Mapping[str, Any]) -> dict[str, Any]:
    """Compile a PLAN_ONLY package bound to immutable source and target references."""
    required = ("plan_id", "profile_id", "source_refs", "target_ref", "scope", "nodes", "edges", "checks")
    missing = [name for name in required if name not in spec]
    if missing:
        raise PreflightError("plan input missing: " + ", ".join(missing))
    if spec["profile_id"] not in {"SOURCE_MIGRATION", "PACKAGE_SKILL_MIGRATION", "DATABASE_SCHEMA_MIGRATION", "HOST_RUNTIME_MIGRATION"}:
        raise PreflightError("unsupported migration profile")
    if not isinstance(spec["source_refs"], list) or not spec["source_refs"]:
        raise PreflightError("source_refs must be nonempty")
    if not isinstance(spec["scope"], dict) or not spec["scope"].get("included"):
        raise PreflightError("scope must include a nonempty included set")
    target = spec["target_ref"]
    if not isinstance(target, dict):
        raise PreflightError("target_ref must be an object with a stable target identity and immutable revision")
    if spec["profile_id"] == "SOURCE_MIGRATION":
        if not all(target.get(key) for key in ("repository_id", "commit_sha", "tree_sha", "object_format")):
            raise PreflightError("SOURCE_MIGRATION target_ref requires repository_id, exact commit_sha, tree_sha, and object_format")
        expected_length = 40 if target.get("object_format") == "sha1" else 64 if target.get("object_format") == "sha256" else 0
        if not expected_length or len(str(target.get("commit_sha", ""))) != expected_length or len(str(target.get("tree_sha", ""))) != expected_length:
            raise PreflightError("SOURCE_MIGRATION target SHA lengths must match the declared Git object format")
    elif not (target.get("target_id") and target.get("revision_id")):
        raise PreflightError("non-source migration target_ref requires stable target_id and immutable revision_id")
    missing_profile_inputs = validate_profile_inputs(spec["profile_id"], spec.get("profile_inputs"))
    if missing_profile_inputs:
        raise PreflightError("profile prerequisites missing: " + ", ".join(missing_profile_inputs))
    checks = list(spec["checks"])
    if not checks or not any(item.get("mandatory", True) for item in checks):
        raise PreflightError("preflight requires at least one mandatory check; empty check sets cannot become ready")
    identifiers = [item.get("check_id") for item in checks]
    if len(identifiers) != len(set(identifiers)):
        raise PreflightError("preflight check IDs must be unique")
    reserved_ids = {"PROFILE_CHECKS_MISSING", "DEPENDENCY_GRAPH", "DRY_RUN_ISOLATION"}
    if reserved_ids.intersection(str(item) for item in identifiers):
        raise PreflightError("PROFILE_CHECKS_MISSING, DEPENDENCY_GRAPH, and DRY_RUN_ISOLATION are reserved MAR-generated check IDs")
    for check in checks:
        validate_contract("preflight_check", check)
        if check.get("status") == "PASS" and not (check.get("evidence_refs") or check.get("evaluated_source_refs")):
            raise PreflightError(f"PASS check {check.get('check_id')} must reference evidence or evaluated source inputs")
    profile = get_profile(spec["profile_id"])
    by_check_id = {str(item.get("check_id")): item for item in checks}
    profile_check_ids = set(profile.get("mandatory_checks", []))
    missing_profile_checks = sorted(profile_check_ids - set(by_check_id))
    downgraded_profile_checks = sorted(check_id for check_id in profile_check_ids
                                       if check_id in by_check_id and by_check_id[check_id].get("mandatory") is not True)
    if missing_profile_checks or downgraded_profile_checks:
        details = []
        if missing_profile_checks:
            details.append("missing: " + ", ".join(missing_profile_checks))
        if downgraded_profile_checks:
            details.append("declared optional: " + ", ".join(downgraded_profile_checks))
        if "PROFILE_CHECKS_MISSING" in by_check_id:
            raise PreflightError("PROFILE_CHECKS_MISSING is a reserved MAR-generated check ID")
        checks.append({"schema_version": "0.1.0", "check_id": "PROFILE_CHECKS_MISSING", "check_name": "Profile mandatory check coverage",
            "status": "BLOCKED", "mandatory": True, "evidence_refs": [], "evaluated_source_refs": list(spec["source_refs"]),
            "reason": "Profile mandatory checks are not correctly represented: " + "; ".join(details),
            "evaluated_at": str(spec.get("evaluated_at", "UNKNOWN"))})
    graph_error = None
    try:
        order = topological_order(list(spec["nodes"]), list(spec["edges"]))
    except PreflightError as exc:
        graph_error, order = str(exc), []
        checks.append({"schema_version": "0.1.0", "check_id": "DEPENDENCY_GRAPH", "check_name": "Dependency graph validity",
            "status": "BLOCKED", "mandatory": True, "evidence_refs": [], "evaluated_source_refs": list(spec["source_refs"]),
            "reason": graph_error, "evaluated_at": str(spec.get("evaluated_at", "UNKNOWN"))})
    if "policy_denied" in spec and not isinstance(spec["policy_denied"], bool):
        raise PreflightError("policy_denied must be boolean")
    if "request_dry_run" in spec and not isinstance(spec["request_dry_run"], bool):
        raise PreflightError("request_dry_run must be boolean")
    dry_run_requested = spec.get("request_dry_run", False)
    dry_run_isolated = spec.get("dry_run_environment") == "SYNTHETIC_ONLY" and spec.get("external_side_effects") is False
    if dry_run_requested and not dry_run_isolated:
        checks.append({"schema_version": "0.1.0", "check_id": "DRY_RUN_ISOLATION", "check_name": "Synthetic-only dry-run isolation",
            "status": "BLOCKED", "mandatory": True, "evidence_refs": [], "evaluated_source_refs": list(spec["source_refs"]),
            "reason": "Synthetic-only isolation and external_side_effects=false are required.",
            "evaluated_at": str(spec.get("evaluated_at", "UNKNOWN"))})
    decision = decide_preflight(checks, policy_denied=bool(spec.get("policy_denied", False)),
                                request_dry_run=dry_run_requested, dry_run_isolated=dry_run_isolated)
    scope_digest = object_digest(spec["scope"])
    plan = {
        "schema_version": "0.1.0", "plan_id": str(spec["plan_id"]), "profile_id": str(spec["profile_id"]),
        "source_refs": sorted(set(str(ref) for ref in spec["source_refs"])), "target_ref": target,
        "scope": spec["scope"], "scope_digest": scope_digest,
        "dependency_graph": {"nodes": list(spec["nodes"]), "edges": list(spec["edges"]), "ordered_node_ids": order, "acyclic": graph_error is None},
        "checks": checks, "decision": decision["decision"], "decision_rationale": decision["rationale"],
        "dry_run_isolation": ({"environment": "SYNTHETIC_ONLY", "external_side_effects": False}
                               if decision["decision"] == "READY_FOR_DRY_RUN" else None),
        "hard_blockers": [item["check_id"] for item in checks if item.get("mandatory", True) and item.get("status") != "PASS"],
        "warnings": [item["check_id"] for item in checks if not item.get("mandatory", True) and item.get("status") != "PASS"],
        "execution_mode": "PLAN_ONLY", "execution_authority": "HSO/HACP", "action_id": None,
        "dispatch_allowed": False, "execution_authorized": False, "authorization_reference_id": None,
        "verification_requirements": list(spec.get("verification_requirements", [])),
        "recovery_constraints": list(spec.get("recovery_constraints", [])),
        "freshness_bindings": {"source_refs": sorted(set(str(ref) for ref in spec["source_refs"])),
            "target_revision_digest": object_digest(target), "scope_digest": scope_digest,
            "profile_id": str(spec["profile_id"]), "profile_inputs_digest": object_digest(spec.get("profile_inputs", {})),
            "toolchain_digest": object_digest(spec.get("toolchain", []))},
        "toolchain": list(spec.get("toolchain", [])), "limitations": list(spec.get("limitations", [])),
    }
    plan["plan_digest"] = object_digest(plan)
    validate_migration_plan(plan)
    plan["evidence"] = build_evidence_envelope(analysis_type="MIGRATION_PREFLIGHT", input_refs=plan["source_refs"],
        result_payload=plan, execution_mode="PLAN_ONLY", repository_refs=[], scope=spec["scope"],
        toolchain=list(spec.get("toolchain", [])), limitations=plan["limitations"])
    return plan


def check_plan_freshness(plan: Mapping[str, Any], current: Mapping[str, Any]) -> dict[str, Any]:
    expected = plan.get("freshness_bindings", {})
    changed = sorted(key for key, value in expected.items() if current.get(key) != value)
    return {"status": "FRESH" if not changed else "STALE", "changed_bindings": changed,
            "plan_digest": plan.get("plan_digest"), "execution_authorized": False}
