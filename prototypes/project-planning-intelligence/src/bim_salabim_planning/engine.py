# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from .change_impact import affected_tasks
from .models import CostLine, PlanningPlan, ProjectBrief, ResourceCapacity, ResourceAssessment, CostEstimate, ScheduleResult
from .planner import build_wt01_plan
from .schedule import calculate_schedule
from .resources import assess_resources
from .costs import estimate_cost


class BriefToProjectPlanningEngine:
    """Deterministic planning core behind an AIIL-provided typed interpretation."""

    def compile(
        self,
        brief: ProjectBrief,
        *,
        included_stages: set[str] | None = None,
        requirement_to_stages: dict[str, set[str]] | None = None,
    ) -> PlanningPlan:
        return build_wt01_plan(
            brief,
            included_stages=included_stages,
            requirement_to_stages=requirement_to_stages,
        )

    def schedule(self, plan: PlanningPlan) -> ScheduleResult:
        return calculate_schedule(plan.tasks)

    def assess_resources(self, plan: PlanningPlan, schedule: ScheduleResult,
                         capacities: tuple[ResourceCapacity, ...] | list[ResourceCapacity]) -> ResourceAssessment:
        return assess_resources(plan.tasks, schedule, capacities)

    def estimate_cost(self, lines: tuple[CostLine, ...] | list[CostLine], *, currency: str,
                      region: str | None = None) -> CostEstimate:
        return estimate_cost(lines, expected_currency=currency, expected_region=region)

    def impact_of_requirement_change(self, plan: PlanningPlan, changed_requirement_ids: set[str]) -> tuple[str, ...]:
        return affected_tasks(plan, changed_requirement_ids)
