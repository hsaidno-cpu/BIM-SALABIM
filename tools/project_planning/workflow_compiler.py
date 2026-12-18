# SPDX-License-Identifier: Apache-2.0
"""Deterministic WT-01 planning proposal compiler.

This compiler consumes a normalized PBPD project record. It does not interpret
natural language, select a project's scope, invent durations, or approve a plan.
"""
from __future__ import annotations

from hashlib import sha256
import json
import math
from .reference_engine import PlanningValidationError, validate_and_schedule

TEMPLATE_ID = "WT-01"
TEMPLATE_VERSION = "0.1.0"

STAGES = (
    ("S00", "Brief, brainstorming and discovery", "Project brief, requirements, option log, design questions", (), "Project"),
    ("S01", "Research, site and design basis", "Site/context package, design basis, applicability draft", ("S00",), "Architecture"),
    ("S02", "Sketching and concept exploration", "Sketches, diagrams, massing and concept options", ("S01",), "Architecture"),
    ("S03", "Space planning and simple modeling", "Space program, grids, levels, zones and conceptual model", ("S02",), "Architecture"),
    ("S04", "Detailed architectural modeling", "Detailed architectural model, views and schedules", ("S03",), "Architecture"),
    ("S05", "Structural engineering and civil works", "Structural/civil models and scoped calculations or reports", ("S04",), "Structural/Civil"),
    ("S06", "MEP systems", "MEP models, diagrams and equipment schedules", ("S04",), "MEP"),
    ("S07", "Interior and exterior development", "Interior/exterior models, finishes and landscape schedules", ("S04",), "Interior/Exterior"),
    ("S08", "Federated model and interdisciplinary coordination", "Federated model, clash/clearance and issue reports", ("S05", "S06", "S07"), "Coordination"),
    ("S09", "Construction drawings and documentation", "Plans, elevations, sections, details and sheets", ("S08",), "Documentation"),
    ("S10", "Quantity takeoff, BOQ and cost", "Quantity schedules, BOQ/RAB and sourced cost analysis", ("S04", "S09"), "Quantity/Cost"),
    ("S11", "Standards, specification and quality assurance", "Applicability matrix, check reports, deviations and QA record", ("S01", "S04", "S08", "S09", "S10"), "Standards/QA"),
    ("S12", "Package generation and delivery", "Delivery package and manifest", ("S09", "S10", "S11"), "Delivery"),
    ("S13", "Revision, as-built and handover", "Change-impact report, as-built set and handover register", ("S12",), "Handover"),
)


def _stable_digest(value: dict) -> str:
    payload = {k: v for k, v in value.items() if k != "digest"}
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    return "sha256:" + sha256(raw.encode("utf-8")).hexdigest()


