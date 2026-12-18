# SPDX-License-Identifier: Apache-2.0
"""SQLite reference adapter for PBPD contracts; not a production DB decision."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from typing import Any

from .reference_engine import PlanningValidationError


class StaleBaselineError(PlanningValidationError):
    """Raised when a write targets a stale or conflicting project revision."""


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def _digest(value: Any) -> str:
    return "sha256:" + sha256(_canonical(value).encode("utf-8")).hexdigest()


class SQLitePlanningStore:
    """Local, offline reference store with immutable revisions and idempotent writes.

    This adapter proves persistence invariants only. It does not select the
    production database, schema, backup strategy or application container.
    """

    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)
        self.connection = sqlite3.connect(self.database_path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        migration = Path(__file__).resolve().parent / "migrations" / "001_initial.sql"
        self.connection.executescript(migration.read_text(encoding="utf-8"))
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()

    def save_project(self, project: dict) -> str:
        required = ("project_id", "project_revision", "status", "brief_revision", "requirements", "constraints", "assumptions")
        if not isinstance(project, dict) or any(key not in project for key in required):
            raise PlanningValidationError("project record is missing required PBPD fields")
        project_id, revision = project["project_id"], project["project_revision"]
        if not isinstance(project_id, str) or not project_id.strip():
            raise PlanningValidationError("project_id must be non-empty")
        if isinstance(revision, bool) or not isinstance(revision, int) or revision < 1:
            raise PlanningValidationError("project_revision must be a positive integer")
        project_json = _canonical(project)
        project_digest = _digest(project)
        brief = project["brief_revision"]
        brief_json = _canonical(brief)
        brief_digest = _digest(brief)
        if "revision" not in brief or not isinstance(brief["revision"], int) or brief["revision"] < 1:
            raise PlanningValidationError("brief_revision.revision must be a positive integer")

        with self.connection:
            existing = self.connection.execute(
                "SELECT current_revision FROM projects WHERE project_id=?", (project_id,)
            ).fetchone()
            if existing and revision < existing["current_revision"]:
                raise StaleBaselineError("project write targets an older project revision")
            same = self.connection.execute(
                "SELECT content_digest FROM projects WHERE project_id=? AND current_revision=?",
                (project_id, revision),
            ).fetchone()
            if same and same["content_digest"] != project_digest:
                raise StaleBaselineError("same project revision was reused with different content")
            prior_brief = self.connection.execute(
                "SELECT content_digest FROM brief_revisions WHERE project_id=? AND revision=?",
                (project_id, brief["revision"]),
            ).fetchone()
            if prior_brief and prior_brief["content_digest"] != brief_digest:
                raise StaleBaselineError("immutable brief revision was reused with different content")

            if existing:
                self.connection.execute(
                    "UPDATE projects SET current_revision=?, status=?, project_json=?, content_digest=?, updated_at=CURRENT_TIMESTAMP WHERE project_id=?",
                    (revision, project["status"], project_json, project_digest, project_id),
                )
            else:
                self.connection.execute(
                    "INSERT INTO projects(project_id,current_revision,status,project_json,content_digest) VALUES(?,?,?,?,?)",
                    (project_id, revision, project["status"], project_json, project_digest),
                )

            self.connection.execute(
                "INSERT OR IGNORE INTO brief_revisions(project_id,revision,brief_json,content_digest) VALUES(?,?,?,?)",
                (project_id, brief["revision"], brief_json, brief_digest),
            )
            for source in project.get("sources", []):
                self.connection.execute(
                    "INSERT OR IGNORE INTO source_assets(project_id,revision,source_id,kind,locator,digest,source_revision,rights_status,source_json) VALUES(?,?,?,?,?,?,?,?,?)",
                    (project_id, brief["revision"], source["source_id"], source["kind"], source["locator"],
                     source.get("digest"), source["revision"], source["rights_status"], _canonical(source)),
                )
            for item in project.get("requirements", []):
                self.connection.execute(
                    "INSERT OR IGNORE INTO requirements(project_id,revision,requirement_id,kind,statement,priority,status,provenance_json,record_json) VALUES(?,?,?,?,?,?,?,?,?)",
                    (project_id, brief["revision"], item["requirement_id"], item["kind"], item["statement"],
                     item["priority"], item["status"], _canonical(item["provenance"]), _canonical(item)),
                )
            for item in project.get("constraints", []):
                self.connection.execute(
                    "INSERT OR IGNORE INTO constraints_register(project_id,revision,constraint_id,kind,hardness,statement,provenance_json,record_json) VALUES(?,?,?,?,?,?,?,?,?)",
                    (project_id, brief["revision"], item["constraint_id"], item["kind"], item["hardness"],
                     item["statement"], _canonical(item["provenance"]), _canonical(item)),
                )
            for item in project.get("assumptions", []):
                self.connection.execute(
                    "INSERT OR IGNORE INTO assumptions(project_id,revision,assumption_id,statement,status,provenance_json,record_json) VALUES(?,?,?,?,?,?,?)",
                    (project_id, brief["revision"], item["assumption_id"], item["statement"], item["status"],
                     _canonical(item["provenance"]), _canonical(item)),
                )
        return project_digest

    def save_plan(self, plan: dict) -> str:
        required = ("baseline_id", "project_id", "project_revision", "status", "tasks", "milestones")
        if not isinstance(plan, dict) or any(key not in plan for key in required):
            raise PlanningValidationError("plan is missing required planning-baseline fields")
        plan_digest = _digest({key: value for key, value in plan.items() if key != "digest"})
        plan_json = _canonical({**plan, "digest": plan_digest})
        with self.connection:
            project = self.connection.execute(
                "SELECT current_revision FROM projects WHERE project_id=?", (plan["project_id"],)
            ).fetchone()
            if not project:
                raise PlanningValidationError("project must be persisted before its plan")
            if project["current_revision"] != plan["project_revision"]:
                raise StaleBaselineError("plan targets a stale project revision")
            existing = self.connection.execute(
                "SELECT digest FROM planning_baselines WHERE baseline_id=?", (plan["baseline_id"],)
            ).fetchone()
            if existing:
                if existing["digest"] != plan_digest:
                    raise StaleBaselineError("baseline_id was reused with different plan content")
                return plan_digest

            self.connection.execute(
                "INSERT INTO planning_baselines(baseline_id,project_id,project_revision,status,digest,plan_json) VALUES(?,?,?,?,?,?)",
                (plan["baseline_id"], plan["project_id"], plan["project_revision"], plan["status"], plan_digest, plan_json),
            )
            for task in plan["tasks"]:
                self.connection.execute(
                    "INSERT INTO tasks(baseline_id,task_id,wbs_code,wt01_stage,name,discipline,scope_state,duration_days,duration_source,status,task_json) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                    (plan["baseline_id"], task["task_id"], task.get("wbs_code", ""), task.get("wt01_stage"),
                     task["name"], task.get("discipline"), task.get("scope_state", "UNCONFIRMED"),
                     task.get("duration_days"), task.get("duration_source"), task["status"], _canonical(task)),
                )
            for task in plan["tasks"]:
                for dependency in task.get("dependencies", []):
                    self.connection.execute(
                        "INSERT INTO task_dependencies(baseline_id,predecessor_id,successor_id,dependency_type,lag_days) VALUES(?,?,?,?,?)",
                        (plan["baseline_id"], dependency["predecessor_id"], task["task_id"],
                         dependency["type"], dependency["lag_days"]),
                    )
            for milestone in plan["milestones"]:
                self.connection.execute(
                    "INSERT INTO milestones(baseline_id,milestone_id,wt01_stage,name,target_date,milestone_json) VALUES(?,?,?,?,?,?)",
                    (plan["baseline_id"], milestone["milestone_id"], milestone.get("wt01_stage"),
                     milestone["name"], milestone.get("target_date"), _canonical(milestone)),
                )
            for resource in plan.get("resources", []):
                self.connection.execute(
                    "INSERT INTO resources(baseline_id,resource_id,name,capacity_units,unit,resource_json) VALUES(?,?,?,?,?,?)",
                    (plan["baseline_id"], resource["resource_id"], resource["name"],
                     resource["capacity_units"], resource.get("unit", "unit"), _canonical(resource)),
                )
            for assignment in plan.get("assignments", []):
                self.connection.execute(
                    "INSERT INTO resource_assignments(baseline_id,assignment_id,resource_id,task_id,start_day,finish_day,units,assignment_json) VALUES(?,?,?,?,?,?,?,?)",
                    (plan["baseline_id"], assignment["assignment_id"], assignment["resource_id"],
                     assignment["task_id"], assignment["start_day"], assignment["finish_day"],
                     assignment["units"], _canonical(assignment)),
                )
            for cost in plan.get("cost_lines", []):
                self.connection.execute(
                    "INSERT INTO cost_lines(baseline_id,cost_line_id,quantity,unit,unit_rate,currency,region,rate_date,rate_source,line_json) VALUES(?,?,?,?,?,?,?,?,?,?)",
                    (plan["baseline_id"], cost["cost_line_id"], cost["quantity"], cost["unit"],
                     cost["unit_rate"], cost["currency"], cost["region"], cost["rate_date"],
                     cost["rate_source"], _canonical(cost)),
                )
        return plan_digest

    def record_run(self, *, run_id: str, baseline_id: str, input_digest: str,
                   output_digest: str, engine_id: str, engine_version: str,
                   idempotency_key: str, status: str) -> str:
        """Record a planning run atomically; duplicate keys must match both digests."""
        with self.connection:
            existing = self.connection.execute(
                "SELECT run_id,input_digest,output_digest FROM planning_runs WHERE idempotency_key=?",
                (idempotency_key,),
            ).fetchone()
            if existing:
                if (existing["input_digest"], existing["output_digest"]) != (input_digest, output_digest):
                    raise StaleBaselineError("idempotency key reused with different planning input/output digest")
                return existing["run_id"]
            self.connection.execute(
                "INSERT INTO planning_runs(run_id,baseline_id,input_digest,output_digest,engine_id,engine_version,idempotency_key,status) VALUES(?,?,?,?,?,?,?,?)",
                (run_id, baseline_id, input_digest, output_digest, engine_id, engine_version, idempotency_key, status),
            )
        return run_id

    def get_plan_snapshot(self, baseline_id: str) -> dict | None:
        row = self.connection.execute(
            "SELECT plan_json FROM planning_baselines WHERE baseline_id=?", (baseline_id,)
        ).fetchone()
        if not row:
            return None
        plan = json.loads(row["plan_json"])
        plan["tasks"] = [
            json.loads(item["task_json"])
            for item in self.connection.execute(
                "SELECT task_json FROM tasks WHERE baseline_id=? ORDER BY wbs_code", (baseline_id,)
            )
        ]
        plan["milestones"] = [
            json.loads(item["milestone_json"])
            for item in self.connection.execute(
                "SELECT milestone_json FROM milestones WHERE baseline_id=? ORDER BY milestone_id", (baseline_id,)
            )
        ]
        return plan
