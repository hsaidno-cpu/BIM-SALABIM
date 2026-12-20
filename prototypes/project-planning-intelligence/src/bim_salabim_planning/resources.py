# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from .models import PlanningTask, ResourceAssessment, ResourceCapacity, ScheduleResult


def assess_resources(tasks: tuple[PlanningTask, ...] | list[PlanningTask], schedule: ScheduleResult,
                     capacities: tuple[ResourceCapacity, ...] | list[ResourceCapacity]) -> ResourceAssessment:
    """Estimate peak concurrent demand; missing capacity stays UNKNOWN."""
    task_by_id = {t.task_id: t for t in tasks if t.scope_state == "IN_SCOPE"}
    entry_by_id = {e.task_id: e for e in schedule.entries}
    demands: dict[tuple[str, str], list[tuple[Decimal, int, Decimal]]] = defaultdict(list)
    for task_id, task in task_by_id.items():
        entry = entry_by_id[task_id]
        for need in task.resource_needs:
            demands[(need.resource_type, need.unit)].append((entry.earliest_start, 1, need.quantity))
            demands[(need.resource_type, need.unit)].append((entry.likely_finish, -1, need.quantity))
    capacity_map = {(c.resource_type, c.unit): c for c in capacities}
    missing: list[str] = []
    overloads: list[str] = []
    peaks: dict[str, Decimal] = {}
    for key, events in demands.items():
        resource_type, unit = key
        if key not in capacity_map:
            missing.append(f"{resource_type} ({unit})")
        active = Decimal("0")
        peak = Decimal("0")
        # End events (-1) precede start events (+1) at equal offsets.
        for _, sign, quantity in sorted(events, key=lambda e: (e[0], e[1])):
            active += quantity if sign > 0 else -quantity
            peak = max(peak, active)
        peaks[f"{resource_type} ({unit})"] = peak
        if key in capacity_map and peak > capacity_map[key].capacity:
            overloads.append(
                f"{resource_type}: peak {peak} {unit} exceeds capacity {capacity_map[key].capacity} {unit}"
            )
    status = "BLOCKED" if overloads else ("INCOMPLETE" if missing else "PASS_WITHIN_DECLARED_CAPACITY")
    return ResourceAssessment(status, peaks, tuple(sorted(missing)), tuple(overloads))
