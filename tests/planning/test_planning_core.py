# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from dataclasses import replace
from decimal import Decimal
import tempfile
from pathlib import Path
import unittest

from bim_salabim_planning import BriefToProjectPlanningEngine, calculate_schedule, assess_resources, estimate_cost
from bim_salabim_planning.bim_ir import execute_proposal, proposal_digest, InMemoryReceiptRegistry
from bim_salabim_planning.errors import DependencyError, ExecutionDeniedError, PlanningIncompleteError, StaleBaselineError
from bim_salabim_planning.graph import topological_order
from bim_salabim_planning.models import (
    Assumption, BimChange, BimIRProposal, CostLine, DurationRange, EvidenceState,
    PlanStatus, PlanningTask, ProjectBrief, ResourceCapacity, ResourceNeed, Requirement, SourceRef,
)
from bim_salabim_planning.planner import build_wt01_plan
from bim_salabim_planning.store import SQLiteReferenceStore


SRC = SourceRef(locator="user-brief://test-001", source_type="USER_BRIEF", evidence_state=EvidenceState.USER_PROVIDED)


def make_brief(**kwargs):
    defaults = dict(
        project_id="PRJ-001", title="Test Residence", project_type="RESIDENTIAL",
        brief_text="Two-storey home with three bedrooms.", revision="r1", source_refs=(SRC,),
        requirements=(Requirement("REQ-001", "Three bedrooms", "SPATIAL", (SRC,)),),
        assumptions=(Assumption("ASM-001", "Site boundary is regular", "MEDIUM", "LOW"),),
        missing_inputs=(), location="Makassar, Indonesia", jurisdiction="Indonesia",
        currency="IDR", price_region="Makassar",
    )
    defaults.update(kwargs)
    return ProjectBrief(**defaults)


