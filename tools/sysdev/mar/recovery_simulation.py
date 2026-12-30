# SPDX-License-Identifier: Apache-2.0
"""Synthetic-only checkpoint, idempotency, crash, resume, and rollback simulation."""
from __future__ import annotations
import copy
from typing import Any, Mapping
from .canonical import object_digest


class SimulationError(ValueError):
    """Synthetic recovery fixture is invalid or violates idempotency."""


def _path_parent(state: dict[str, Any], path: str, *, create: bool) -> tuple[dict[str, Any], str]:
    parts = path.split(".")
    if not path or any(not part for part in parts):
        raise SimulationError("operation path must be a nonempty dotted key path")
    current = state
    for part in parts[:-1]:
        value = current.get(part)
        if value is None and create:
            value = {}
            current[part] = value
        if not isinstance(value, dict):
            raise SimulationError(f"operation path parent is not an object: {part}")
        current = value
    return current, parts[-1]


def _apply(state: dict[str, Any], operation: Mapping[str, Any]) -> dict[str, Any]:
    op, path = operation.get("op"), operation.get("path", "")
    if op == "NOOP":
        return {"result": "NOOP"}
    parent, key = _path_parent(state, path, create=(op == "SET"))
    if op == "SET":
        parent[key] = copy.deepcopy(operation.get("value"))
        return {"result": "SET", "path": path}
    if op == "DELETE":
        parent.pop(key, None)
        return {"result": "DELETE", "path": path}
    if op == "ASSERT_EQUALS":
        if parent.get(key) != operation.get("value"):
            raise SimulationError(f"synthetic assertion failed at {path}")
        return {"result": "ASSERT_EQUALS", "path": path}
    raise SimulationError(f"unsupported synthetic operation: {op!r}")


def simulate_recovery(fixture: Mapping[str, Any], *, crash_before_step: str | None = None,
                      resume_after_recovery: bool = False, checkpoint_every: int = 1) -> dict[str, Any]:
    """Run only declarative in-memory operations; never accesses a repository or network."""
    if fixture.get("environment") != "SYNTHETIC_ONLY":
        raise SimulationError("recovery simulation accepts SYNTHETIC_ONLY fixtures exclusively")
    initial, steps = fixture.get("initial_state"), fixture.get("steps")
    if not isinstance(initial, dict) or not isinstance(steps, list):
        raise SimulationError("fixture requires initial_state object and steps array")
    if checkpoint_every < 1:
        raise SimulationError("checkpoint_every must be positive")
    if crash_before_step is not None and crash_before_step not in {step.get("step_id") for step in steps if isinstance(step, Mapping)}:
        raise SimulationError("crash_before_step must identify a declared synthetic step")
    step_ids = [step.get("step_id") for step in steps if isinstance(step, Mapping)]
    if len(step_ids) != len(steps) or any(not isinstance(item, str) or not item for item in step_ids) or len(set(step_ids)) != len(step_ids):
        raise SimulationError("simulation step IDs must be unique nonempty strings")
    state, trace = copy.deepcopy(initial), []
    idempotency: dict[str, tuple[str, dict[str, Any]]] = {}
    checkpoint_state, checkpoint_step_count = copy.deepcopy(initial), 0
    crash = None

    def execute_from(start: int) -> None:
        nonlocal checkpoint_state, checkpoint_step_count, crash
        for index in range(start, len(steps)):
            step = steps[index]
            step_id, op_id = step.get("step_id"), step.get("operation_id")
            if not step_id or not op_id:
                raise SimulationError("each simulation step needs step_id and operation_id")
            if step_id == crash_before_step and crash is None:
                crash = step_id
                trace.append({"step_id": step_id, "status": "CRASH_INJECTED_BEFORE_STEP"})
                return
            payload_digest = object_digest({key: value for key, value in step.items() if key != "step_id"})
            prior = idempotency.get(op_id)
            if prior:
                if prior[0] != payload_digest:
                    raise SimulationError(f"IDEMPOTENCY_CONFLICT for operation_id {op_id}")
                trace.append({"step_id": step_id, "status": "DUPLICATE_SUPPRESSED", "operation_result": prior[1]})
                continue
            result = _apply(state, step)
            idempotency[op_id] = (payload_digest, result)
            trace.append({"step_id": step_id, "status": "SIMULATED", "operation_result": result})
            applied_count = index + 1
            if applied_count % checkpoint_every == 0:
                checkpoint_state = copy.deepcopy(state)
                checkpoint_step_count = applied_count

    execute_from(0)
    crashed = crash is not None
    rollback_result = "NOT_REQUIRED"
    if crashed:
        state = copy.deepcopy(checkpoint_state)
        idempotency = {step["operation_id"]: idempotency[step["operation_id"]]
                       for step in steps[:checkpoint_step_count] if step.get("operation_id") in idempotency}
        rollback_result = "ROLLED_BACK_TO_SYNTHETIC_CHECKPOINT"
        if resume_after_recovery:
            crash_before_step = None
            crash = None
            execute_from(checkpoint_step_count)
    return {
        "schema_version": "0.1.0", "simulation_id": "MAR-SIM-" + object_digest({"fixture": fixture, "crash_before_step": crash_before_step, "resume": resume_after_recovery}).split(":", 1)[1][:20],
        "environment": "SYNTHETIC_ONLY", "status": "RESUMED_AFTER_SIMULATED_RECOVERY" if crashed and resume_after_recovery else ("RECOVERY_SIMULATED" if crashed else "SIMULATION_PASSED"),
        "crash_injected": crashed, "rollback_result": rollback_result, "checkpoint_step_count": checkpoint_step_count,
        "final_state": state, "final_state_digest": object_digest(state), "trace": trace,
        "external_side_effects": False, "dispatch_allowed": False,
        "limitations": ["Synthetic in-memory simulation only; no real rollback, target mutation, worker lease, or HSO Action was performed."],
    }
