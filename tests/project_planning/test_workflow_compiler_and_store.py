# SPDX-License-Identifier: Apache-2.0
import json
from pathlib import Path
import tempfile
import unittest

from jsonschema import Draft202012Validator, FormatChecker

from tools.project_planning.workflow_compiler import (
    STAGES, calculate_wt01_schedule, compile_wt01_plan
)
from tools.project_planning.change_impact import trace_requirement_change
from tools.project_planning.reference_store import SQLitePlanningStore, StaleBaselineError
from tools.project_planning.reference_engine import PlanningValidationError

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / "docs/contracts/project-planning/planning-baseline.schema.json").read_text(encoding="utf-8"))


def source_provenance():
    return {
        "class": "USER_PROVIDED",
        "source_id": "USER-1",
        "source_revision": "1",
        "locator": "brief://P-1",
        "confidence": 1.0,
        "confirmation": "CONFIRMED",
    }


def project_record(revision=1, brief_text="Two-storey residence"):
    provenance = source_provenance()
    return {
        "schema_version": "0.1.0",
        "project_id": "P-1",
        "project_revision": revision,
        "status": "DISCOVERY",
        "brief_revision": {
            "brief_id": f"B-{revision}",
            "revision": revision,
            "raw_text": brief_text,
            "created_at": "2026-12-18T00:00:00Z",
            "provenance": provenance,
        },
        "sources": [],
        "requirements": [{
            "requirement_id": "REQ-1",
            "kind": "SPATIAL",
            "statement": "Three bedrooms",
            "priority": "MUST",
            "status": "CONFIRMED",
            "provenance": provenance,
            "depends_on": [],
        }],
        "constraints": [],
        "assumptions": [],
    }


def estimates():
    return {
        stage_id: {"duration_days": 2 + index, "source": f"fixture://duration/{stage_id}"}
        for index, (stage_id, *_rest) in enumerate(STAGES)
    }


class Wt01CompilerTests(unittest.TestCase):
    def test_compiler_generates_reviewable_unconfirmed_14_stage_plan(self):
        plan = compile_wt01_plan(project_record())
        self.assertEqual(len(plan["tasks"]), 14)
        self.assertEqual(len(plan["milestones"]), 14)
        self.assertEqual(plan["status"], "REVIEW_REQUIRED")
        self.assertTrue(all(task["scope_state"] == "UNCONFIRMED" for task in plan["tasks"]))
        self.assertTrue(all(task["duration_days"] is None for task in plan["tasks"]))
        self.assertTrue(any("stage scope" in item.lower() for item in plan["unresolved_items"]))
        Draft202012Validator(SCHEMA, format_checker=FormatChecker()).validate(plan)

    def test_selected_stages_require_explicit_prerequisites_and_duration_basis(self):
        plan = compile_wt01_plan(
            project_record(),
            included_stages={"S00", "S01", "S02", "S03"},
            duration_estimates={k: v for k, v in estimates().items() if k in {"S00", "S01", "S02"}},
        )
        stage_s03 = next(task for task in plan["tasks"] if task["wt01_stage"] == "S03")
        self.assertEqual(stage_s03["scope_state"], "IN_SCOPE")
        self.assertEqual(stage_s03["duration_days"], None)
        self.assertTrue(any("S03 has no source-backed duration" in item for item in plan["unresolved_items"]))
        self.assertIsNone(calculate_wt01_schedule(plan))

    def test_full_selected_scope_with_sourced_durations_has_cpm_scenario(self):
        all_stages = {stage_id for stage_id, *_ in STAGES}
        plan = compile_wt01_plan(
            project_record(),
            included_stages=all_stages,
            duration_estimates=estimates(),
            requirement_stage_map={"REQ-1": {"S03", "S04"}},
        )
        Draft202012Validator(SCHEMA, format_checker=FormatChecker()).validate(plan)
        result = calculate_wt01_schedule(plan)
        self.assertIsNotNone(result)
        self.assertGreater(result["project_duration_days"], 0)
        self.assertTrue(result["critical_task_ids"])
        self.assertIn("REQ-1", next(t for t in plan["tasks"] if t["wt01_stage"] == "S03")["requirement_ids"])

    def test_out_of_scope_is_distinct_from_unconfirmed(self):
        plan = compile_wt01_plan(project_record(), excluded_stages={"S05", "S06"})
        s05 = next(t for t in plan["tasks"] if t["wt01_stage"] == "S05")
        s06 = next(t for t in plan["tasks"] if t["wt01_stage"] == "S06")
        self.assertEqual(s05["scope_state"], "OUT_OF_SCOPE")
        self.assertEqual(s05["status"], "DEFERRED")
        self.assertEqual(s06["scope_state"], "OUT_OF_SCOPE")
        self.assertEqual(next(t for t in plan["tasks"] if t["wt01_stage"] == "S07")["scope_state"], "UNCONFIRMED")

    def test_unknown_requirement_or_stage_mapping_fails_closed(self):
        with self.assertRaises(PlanningValidationError):
            compile_wt01_plan(project_record(), requirement_stage_map={"REQ-X": {"S00"}})
        with self.assertRaises(PlanningValidationError):
            compile_wt01_plan(project_record(), included_stages={"S99"})

    def test_requirement_change_propagates_through_downstream_dependencies(self):
        plan = compile_wt01_plan(
            project_record(),
            included_stages={stage_id for stage_id, *_ in STAGES},
            requirement_stage_map={"REQ-1": {"S03"}},
        )
        impact = trace_requirement_change(plan, {"REQ-1"})
        self.assertEqual(impact["disposition"], "IMPACT_PROPOSAL_ONLY")
        self.assertIn("P-1:r1:S03", impact["directly_affected_task_ids"])
        self.assertIn("P-1:r1:S13", impact["downstream_task_ids"])