def compile_wt01_plan(
    project_record: dict,
    *,
    included_stages: set[str] | None = None,
    excluded_stages: set[str] | None = None,
    duration_estimates: dict[str, dict] | None = None,
    requirement_stage_map: dict[str, set[str]] | None = None,
) -> dict:
    """Compile a reviewable WT-01 planning baseline conforming to planning-baseline schema.

    All 14 stages are represented. Stages are IN_SCOPE only when explicitly
    selected, OUT_OF_SCOPE only when explicitly excluded, otherwise UNCONFIRMED.
    Every selected stage must have its prerequisites selected. Missing durations
    remain null; no calendar dates or schedule commitments are inferred.
    """
    if not isinstance(project_record, dict):
        raise PlanningValidationError("project_record must be an object")
    project_id = project_record.get("project_id")
    revision = project_record.get("project_revision")
    if not isinstance(project_id, str) or not project_id.strip():
        raise PlanningValidationError("project_id is required")
    if isinstance(revision, bool) or not isinstance(revision, int) or revision < 1:
        raise PlanningValidationError("project_revision must be a positive integer")

    known_stages = {row[0] for row in STAGES}
    included = set(included_stages or set())
    excluded = set(excluded_stages or set())
    if included.intersection(excluded):
        raise PlanningValidationError("a WT-01 stage cannot be both IN_SCOPE and OUT_OF_SCOPE")
    unknown = (included | excluded).difference(known_stages)
    if unknown:
        raise PlanningValidationError("unknown WT-01 stage(s): " + ", ".join(sorted(unknown)))

    requirement_ids = {
        item.get("requirement_id")
        for item in project_record.get("requirements", [])
        if isinstance(item, dict)
    }
    mapping = requirement_stage_map or {}
    for requirement_id, stage_ids in mapping.items():
        if requirement_id not in requirement_ids:
            raise PlanningValidationError(f"unknown requirement_id in stage mapping: {requirement_id}")
        invalid = set(stage_ids).difference(known_stages)
        if invalid:
            raise PlanningValidationError(f"unknown stage(s) for {requirement_id}: {', '.join(sorted(invalid))}")

    estimates = duration_estimates or {}
    for stage_id, estimate in estimates.items():
        if stage_id not in known_stages:
            raise PlanningValidationError(f"duration estimate references unknown stage: {stage_id}")
        if not isinstance(estimate, dict) or "duration_days" not in estimate or not estimate.get("source"):
            raise PlanningValidationError(f"{stage_id} duration requires duration_days and a traceable source")
        value = estimate["duration_days"]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)) or value < 0:
            raise PlanningValidationError(f"{stage_id} duration_days must be finite and non-negative")

    unresolved: list[str] = []
    if not included and not excluded:
        unresolved.append("Project-specific WT-01 stage scope has not been confirmed.")
    if not project_record.get("requirements"):
        unresolved.append("No project requirements have been recorded.")
    if not project_record.get("sources") and not project_record.get("brief_revision", {}).get("provenance"):
        unresolved.append("Brief/source provenance is incomplete.")

    task_ids = {stage_id: f"{project_id}:r{revision}:{stage_id}" for stage_id, *_ in STAGES}
    tasks = []
    for index, (stage_id, title, output, predecessors, discipline) in enumerate(STAGES, start=1):
        scope = (
            "IN_SCOPE" if stage_id in included
            else "OUT_OF_SCOPE" if stage_id in excluded
            else "UNCONFIRMED"
        )
        blocked_predecessors = [
            predecessor for predecessor in predecessors
            if predecessor not in included
        ] if scope == "IN_SCOPE" else []
        if scope == "IN_SCOPE" and blocked_predecessors:
            unresolved.append(
                f"{stage_id} is selected but prerequisite stage(s) are not IN_SCOPE: {', '.join(blocked_predecessors)}."
            )
        estimate = estimates.get(stage_id)
        duration = estimate["duration_days"] if estimate else None
        duration_source = estimate["source"] if estimate else None
        if scope == "IN_SCOPE" and duration is None:
            unresolved.append(f"{stage_id} has no source-backed duration estimate.")
        status = (
            "DEFERRED" if scope == "OUT_OF_SCOPE"
            else "BLOCKED" if scope == "UNCONFIRMED" or blocked_predecessors
            else "PLANNED"
        )
        tasks.append({
            "task_id": task_ids[stage_id],
            "wbs_code": f"{index}.0",
            "name": title,
            "wt01_stage": stage_id,
            "discipline": discipline,
            "scope_state": scope,
            "duration_days": duration,
            "duration_source": duration_source,
            "status": status,
            "dependencies": [
                {"predecessor_id": task_ids[p], "type": "FS", "lag_days": 0}
                for p in predecessors
            ],
            "required_inputs": ["Reviewed upstream outputs", "Applicable project requirements and constraints"],
            "expected_outputs": [output],
            "acceptance_criteria": [
                "Output is bound to project ID and revision.",
                "Source references, assumptions, exclusions and unresolved questions are recorded.",
                "Validation results and reviewer disposition are retained.",
            ],
            "requirement_ids": sorted(
                requirement_id for requirement_id, stage_ids in mapping.items()
                if stage_id in stage_ids
            ),
        })

    milestones = [{
        "milestone_id": f"{project_id}:r{revision}:{stage_id}:M",
        "name": f"{stage_id} exit review",
        "wt01_stage": stage_id,
        "target_date": None,
        "exit_criteria": [
            "Stage deliverables exist.",
            "Acceptance criteria are evaluated.",
            "Open issues and residual risks are recorded.",
            "Evidence and reviewer disposition are linked.",
        ],
    } for stage_id, *_ in STAGES]

    plan = {
        "schema_version": "0.1.0",
        "baseline_id": f"{project_id}:r{revision}:{TEMPLATE_ID}:{TEMPLATE_VERSION}",
        "project_id": project_id,
        "project_revision": revision,
        "template_id": TEMPLATE_ID,
        "template_version": TEMPLATE_VERSION,
        "status": "REVIEW_REQUIRED",
        "unresolved_items": list(dict.fromkeys(unresolved)),
        "tasks": tasks,
        "milestones": milestones,
        "resources": [],
        "assignments": [],
        "cost_lines": [],
    }
    plan["digest"] = _stable_digest(plan)
    return plan


def calculate_wt01_schedule(plan: dict) -> dict | None:
    """Calculate CPM only when every selected task and predecessor is ready.

    A missing duration or incomplete upstream scope returns None; callers must
    show the unresolved state instead of manufacturing a forecast.
    """
    selected = [task for task in plan.get("tasks", []) if task.get("scope_state") == "IN_SCOPE"]
    if not selected:
        return None
    selected_ids = {task["task_id"] for task in selected}
    if any(
        task.get("duration_days") is None
        or any(dep["predecessor_id"] not in selected_ids for dep in task.get("dependencies", []))
        for task in selected
    ):
        return None
    tasks = [{
        "task_id": task["task_id"],
        "duration_days": task["duration_days"],
        "dependencies": task["dependencies"],
    } for task in selected]
    return validate_and_schedule(tasks)
