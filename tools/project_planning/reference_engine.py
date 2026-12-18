# SPDX-License-Identifier: Apache-2.0
"""Portable deterministic PBPD/BPPE reference kernels; not a production runtime."""
from collections import defaultdict, deque
from decimal import Decimal, InvalidOperation
import hashlib
import json
import math
import re

class PlanningValidationError(ValueError):
    pass

ALLOWED_OPERATIONS = {"create_space", "create_wall", "create_slab", "create_opening", "set_property"}
FORBIDDEN_KEYS = {"shell", "script", "python_code", "command_line", "executable"}
DIGEST = re.compile(r"^sha256:[a-fA-F0-9]{64}$")

def _number(value, name, positive=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise PlanningValidationError(f"{name} must be numeric")
    value = float(value)
    if not math.isfinite(value) or value < 0 or (positive and value == 0):
        raise PlanningValidationError(f"{name} must be finite and non-negative")
    return value

def validate_and_schedule(tasks):
    """Validate a DAG and compute CPM using Finish-to-Start links only."""
    if not isinstance(tasks, list) or not tasks:
        raise PlanningValidationError("at least one task is required")
    by_id = {}
    for task in tasks:
        task_id = task.get("task_id")
        if not isinstance(task_id, str) or not task_id or task_id in by_id:
            raise PlanningValidationError("task IDs must be unique non-empty strings")
        if task.get("duration_days") is None:
            raise PlanningValidationError(f"duration UNKNOWN for {task_id}")
        _number(task["duration_days"], f"duration for {task_id}")
        by_id[task_id] = task

    indegree = {k: 0 for k in by_id}
    succ, pred = defaultdict(list), defaultdict(list)
    edges = set()
    for task_id, task in by_id.items():
        for dep in task.get("dependencies", []):
            parent, kind = dep.get("predecessor_id"), dep.get("type")
            lag = _number(dep.get("lag_days", 0), "lag")
            if kind != "FS":
                raise PlanningValidationError(f"unsupported dependency type: {kind}")
            if parent not in by_id:
                raise PlanningValidationError(f"unknown predecessor: {parent}")
            if parent == task_id or (parent, task_id) in edges:
                raise PlanningValidationError("self or duplicate dependency edge")
            edges.add((parent, task_id))
            succ[parent].append((task_id, lag))
            pred[task_id].append((parent, lag))
            indegree[task_id] += 1

    queue = deque(sorted(k for k, v in indegree.items() if v == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for child, _lag in succ[node]:
            indegree[child] -= 1
            if indegree[child] == 0:
                queue.append(child)
    if len(order) != len(by_id):
        raise PlanningValidationError("dependency graph contains a cycle")

    es, ef = {}, {}
    for node in order:
        es[node] = max((ef[p] + lag for p, lag in pred[node]), default=0.0)
        ef[node] = es[node] + float(by_id[node]["duration_days"])
    project_finish = max(ef.values())
    ls, lf = {}, {}
    for node in reversed(order):
        lf[node] = min((ls[c] - lag for c, lag in succ[node]), default=project_finish)
        ls[node] = lf[node] - float(by_id[node]["duration_days"])
    schedule = []
    for node in order:
        slack = max(0.0, ls[node] - es[node])
        schedule.append({
            "task_id": node, "early_start": es[node], "early_finish": ef[node],
            "late_start": ls[node], "late_finish": lf[node],
            "total_float": slack, "critical": math.isclose(slack, 0.0, abs_tol=1e-9)
        })
    return {"project_duration_days": project_finish,
            "critical_task_ids": [x["task_id"] for x in schedule if x["critical"]],
            "schedule": schedule, "dependency_semantics": "FS_ONLY"}

def analyze_resource_capacity(resources, assignments):
    """Report integer-day capacity overload. Does not level or alter assignments."""
    capacities = {}
    for row in resources:
        rid = row.get("resource_id")
        if not isinstance(rid, str) or not rid or rid in capacities:
            raise PlanningValidationError("resource IDs must be unique non-empty strings")
        capacities[rid] = _number(row.get("capacity_units"), f"capacity {rid}", positive=True)
    use = defaultdict(float)
    for row in assignments:
        rid = row.get("resource_id")
        if rid not in capacities:
            raise PlanningValidationError(f"unknown resource: {rid}")
        start = _number(row.get("start_day"), "start_day")
        finish = _number(row.get("finish_day"), "finish_day")
        units = _number(row.get("units"), "units", positive=True)
        if not start.is_integer() or not finish.is_integer() or finish <= start:
            raise PlanningValidationError("assignments require integer [start, finish) day ranges")
        for day in range(int(start), int(finish)):
            use[(rid, day)] += units
    overloads = []
    for (rid, day), used in sorted(use.items()):
        cap = capacities[rid]
        if used > cap + 1e-9:
            overloads.append({"resource_id": rid, "day": day, "used_units": used,
                              "capacity_units": cap, "excess_units": used-cap})
    return {"overallocated": bool(overloads), "overloads": overloads, "leveling_performed": False}

def calculate_cost(lines):
    """Compute sourced cost lines with Decimal; mixed currencies fail without sourced FX."""
    if not isinstance(lines, list) or not lines:
        raise PlanningValidationError("at least one cost line is required")
    currency, total, result = None, Decimal("0"), []
    for row in lines:
        required = ("cost_line_id", "quantity", "unit", "unit_rate", "currency",
                    "region", "rate_date", "rate_source")
        if any(not row.get(k) for k in required):
            raise PlanningValidationError("cost line requires quantity, unit, rate, currency, region, date and source")
        cur = row["currency"]
        if not re.fullmatch(r"[A-Z]{3}", cur):
            raise PlanningValidationError("currency must be a three-letter uppercase code")
        if currency is None:
            currency = cur
        elif currency != cur:
            raise PlanningValidationError("mixed currencies require explicit sourced FX conversion")
        try:
            qty, rate = Decimal(str(row["quantity"])), Decimal(str(row["unit_rate"]))
        except (InvalidOperation, ValueError) as exc:
            raise PlanningValidationError("quantity and unit_rate must be decimals") from exc
        if not qty.is_finite() or not rate.is_finite() or qty < 0 or rate < 0:
            raise PlanningValidationError("quantity and unit_rate must be finite and non-negative")
        amount = qty * rate
        total += amount
        result.append({"cost_line_id": row["cost_line_id"], "quantity": str(qty),
                       "unit": row["unit"], "unit_rate": str(rate), "amount": str(amount),
                       "currency": cur, "region": row["region"], "rate_date": row["rate_date"],
                       "rate_source": row["rate_source"]})
    return {"currency": currency, "total": str(total), "lines": result}

def _json_data(value, path="parameters"):
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise PlanningValidationError(f"{path} contains non-finite number")
        return
    if isinstance(value, list):
        for i, child in enumerate(value):
            _json_data(child, f"{path}[{i}]")
        return
    if isinstance(value, dict):
        for key, child in value.items():
            if not isinstance(key, str) or key.lower() in FORBIDDEN_KEYS:
                raise PlanningValidationError(f"unsupported/executable field at {path}.{key}")
            _json_data(child, f"{path}.{key}")
        return
    raise PlanningValidationError(f"{path} contains non-JSON value")

def _digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                     allow_nan=False).encode("utf-8")
    return "sha256:" + hashlib.sha256(raw).hexdigest()

def build_bim_work_package(*, work_package_id, project_id, project_revision,
                           baseline_id, baseline_digest, baseline_status,
                           bim_ir_id, bim_ir_digest, target_model_id,
                           target_model_revision, operations, idempotency_key):
    if baseline_status != "APPROVED_FOR_EXECUTION":
        raise PlanningValidationError("planning baseline is not approved for execution")
    for name, value in (("baseline_digest", baseline_digest), ("bim_ir_digest", bim_ir_digest)):
        if not isinstance(value, str) or not DIGEST.fullmatch(value):
            raise PlanningValidationError(f"{name} must be a sha256 digest")
    if not isinstance(idempotency_key, str) or len(idempotency_key) < 8 or not operations:
        raise PlanningValidationError("idempotency key and at least one operation are required")
    normalized = []
    for op in operations:
        if set(op) != {"operation", "target_ref", "parameters"}:
            raise PlanningValidationError("operation fields must be exactly operation/target_ref/parameters")
        if op["operation"] not in ALLOWED_OPERATIONS or not op["target_ref"]:
            raise PlanningValidationError("operation is not allowlisted or target_ref is empty")
        if not isinstance(op["parameters"], dict):
            raise PlanningValidationError("parameters must be an object")
        _json_data(op["parameters"])
        normalized.append(dict(op))
    package = {
        "entity_type": "BIM_WORK_PACKAGE", "schema_version": "0.1.0",
        "work_package_id": work_package_id, "project_id": project_id,
        "project_revision": project_revision, "baseline_id": baseline_id,
        "baseline_digest": baseline_digest, "bim_ir_id": bim_ir_id,
        "bim_ir_digest": bim_ir_digest, "target_model_id": target_model_id,
        "target_model_revision": target_model_revision, "operations": normalized,
        "idempotency_key": idempotency_key, "status": "DRAFT"
    }
    package["scope_digest"] = _digest(package)
    return package

def verify_execution_receipt(package, receipt):
    keys = ("work_package_id", "idempotency_key", "scope_digest",
            "baseline_digest", "target_model_id", "target_model_revision")
    mismatch = [k for k in keys if package.get(k) != receipt.get(k)]
    if mismatch:
        raise PlanningValidationError("receipt binding mismatch: " + ", ".join(mismatch))
    status = receipt.get("status")
    if status not in {"SUCCEEDED", "FAILED", "CANCELLED"}:
        raise PlanningValidationError("invalid receipt status")
    if status == "SUCCEEDED" and not receipt.get("result_model_revision"):
        raise PlanningValidationError("successful receipt requires result_model_revision")
    if status == "FAILED" and not receipt.get("failure"):
        raise PlanningValidationError("failed receipt must preserve failure details")
    return {"binding_valid": True, "status": status,
            "engineering_verified": False, "acceptance": "NOT_ESTABLISHED"}
