# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections import defaultdict
from .errors import DependencyError
from .models import PlanningTask


def topological_order(tasks: tuple[PlanningTask, ...] | list[PlanningTask]) -> tuple[str, ...]:
    by_id = {task.task_id: task for task in tasks}
    if len(by_id) != len(tasks):
        raise DependencyError("Duplicate task_id found")
    indegree = {task_id: 0 for task_id in by_id}
    children: dict[str, list[str]] = defaultdict(list)
    active = {task_id for task_id, task in by_id.items() if task.scope_state == "IN_SCOPE"}
    for task_id in active:
        for predecessor in by_id[task_id].predecessors:
            if predecessor not in by_id:
                raise DependencyError(f"{task_id} references unknown predecessor {predecessor}")
            if by_id[predecessor].scope_state != "IN_SCOPE":
                raise DependencyError(f"{task_id} depends on non-IN_SCOPE task {predecessor}")
            indegree[task_id] += 1
            children[predecessor].append(task_id)
    ready = sorted(task_id for task_id in active if indegree[task_id] == 0)
    result: list[str] = []
    while ready:
        task_id = ready.pop(0)
        result.append(task_id)
        for child in sorted(children[task_id]):
            indegree[child] -= 1
            if indegree[child] == 0:
                ready.append(child)
                ready.sort()
    if len(result) != len(active):
        remaining = sorted(active.difference(result))
        raise DependencyError(f"Dependency cycle detected among: {', '.join(remaining)}")
    return tuple(result)
