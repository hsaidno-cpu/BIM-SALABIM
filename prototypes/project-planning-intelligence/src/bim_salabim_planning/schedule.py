# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from decimal import Decimal
from .errors import PlanningIncompleteError
from .graph import topological_order
from .models import PlanningTask, ScheduleEntry, ScheduleResult


def calculate_schedule(tasks: tuple[PlanningTask, ...] | list[PlanningTask]) -> ScheduleResult:
    """Run deterministic CPM scenarios in relative working-day offsets.

    No calendar dates or commitments are generated. Every included task needs
    a sourced duration range. Resource calendars and holidays are separate work.
    """
    included = [t for t in tasks if t.scope_state == "IN_SCOPE"]
    if not included:
        raise PlanningIncompleteError("No tasks are explicitly marked IN_SCOPE")
    missing = [t.task_id for t in included if t.duration is None]
    if missing:
        raise PlanningIncompleteError("Missing duration range/basis for: " + ", ".join(missing))
    order = topological_order(included)
    by_id = {t.task_id: t for t in included}
    finishes: dict[str, dict[str, Decimal]] = {"minimum": {}, "likely": {}, "maximum": {}}
    starts: dict[str, Decimal] = {}
    critical_parent: dict[str, str | None] = {}
    for task_id in order:
        task = by_id[task_id]
        pred_ids = list(task.predecessors)
        if pred_ids:
            starts[task_id] = max(finishes["likely"][p] for p in pred_ids)
            critical_parent[task_id] = max(pred_ids, key=lambda p: finishes["likely"][p])
        else:
            starts[task_id] = Decimal("0")
            critical_parent[task_id] = None
        finishes["minimum"][task_id] = (max((finishes["minimum"][p] for p in pred_ids), default=Decimal("0")) + task.duration.minimum_days)
        finishes["likely"][task_id] = starts[task_id] + task.duration.likely_days
        finishes["maximum"][task_id] = (max((finishes["maximum"][p] for p in pred_ids), default=Decimal("0")) + task.duration.maximum_days)
    project_finish = max(finishes["likely"].values())
    critical_end = max(finishes["likely"], key=finishes["likely"].get)
    path: list[str] = []
    cursor: str | None = critical_end
    while cursor is not None:
        path.append(cursor)
        cursor = critical_parent[cursor]
    critical_path = tuple(reversed(path))
    entries = tuple(ScheduleEntry(
        task_id=task_id,
        earliest_start=starts[task_id],
        likely_finish=finishes["likely"][task_id],
        minimum_finish=finishes["minimum"][task_id],
        maximum_finish=finishes["maximum"][task_id],
        likely_duration=by_id[task_id].duration.likely_days,
        critical=task_id in critical_path,
    ) for task_id in order)
    return ScheduleResult(
        status="SCENARIO_ESTIMATE_NOT_COMMITTED",
        entries=entries,
        likely_project_duration_days=project_finish,
        minimum_project_duration_days=max(finishes["minimum"].values()),
        maximum_project_duration_days=max(finishes["maximum"].values()),
        critical_path=critical_path,
    )
