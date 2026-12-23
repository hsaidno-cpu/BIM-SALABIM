# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from hashlib import sha256
import json
from .graph import topological_order
from .models import Milestone, PlanStatus, PlanningPlan, PlanningTask, ProjectBrief

WT01_TEMPLATE_ID = "WT-01"
WT01_TEMPLATE_VERSION = "0.1.0"

# This starter map follows the user-provided WT-01 lifecycle. It is a scope
# candidate, not proof that every phase belongs to a project's MVP.
_STAGES = (
    ("S00", "Brief, brainstorming and discovery", "Project brief; requirements; option log; design questions", (), "Project setup"),
    ("S01", "Research, site and design basis", "Site/context package; design-basis register; applicability draft", ("S00",), "Project research"),
    ("S02", "Sketching and concept exploration", "Sketches; diagrams; massing; concept options", ("S01",), "Architecture"),
    ("S03", "Space planning and simple modeling", "Space program; grids; levels; zones; conceptual model", ("S02",), "Architecture"),
    ("S04", "Detailed architectural modeling", "Detailed architectural model; views; schedules", ("S03",), "Architecture"),
    ("S05", "Structural engineering and civil works", "Structural/civil models; calculations or reports where in scope", ("S04",), "Structural/Civil"),
    ("S06", "MEP systems", "MEP models; diagrams; equipment schedules", ("S04",), "MEP"),
    ("S07", "Interior and exterior development", "Interior/exterior models; finishes; landscape schedules", ("S04",), "Interior/Exterior"),
    ("S08", "Federated model and interdisciplinary coordination", "Federated model; clash/clearance and issue reports", ("S05", "S06", "S07"), "Coordination"),
    ("S09", "Construction drawings and documentation", "Plans; elevations; sections; details; sheets", ("S08",), "Documentation"),
    ("S10", "Quantity takeoff, BOQ and cost", "Quantity schedules; BOQ/RAB; cost analysis", ("S04", "S09"), "Quantity/Cost"),
    ("S11", "Standards, specification and quality assurance", "Applicability matrix; check reports; deviations; QA record", ("S01", "S04", "S08", "S09", "S10"), "Standards/QA"),
    ("S12", "Package generation and delivery", "Delivery package and manifest", ("S09", "S10", "S11"), "Delivery"),
    ("S13", "Revision, as-built and handover", "Change-impact report; as-built set; asset/handover register", ("S12",), "Handover"),
)


def build_wt01_plan(brief: ProjectBrief, included_stages: set[str] | None = None,
                    requirement_to_stages: dict[str, set[str]] | None = None) -> PlanningPlan:
    """Create a traceable WBS/workflow skeleton from a normalized brief.

    Stages remain UNCONFIRMED unless the project owner explicitly selects them.
    Durations, costs and resources are deliberately not fabricated.
    """
    included_stages = included_stages or set()
    requirement_to_stages = requirement_to_stages or {}
    known_stages = {row[0] for row in _STAGES}
    unknown_stages = included_stages.difference(known_stages)
    if unknown_stages:
        raise ValueError(f"Unknown WT-01 stages: {', '.join(sorted(unknown_stages))}")
    known_requirements = {req.requirement_id for req in brief.requirements}
    unknown_requirements = set(requirement_to_stages).difference(known_requirements)
    if unknown_requirements:
        raise ValueError(f"Unknown requirement IDs: {', '.join(sorted(unknown_requirements))}")
    for requirement_id, stage_ids in requirement_to_stages.items():
        invalid = set(stage_ids).difference(known_stages)
        if invalid:
            raise ValueError(f"Requirement {requirement_id} maps to unknown stage(s): {', '.join(sorted(invalid))}")
    tasks: list[PlanningTask] = []
    milestones: list[Milestone] = []
    for index, (stage_id, title, output, predecessors, discipline) in enumerate(_STAGES, start=1):
        scope = "IN_SCOPE" if stage_id in included_stages else "UNCONFIRMED"
        tasks.append(PlanningTask(
            task_id=f"{brief.project_id}:{brief.revision}:{stage_id}",
            wbs_code=f"{index}.0",
            title=title,
            stage_id=stage_id,
            discipline=discipline,
            scope_state=scope,
            status="PLANNED" if scope == "IN_SCOPE" else "NEEDS_SCOPE_DECISION",
            predecessors=tuple(f"{brief.project_id}:{brief.revision}:{p}" for p in predecessors),
            inputs=("Approved upstream outputs", "Applicable project requirements and constraints"),
            outputs=(output,),
            acceptance_criteria=(
                "Output is bound to project ID and revision.",
                "Inputs, assumptions, source references and exclusions are recorded.",
                "Applicable validation result and reviewer disposition are retained.",
            ),
            requirement_ids=tuple(sorted(req_id for req_id, stages in requirement_to_stages.items() if stage_id in stages)),
        ))
        milestones.append(Milestone(
            milestone_id=f"{brief.project_id}:{brief.revision}:{stage_id}:M",
            title=f"{stage_id} exit review",
            stage_id=stage_id,
            exit_criteria=("Stage deliverables exist", "Acceptance criteria are evaluated", "Open issues and residual risks are recorded"),
            evidence_required=("Source revision", "Deliverable digest", "Validation result", "Reviewer disposition"),
        ))
    unresolved = list(brief.missing_inputs)
    if not brief.location:
        unresolved.append("project location/site context")
    if not brief.jurisdiction:
        unresolved.append("project jurisdiction and authority")
    if not brief.currency:
        unresolved.append("budget currency")
    if not included_stages:
        unresolved.append("project-specific WT-01 stage scope")
    # Validate graph structure after the user selects the stages. An incomplete
    # scope is expected during intake and is not silently auto-approved.
    if included_stages:
        selected_tasks = [t for t in tasks if t.scope_state == "IN_SCOPE"]
        selected_ids = {t.task_id for t in selected_tasks}
        for task in selected_tasks:
            missing = [p for p in task.predecessors if p not in selected_ids]
            if missing:
                unresolved.append(f"{task.stage_id}: upstream scope not selected: {', '.join(missing)}")
        if not unresolved:
            topological_order(selected_tasks)
    status = PlanStatus.NEEDS_CLARIFICATION if unresolved else PlanStatus.READY_FOR_REVIEW
    return PlanningPlan(
        plan_id=f"{brief.project_id}:{brief.revision}:{WT01_TEMPLATE_VERSION}",
        project_id=brief.project_id,
        baseline_revision=brief.revision,
        template_id=WT01_TEMPLATE_ID,
        template_version=WT01_TEMPLATE_VERSION,
        status=status,
        tasks=tuple(tasks),
        milestones=tuple(milestones),
        unresolved_items=tuple(dict.fromkeys(unresolved)),
        notes=("WT-01 is a north-star workflow; stage inclusion is project-specific and requires review.",),
    )


def canonical_plan_digest(plan: PlanningPlan) -> str:
    payload = {
        "plan_id": plan.plan_id,
        "project_id": plan.project_id,
        "baseline_revision": plan.baseline_revision,
        "template_id": plan.template_id,
        "template_version": plan.template_version,
        "status": plan.status.value,
        "tasks": [
            {
                "task_id": t.task_id,
                "wbs_code": t.wbs_code,
                "title": t.title,
                "stage_id": t.stage_id,
                "scope_state": t.scope_state,
                "predecessors": list(t.predecessors),
                "outputs": list(t.outputs),
                "requirement_ids": list(t.requirement_ids),
            } for t in plan.tasks
        ],
        "unresolved_items": list(plan.unresolved_items),
    }
    return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