class SQLitePlanningStoreTests(unittest.TestCase):
    def test_migration_integrity_project_plan_persistence_and_readback(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = SQLitePlanningStore(Path(tmp) / "pbpd.sqlite")
            try:
                project = project_record()
                store.save_project(project)
                plan = compile_wt01_plan(project)
                digest = store.save_plan(plan)
                self.assertEqual(store.save_plan(plan), digest)
                snapshot = store.get_plan_snapshot(plan["baseline_id"])
                self.assertEqual(len(snapshot["tasks"]), 14)
                self.assertEqual(len(snapshot["milestones"]), 14)
                integrity = store.connection.execute("PRAGMA integrity_check").fetchone()[0]
                self.assertEqual(integrity, "ok")
            finally:
                store.close()

    def test_same_project_revision_cannot_be_silently_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = SQLitePlanningStore(Path(tmp) / "pbpd.sqlite")
            try:
                store.save_project(project_record())
                changed = project_record(brief_text="Changed but revision not incremented")
                with self.assertRaises(StaleBaselineError):
                    store.save_project(changed)
            finally:
                store.close()

    def test_new_project_revision_preserves_old_brief_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = SQLitePlanningStore(Path(tmp) / "pbpd.sqlite")
            try:
                store.save_project(project_record(1))
                store.save_project(project_record(2, "Second brief revision"))
                rows = store.connection.execute(
                    "SELECT revision FROM brief_revisions WHERE project_id='P-1' ORDER BY revision"
                ).fetchall()
                self.assertEqual([row["revision"] for row in rows], [1, 2])
            finally:
                store.close()

    def test_stale_plan_is_rejected_after_project_revision_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = SQLitePlanningStore(Path(tmp) / "pbpd.sqlite")
            try:
                project = project_record(1)
                store.save_project(project)
                plan = compile_wt01_plan(project)
                store.save_project(project_record(2, "Updated brief"))
                with self.assertRaises(StaleBaselineError):
                    store.save_plan(plan)
            finally:
                store.close()

    def test_planning_run_idempotency_binds_input_and_output_digests(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = SQLitePlanningStore(Path(tmp) / "pbpd.sqlite")
            try:
                project = project_record()
                store.save_project(project)
                plan = compile_wt01_plan(project)
                store.save_plan(plan)
                first = store.record_run(
                    run_id="RUN-1", baseline_id=plan["baseline_id"],
                    input_digest="sha256:" + "a" * 64, output_digest="sha256:" + "b" * 64,
                    engine_id="BPPE-REF", engine_version="0.1.0",
                    idempotency_key="idem-run-001", status="COMPLETED",
                )
                repeated = store.record_run(
                    run_id="RUN-2", baseline_id=plan["baseline_id"],
                    input_digest="sha256:" + "a" * 64, output_digest="sha256:" + "b" * 64,
                    engine_id="BPPE-REF", engine_version="0.1.0",
                    idempotency_key="idem-run-001", status="COMPLETED",
                )
                self.assertEqual(first, repeated)
                with self.assertRaises(StaleBaselineError):
                    store.record_run(
                        run_id="RUN-3", baseline_id=plan["baseline_id"],
                        input_digest="sha256:" + "c" * 64, output_digest="sha256:" + "b" * 64,
                        engine_id="BPPE-REF", engine_version="0.1.0",
                        idempotency_key="idem-run-001", status="COMPLETED",
                    )
            finally:
                store.close()


if __name__ == "__main__":
    unittest.main()
