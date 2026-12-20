# SPDX-License-Identifier: Apache-2.0
import unittest

from tools.project_planning.reference_engine import (
    PlanningValidationError, analyze_resource_capacity, build_bim_work_package,
    calculate_cost, validate_and_schedule, verify_execution_receipt
)

class ScheduleTests(unittest.TestCase):
    def test_cpm_and_critical_path(self):
        out = validate_and_schedule([
            {"task_id":"A","duration_days":3,"dependencies":[]},
            {"task_id":"B","duration_days":4,"dependencies":[{"predecessor_id":"A","type":"FS","lag_days":0}]},
            {"task_id":"C","duration_days":2,"dependencies":[{"predecessor_id":"A","type":"FS","lag_days":0}]},
            {"task_id":"D","duration_days":1,"dependencies":[
                {"predecessor_id":"B","type":"FS","lag_days":0},
                {"predecessor_id":"C","type":"FS","lag_days":0}]}
        ])
        self.assertEqual(out["project_duration_days"], 8)
        self.assertEqual(out["critical_task_ids"], ["A","B","D"])
        self.assertEqual(next(x for x in out["schedule"] if x["task_id"]=="C")["total_float"], 2)

    def test_cycle_unknown_predecessor_and_unknown_duration_fail(self):
        cycle = [
            {"task_id":"A","duration_days":1,"dependencies":[{"predecessor_id":"B","type":"FS","lag_days":0}]},
            {"task_id":"B","duration_days":1,"dependencies":[{"predecessor_id":"A","type":"FS","lag_days":0}]}
        ]
        with self.assertRaises(PlanningValidationError): validate_and_schedule(cycle)
        with self.assertRaises(PlanningValidationError):
            validate_and_schedule([{"task_id":"A","duration_days":1,"dependencies":[{"predecessor_id":"X","type":"FS","lag_days":0}]}])
        with self.assertRaises(PlanningValidationError):
            validate_and_schedule([{"task_id":"A","duration_days":None,"dependencies":[]}])

    def test_non_fs_dependency_rejected(self):
        with self.assertRaises(PlanningValidationError):
            validate_and_schedule([{"task_id":"A","duration_days":1,"dependencies":[]},
              {"task_id":"B","duration_days":1,"dependencies":[{"predecessor_id":"A","type":"SS","lag_days":0}]}])

class ResourceCostTests(unittest.TestCase):
    def test_resource_overallocation_is_reported_not_levelled(self):
        out = analyze_resource_capacity(
            [{"resource_id":"R","capacity_units":1}],
            [{"resource_id":"R","start_day":0,"finish_day":2,"units":0.75},
             {"resource_id":"R","start_day":1,"finish_day":3,"units":0.5}]
        )
        self.assertTrue(out["overallocated"])
        self.assertEqual(out["overloads"][0]["day"], 1)
        self.assertFalse(out["leveling_performed"])

    def test_cost_arithmetic_requires_provenance_and_single_currency(self):
        line = {"cost_line_id":"C1","quantity":"2.5","unit":"m3","unit_rate":"10.20",
                "currency":"IDR","region":"Makassar","rate_date":"2026-12-18","rate_source":"source://rate"}
        self.assertEqual(calculate_cost([line])["total"], "25.500")
        with self.assertRaises(PlanningValidationError): calculate_cost([{**line,"rate_source":""}])
        with self.assertRaises(PlanningValidationError): calculate_cost([line,{**line,"cost_line_id":"C2","currency":"USD"}])

class HandoffTests(unittest.TestCase):
    def package(self, status="APPROVED_FOR_EXECUTION", operations=None):
        return build_bim_work_package(
            work_package_id="WP-1", project_id="P-1", project_revision=2,
            baseline_id="BL-1", baseline_digest="sha256:"+"a"*64, baseline_status=status,
            bim_ir_id="IR-1", bim_ir_digest="sha256:"+"b"*64,
            target_model_id="M-1", target_model_revision="r3",
            operations=operations or [{"operation":"create_space","target_ref":"storey:1","parameters":{"name":"Living"}}],
            idempotency_key="idem-key-123")

    def test_baseline_must_be_approved_and_ops_allowlisted(self):
        with self.assertRaises(PlanningValidationError): self.package("DRAFT")
        with self.assertRaises(PlanningValidationError):
            self.package(operations=[{"operation":"run_script","target_ref":"x","parameters":{}}])
        with self.assertRaises(PlanningValidationError):
            self.package(operations=[{"operation":"set_property","target_ref":"x","parameters":{"script":"bad"}}])

    def test_package_digest_and_receipt_binding(self):
        package = self.package()
        self.assertEqual(len(package["scope_digest"]), 71)
        receipt = {k:package[k] for k in ("work_package_id","idempotency_key","scope_digest",
            "baseline_digest","target_model_id","target_model_revision")}
        receipt.update({"status":"SUCCEEDED","result_model_revision":"r4"})
        self.assertFalse(verify_execution_receipt(package,receipt)["engineering_verified"])
        receipt["target_model_revision"] = "stale"
        with self.assertRaises(PlanningValidationError): verify_execution_receipt(package,receipt)

    def test_failed_receipt_requires_failure_payload(self):
        package = self.package()
        receipt = {k:package[k] for k in ("work_package_id","idempotency_key","scope_digest",
            "baseline_digest","target_model_id","target_model_revision")}
        receipt["status"] = "FAILED"
        with self.assertRaises(PlanningValidationError): verify_execution_receipt(package,receipt)
        receipt["failure"] = {"code":"ENGINE_ERROR"}
        self.assertTrue(verify_execution_receipt(package,receipt)["binding_valid"])

if __name__ == "__main__":
    unittest.main()
