# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections import defaultdict, deque
from .models import PlanningPlan


def affected_tasks(plan: PlanningPlan, changed_requirement_ids: set[str]) -> tuple[str, ...]:
    """Return directly affected tasks plus all downstream dependants.

    This is an impact proposal only. It does not mutate task status or project data.
    """
    direct = {t.task_id for t in plan.tasks if changed_requirement_ids.intersection(t.requirement_ids)}
    children: dict[str, list[str]] = defaultdict(list)
    for task in plan.tasks:
        for predecessor in task.predecessors:
            children[predecessor].append(task.task_id)
    seen = set(direct)
    queue = deque(direct)
    while queue:
        current = queue.popleft()
        for child in children[current]:
            if child not in seen:
                seen.add(child)
                queue.append(child)
    return tuple(sorted(seen))