class PlanningCoreTests(unittest.TestCase):
    def setUp(self):
        self.engine = BriefToProjectPlanningEngine()
        self.brief = make_brief()

    def test_wt01_compiles_fourteen_reviewable_stages(self):
        plan = self.engine.compile(self.brief)
        self.assertEqual(len(plan.tasks), 14)
        self.assertEqual(len(plan.milestones), 14)
        self.assertEqual(plan.status, PlanStatus.NEEDS_CLARIFICATION)
        self.assertTrue(all(t.scope_state == "UNCONFIRMED" for t in plan.tasks))
        self.assertTrue(any("stage scope" in x for x in plan.unresolved_items))

    def test_scope_and_duration_are_required_before_schedule(self):
        plan = self.engine.compile(self.brief, included_stages={f"S{i:02d}" for i in range(14)})
        self.assertEqual(plan.status, PlanStatus.READY_FOR_REVIEW)
        with self.assertRaises(PlanningIncompleteError):
            calculate_schedule(plan.tasks)

    def test_dependency_aware_cpm_scenario(self):
        plan = self.engine.compile(self.brief, included_stages={f"S{i:02d}" for i in range(14)})
        tasks = tuple(replace(t, duration=DurationRange(Decimal("1"), Decimal("2"), Decimal("3"), "Reviewed planning estimate", "LOW")) for t in plan.tasks)
        result = calculate_schedule(tasks)
        self.assertEqual(result.status, "SCENARIO_ESTIMATE_NOT_COMMITTED")
        self.assertEqual(len(result.entries), 14)
        self.assertGreater(result.likely_project_duration_days, Decimal("0"))
        self.assertTrue(result.critical_path)

    def test_dependency_cycles_fail_closed(self):
        a = PlanningTask("A", "1", "A", "S00", "Test", "IN_SCOPE", predecessors=("B",))
        b = PlanningTask("B", "2", "B", "S01", "Test", "IN_SCOPE", predecessors=("A",))
        with self.assertRaises(DependencyError):
            topological_order((a, b))

    def test_resource_capacity_overload_is_visible(self):
        needs = (ResourceNeed("Architect", Decimal("1"), "FTE"),)
        a = PlanningTask("A", "1", "A", "S00", "Architecture", "IN_SCOPE", duration=DurationRange(Decimal("2"), Decimal("2"), Decimal("2"), "Estimate"), resource_needs=needs)
        b = PlanningTask("B", "2", "B", "S01", "Architecture", "IN_SCOPE", duration=DurationRange(Decimal("2"), Decimal("2"), Decimal("2"), "Estimate"), resource_needs=needs)
        schedule = calculate_schedule((a, b))
        assessment = assess_resources((a, b), schedule, (ResourceCapacity("Architect", Decimal("1"), "FTE"),))
        self.assertEqual(assessment.status, "BLOCKED")
        self.assertTrue(assessment.overloads)

    def test_missing_resource_capacity_remains_unknown(self):
        needs = (ResourceNeed("BIM Modeler", Decimal("0.5"), "FTE"),)
        a = PlanningTask("A", "1", "A", "S00", "Architecture", "IN_SCOPE", duration=DurationRange(Decimal("1"), Decimal("1"), Decimal("1"), "Estimate"), resource_needs=needs)
        schedule = calculate_schedule((a,))
        assessment = assess_resources((a,), schedule, ())
        self.assertEqual(assessment.status, "INCOMPLETE")
        self.assertEqual(assessment.missing_capacity, ("BIM Modeler (FTE)",))

    def test_unpriced_cost_is_not_silently_zero(self):
        line = CostLine("C-01", "Concrete", Decimal("10"), "m3", None, "IDR", None, None, None)
        result = estimate_cost((line,), expected_currency="IDR", expected_region="Makassar")
        self.assertEqual(result.status, "UNPRICED")
        self.assertEqual(result.priced_subtotal, Decimal("0"))
        self.assertEqual(result.unpriced_item_ids, ("C-01",))

    def test_cost_requires_region_date_and_source(self):
        verified_price = SourceRef(locator="price-source://official-or-verified", source_type="PRICE_SOURCE", evidence_state=EvidenceState.SOURCE_VERIFIED)
        line = CostLine("C-02", "Ready-mix concrete", Decimal("10"), "m3", Decimal("950000"), "IDR", "Makassar", "2026-12-01", verified_price)
        result = estimate_cost((line,), expected_currency="IDR", expected_region="Makassar")
        self.assertEqual(result.status, "PRICED_WITH_SOURCE_BASIS")
        self.assertEqual(result.priced_subtotal, Decimal("9500000"))

    def test_change_impact_propagates_downstream(self):
        plan = self.engine.compile(
            self.brief,
            included_stages={f"S{i:02d}" for i in range(14)},
            requirement_to_stages={"REQ-001": {"S03"}},
        )
        affected = self.engine.impact_of_requirement_change(plan, {"REQ-001"})
        self.assertIn("PRJ-001:r1:S03", affected)
        self.assertIn("PRJ-001:r1:S13", affected)

    def test_store_persists_project_and_plan_idempotently(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = SQLiteReferenceStore(Path(tmp) / "planning.db")
            try:
                store.save_project(self.brief)
                plan = self.engine.compile(self.brief)
                digest = store.save_plan(plan)
                self.assertEqual(store.save_plan(plan), digest)
                snapshot = store.get_plan_snapshot(plan.plan_id)
                self.assertEqual(len(snapshot["tasks"]), 14)
            finally:
                store.close()

    def test_store_rejects_same_revision_different_brief(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = SQLiteReferenceStore(Path(tmp) / "planning.db")
            try:
                store.save_project(self.brief)
                changed = replace(self.brief, brief_text="Changed without a revision bump")
                with self.assertRaises(StaleBaselineError):
                    store.save_project(changed)
            finally:
                store.close()

    def test_bim_execution_requires_project_approval_receipt(self):
        proposal = BimIRProposal("PROP-1", "PRJ-001", "PLAN-1", "a"*64, "model-r1", "DRAFT", (BimChange("CH-1", "UPDATE", "IfcWall", "W-1", {"Name":"Wall"}),))
        with self.assertRaises(ExecutionDeniedError):
            execute_proposal(proposal, adapter=None, approved_by=None, approval_receipt_ref=None,
                             approval_scope_digest=None, expected_model_revision="model-r1", idempotency_key="PRJ-001:PROP-1")

    def test_no_bim_adapter_means_not_dispatched_not_success(self):
        proposal = BimIRProposal("PROP-2", "PRJ-001", "PLAN-1", "b"*64, "model-r1", "APPROVED_FOR_EXECUTION", (BimChange("CH-2", "CREATE", "IfcWall", None, {"Name":"Wall"}),))
        receipt = execute_proposal(proposal, adapter=None, approved_by="PROJECT_OWNER",
                                   approval_receipt_ref="approval://project-owner/receipt-001",
                                   approval_scope_digest=proposal_digest(proposal),
                                   expected_model_revision="model-r1", idempotency_key="PRJ-001:PROP-2")
        self.assertEqual(receipt.status, "NOT_DISPATCHED")
        self.assertIsNone(receipt.output_digest)

    def test_bim_proposal_cannot_target_stale_model_revision(self):
        proposal = BimIRProposal("PROP-3", "PRJ-001", "PLAN-1", "c"*64, "model-r1", "APPROVED_FOR_EXECUTION", (BimChange("CH-3", "CREATE", "IfcWall", None, {"Name":"Wall"}),))
        with self.assertRaises(StaleBaselineError):
            execute_proposal(proposal, adapter=None, approved_by="PROJECT_OWNER",
                             approval_receipt_ref="approval://project-owner/receipt-001",
                             approval_scope_digest=proposal_digest(proposal),
                             expected_model_revision="model-r2", idempotency_key="PRJ-001:PROP-3")

    def test_bim_execution_requires_exact_proposal_digest(self):
        proposal = BimIRProposal("PROP-4", "PRJ-001", "PLAN-1", "d"*64, "model-r1", "APPROVED_FOR_EXECUTION", (BimChange("CH-4", "CREATE", "IfcWall", None, {"Name":"Wall"}),))
        with self.assertRaises(ExecutionDeniedError):
            execute_proposal(proposal, adapter=None, approved_by="PROJECT_OWNER",
                             approval_receipt_ref="approval://project-owner/receipt-004",
                             approval_scope_digest="0"*64, expected_model_revision="model-r1",
                             idempotency_key="PRJ-001:PROP-4")

    def test_adapter_calls_are_reused_by_idempotency_receipt(self):
        class FakeAdapter:
            adapter_id = "test-bim-adapter"
            adapter_version = "0.0.1"
            calls = 0
            def apply(self, proposal, *, idempotency_key):
                self.calls += 1
                return "APPLIED", "e"*64
        proposal = BimIRProposal("PROP-5", "PRJ-001", "PLAN-1", "e"*64, "model-r1", "APPROVED_FOR_EXECUTION", (BimChange("CH-5", "CREATE", "IfcWall", None, {"Name":"Wall"}),))
        adapter = FakeAdapter()
        registry = InMemoryReceiptRegistry()
        args = dict(adapter=adapter, approved_by="PROJECT_OWNER",
                    approval_receipt_ref="approval://project-owner/receipt-005",
                    approval_scope_digest=proposal_digest(proposal),
                    expected_model_revision="model-r1", idempotency_key="PRJ-001:PROP-5",
                    receipt_registry=registry)
        first = execute_proposal(proposal, **args)
        second = execute_proposal(proposal, **args)
        self.assertEqual(first, second)
        self.assertEqual(adapter.calls, 1)


if __name__ == "__main__":
    unittest.main()
