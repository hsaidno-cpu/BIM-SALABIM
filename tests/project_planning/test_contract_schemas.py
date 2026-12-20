# SPDX-License-Identifier: Apache-2.0
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import ValidationError

SCHEMAS = Path(__file__).resolve().parents[2] / "docs" / "contracts" / "project-planning"
FORMATS = FormatChecker()

def load_schema(name):
    return json.loads((SCHEMAS / name).read_text(encoding="utf-8"))

class SchemaTests(unittest.TestCase):
    def test_all_contracts_are_valid_draft_2020_12_schemas(self):
        for path in sorted(SCHEMAS.glob("*.schema.json")):
            with self.subTest(path=path.name):
                Draft202012Validator.check_schema(json.loads(path.read_text(encoding="utf-8")))

    def test_project_record_valid_and_invalid_instances(self):
        schema = load_schema("project.schema.json")
        good = {
            "schema_version": "0.1.0", "project_id": "P-1", "project_revision": 1,
            "status": "DISCOVERY",
            "brief_revision": {
                "brief_id": "B-1", "revision": 1, "raw_text": "Residential project",
                "created_at": "2026-12-18T00:00:00Z",
                "provenance": {
                    "class": "USER_PROVIDED", "source_id": "USER-1",
                    "source_revision": "1", "confirmation": "CONFIRMED"
                }
            },
            "sources": [],
            "requirements": [{
                "requirement_id": "REQ-1", "kind": "SPATIAL",
                "statement": "Three bedrooms", "priority": "MUST",
                "status": "CONFIRMED",
                "provenance": {
                    "class": "USER_PROVIDED", "source_id": "USER-1",
                    "source_revision": "1", "confirmation": "CONFIRMED"
                },
                "depends_on": []
            }],
            "constraints": [], "assumptions": []
        }
        Draft202012Validator(schema, format_checker=FORMATS).validate(good)
        bad = json.loads(json.dumps(good))
        bad["brief_revision"]["revision"] = 0
        with self.assertRaises(ValidationError):
            Draft202012Validator(schema, format_checker=FORMATS).validate(bad)

    def test_planning_baseline_valid_and_invalid_dependency(self):
        schema = load_schema("planning-baseline.schema.json")
        good = {
            "schema_version": "0.1.0", "baseline_id": "BL-1",
            "project_id": "P-1", "project_revision": 1, "status": "DRAFT",
            "tasks": [{
                "task_id": "T-1", "name": "Discovery", "duration_days": 2,
                "status": "PLANNED", "dependencies": [],
                "required_inputs": [], "expected_outputs": ["brief"],
                "acceptance_criteria": ["brief is recorded"]
            }],
            "milestones": [], "resources": [], "assignments": [], "cost_lines": []
        }
        Draft202012Validator(schema, format_checker=FORMATS).validate(good)
        bad = json.loads(json.dumps(good))
        bad["tasks"][0]["dependencies"] = [{
            "predecessor_id": "T-2", "type": "SS", "lag_days": 0
        }]
        with self.assertRaises(ValidationError):
            Draft202012Validator(schema, format_checker=FORMATS).validate(bad)

    def test_bim_work_package_allowlist_and_receipt_failure_contract(self):
        schema = load_schema("bim-execution.schema.json")
        package = {
            "entity_type": "BIM_WORK_PACKAGE", "schema_version": "0.1.0",
            "work_package_id": "WP-1", "project_id": "P-1", "project_revision": 1,
            "baseline_id": "BL-1", "baseline_digest": "sha256:" + "a" * 64,
            "bim_ir_id": "IR-1", "bim_ir_digest": "sha256:" + "b" * 64,
            "target_model_id": "MODEL-1", "target_model_revision": "r1",
            "operations": [{
                "operation": "create_space", "target_ref": "storey:1",
                "parameters": {"name": "Living"}
            }],
            "idempotency_key": "idem-key-123",
            "scope_digest": "sha256:" + "c" * 64, "status": "DRAFT"
        }
        Draft202012Validator(schema, format_checker=FORMATS).validate(package)
        bad = json.loads(json.dumps(package))
        bad["operations"][0]["operation"] = "run_script"
        with self.assertRaises(ValidationError):
            Draft202012Validator(schema, format_checker=FORMATS).validate(bad)

        failed_receipt = {
            "entity_type": "BIM_EXECUTION_RECEIPT", "schema_version": "0.1.0",
            "work_package_id": "WP-1", "idempotency_key": "idem-key-123",
            "scope_digest": "sha256:" + "c" * 64,
            "baseline_digest": "sha256:" + "a" * 64,
            "target_model_id": "MODEL-1", "target_model_revision": "r1",
            "adapter_id": "adapter-1", "adapter_version": "1.0",
            "status": "FAILED", "started_at": "2026-12-18T00:00:00Z",
            "finished_at": "2026-12-18T00:00:01Z", "failure": None
        }
        with self.assertRaises(ValidationError):
            Draft202012Validator(schema, format_checker=FORMATS).validate(failed_receipt)
        failed_receipt["failure"] = {"code": "ENGINE_FAILURE"}
        Draft202012Validator(schema, format_checker=FORMATS).validate(failed_receipt)

if __name__ == "__main__":
    unittest.main()
