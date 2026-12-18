# SPDX-License-Identifier: Apache-2.0
"""Read-only downstream change-impact tracing for a planning baseline."""
from __future__ import annotations

from collections import defaultdict, deque


def trace_requirement_change(plan: dict, changed_requirement_ids: set[str]) -> dict:
    """Return directly affected tasks and transitive downstream dependants.

    The function does not mutate plan status or deliverables. The caller must
    create a new revision and explicitly mark affected outputs stale.
    """
    tasks = plan.get("tasks", [])
    direct = {
        task["task_id"]
        for task in tasks
        if changed_requirement_ids.intersection(task.get("requirement_ids", []))
    }
    successors: dict[str, list[str]] = defaultdict(list)
    for task in tasks:
        for dependency in task.get("dependencies", []):
            successors[dependency["predecessor_id"]].append(task["task_id"])
    impacted = set(direct)
    queue = deque(direct)
    while queue:
        current = queue.popleft()
        for child in successors[current]:
            if child not in impacted:
                impacted.add(child)
                queue.append(child)
    stage_by_id = {task["task_id"]: task.get("wt01_stage") for task in tasks}
    return {
        "changed_requirement_ids": sorted(changed_requirement_ids),
        "directly_affected_task_ids": sorted(direct),
        "downstream_task_ids": sorted(impacted.difference(direct)),
        "all_affected_task_ids": sorted(impacted),
        "affected_stages": sorted(stage_by_id[item] for item in impacted if stage_by_id.get(item)),
        "disposition": "IMPACT_PROPOSAL_ONLY",
    }
