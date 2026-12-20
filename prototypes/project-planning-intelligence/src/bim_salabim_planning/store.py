# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any
from .errors import StaleBaselineError
from .models import PlanningPlan, ProjectBrief
from .planner import canonical_plan_digest


class SQLiteReferenceStore:
    """Offline reference adapter for prototype validation, not a production DB choice."""

    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)
        self._connection = sqlite3.connect(self.database_path)
        self._connection.row_factory = sqlite3.Row
        self._connection.execute("PRAGMA foreign_keys = ON")
        migration = Path(__file__).resolve().parents[2] / "migrations" / "001_initial.sql"
        self._connection.executescript(migration.read_text(encoding="utf-8"))
        self._connection.commit()

    def close(self) -> None:
        self._connection.close()

    def save_project(self, brief: ProjectBrief) -> None:
        payload = _jsonable(brief)
        serialized = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        content_digest = __import__("hashlib").sha256(serialized.encode()).hexdigest()
        with self._connection:
            row = self._connection.execute("SELECT current_revision FROM projects WHERE project_id=?", (brief.project_id,)).fetchone()
            if row and row["current_revision"] != brief.revision:
                raise StaleBaselineError(
                    f"Project {brief.project_id} is at {row['current_revision']}, not {brief.revision}; create a new explicit revision"
                )
            self._connection.execute(
                "INSERT OR IGNORE INTO projects(project_id,title,project_type,current_revision,status) VALUES(?,?,?,?,?)",
                (brief.project_id, brief.title, brief.project_type, brief.revision, "DRAFT"),
            )
            existing_brief = self._connection.execute(
                "SELECT content_digest FROM brief_revisions WHERE project_id=? AND revision=?",
                (brief.project_id, brief.revision),
            ).fetchone()
            if existing_brief and existing_brief["content_digest"] != content_digest:
                raise StaleBaselineError("Same project revision was submitted with different brief content")
            self._connection.execute(
                "INSERT OR IGNORE INTO brief_revisions(brief_revision_id,project_id,revision,brief_json,content_digest) VALUES(?,?,?,?,?)",
                (f"{brief.project_id}:{brief.revision}", brief.project_id, brief.revision, serialized, content_digest),
            )
            for req in brief.requirements:
                self._connection.execute(
                    "INSERT OR IGNORE INTO requirements(requirement_id,project_id,description,category,evidence_state,source_refs_json) VALUES(?,?,?,?,?,?)",
                    (req.requirement_id, brief.project_id, req.description, req.category, req.state.value,
                     json.dumps(_jsonable(req.source_refs), sort_keys=True)),
                )
            for constraint in brief.constraints:
                self._connection.execute(
                    "INSERT OR IGNORE INTO constraints_register(constraint_id,project_id,category,description,strength,state,value,unit) VALUES(?,?,?,?,?,?,?,?)",
                    (constraint.constraint_id, brief.project_id, constraint.category, constraint.description,
                     constraint.strength, constraint.state.value, constraint.value, constraint.unit),
                )
            for assumption in brief.assumptions:
                self._connection.execute(
                    "INSERT OR IGNORE INTO assumptions(assumption_id,project_id,statement,impact,confidence,validation_required) VALUES(?,?,?,?,?,?)",
                    (assumption.assumption_id, brief.project_id, assumption.statement, assumption.impact,
                     assumption.confidence, int(assumption.validation_required)),
                )

    def save_plan(self, plan: PlanningPlan) -> str:
        digest = canonical_plan_digest(plan)
        with self._connection:
            row = self._connection.execute("SELECT current_revision FROM projects WHERE project_id=?", (plan.project_id,)).fetchone()
            if not row:
                raise ValueError("Project must be saved before its plan")
            if row["current_revision"] != plan.baseline_revision:
                raise StaleBaselineError("Plan baseline revision does not match the current project revision")
            existing = self._connection.execute("SELECT input_digest FROM planning_runs WHERE plan_id=?", (plan.plan_id,)).fetchone()
            if existing:
                if existing["input_digest"] != digest:
                    raise StaleBaselineError("Existing plan_id has a different digest; use a new plan revision")
                return digest
            self._connection.execute(
                "INSERT INTO plans(plan_id,project_id,baseline_revision,template_id,template_version,status,digest) VALUES(?,?,?,?,?,?,?)",
                (plan.plan_id, plan.project_id, plan.baseline_revision, plan.template_id, plan.template_version, plan.status.value, digest),
            )
            self._connection.execute(
                "INSERT INTO planning_runs(plan_id,project_id,baseline_revision,template_id,template_version,status,input_digest) VALUES(?,?,?,?,?,?,?)",
                (plan.plan_id, plan.project_id, plan.baseline_revision, plan.template_id, plan.template_version,
                 plan.status.value, digest),
            )
            for task in plan.tasks:
                self._connection.execute(
                    "INSERT INTO tasks(task_id,plan_id,project_id,wbs_code,stage_id,title,scope_state,status,duration_json) VALUES(?,?,?,?,?,?,?,?,?)",
                    (task.task_id, plan.plan_id, plan.project_id, task.wbs_code, task.stage_id, task.title,
                     task.scope_state, task.status,
                     json.dumps(_jsonable(task.duration), sort_keys=True) if task.duration else None),
                )
            for task in plan.tasks:
                for predecessor in task.predecessors:
                    self._connection.execute(
                        "INSERT OR IGNORE INTO task_dependencies(plan_id,predecessor_task_id,successor_task_id) VALUES(?,?,?)",
                        (plan.plan_id, predecessor, task.task_id),
                    )
            for milestone in plan.milestones:
                self._connection.execute(
                    "INSERT INTO milestones(milestone_id,plan_id,stage_id,title,exit_criteria_json,evidence_required_json) VALUES(?,?,?,?,?,?)",
                    (milestone.milestone_id, plan.plan_id, milestone.stage_id, milestone.title,
                     json.dumps(list(milestone.exit_criteria)), json.dumps(list(milestone.evidence_required))),
                )
        return digest

    def get_plan_snapshot(self, plan_id: str) -> dict[str, Any] | None:
        row = self._connection.execute("SELECT * FROM planning_runs WHERE plan_id=?", (plan_id,)).fetchone()
        if not row:
            return None
        result = dict(row)
        result["tasks"] = [dict(r) for r in self._connection.execute("SELECT * FROM tasks WHERE plan_id=? ORDER BY wbs_code", (plan_id,))]
        result["milestones"] = [dict(r) for r in self._connection.execute("SELECT * FROM milestones WHERE plan_id=? ORDER BY stage_id", (plan_id,))]
        return result


def _jsonable(value: Any) -> Any:
    from dataclasses import asdict, is_dataclass
    from enum import Enum
    from decimal import Decimal
    if is_dataclass(value):
        return _jsonable(asdict(value))
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_jsonable(v) for v in value]
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, Decimal):
        return str(value)
    return value
