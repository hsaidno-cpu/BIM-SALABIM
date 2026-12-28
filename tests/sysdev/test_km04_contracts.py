# SPDX-License-Identifier: Apache-2.0
"""KM-04 typed contract and OHPI domain acceptance mapping tests."""
import json
import sys
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator,FormatChecker

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"tools"/"sysdev"))
from validate_contracts import validate_authorization_binding
CONTRACTS=ROOT/"tools"/"sysdev"/"contracts"
OHPI=ROOT/"plugins"/"bim-salabim-sysdev"/"references"/"open-horizon-intelligence"
NAMES=("intent","source","requirement","work-package","decision","authorization-reference","execution-receipt","evidence","lifecycle-state")
EXPECTED={f"OHPI-SD-{i:02d}" for i in range(1,13)}

def read(path): return json.loads(path.read_text(encoding="utf-8"))

class KM04ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index=read(CONTRACTS/"contract-index.json")
        cls.ownership=read(CONTRACTS/"ownership-map.json")
        cls.matrix=read(CONTRACTS/"domain-oracle-matrix.json")
        cls.map=read(OHPI/"domain-map.json")
    def test_nine_schemas_are_valid_and_indexed(self):
        self.assertEqual(len(self.index["contracts"]),9)
        indexed={entry["name"]:entry["version"] for entry in self.index["contracts"]}
        for name in NAMES:
            schema=read(CONTRACTS/f"{name}.schema.json")
            Draft202012Validator.check_schema(schema)
            self.assertIn("contract_version",schema["required"])
            self.assertEqual(indexed[name],schema["properties"]["contract_version"]["const"])

    def test_contract_versions_and_compatibility_policy_are_synchronized(self):
        indexed={entry["name"]:entry["version"] for entry in self.index["contracts"]}
        self.assertEqual(self.index["contract_version"],"0.2.0")
        policy=(CONTRACTS/"compatibility-policy.md").read_text(encoding="utf-8")
        self.assertIn("Policy v"+self.index["contract_version"],policy.splitlines()[0])
        self.assertIn("typed envelope 0.1.0 → 0.2.0",policy)
        for name in NAMES:
            version=self.index["contracts"][[x["name"] for x in self.index["contracts"]].index(name)]["version"]
            schema=read(CONTRACTS/f"{name}.schema.json")
            self.assertEqual(schema["properties"]["contract_version"]["const"],version)
            for fixture_kind in ("valid","invalid"):
                fixture=read(CONTRACTS/"fixtures"/fixture_kind/f"{name}.json")
                self.assertEqual(fixture["contract_version"],version)
        binding=read(CONTRACTS/"fixtures"/"valid"/"write-authorization-binding.json")
        self.assertEqual(binding["authorization_reference"]["contract_version"],indexed["authorization-reference"])
        self.assertEqual(binding["execution_receipt"]["contract_version"],indexed["execution-receipt"])
        self.assertEqual(binding["ci_evidence"]["contract_version"],indexed["evidence"])
        legacy=read(ROOT/"docs"/"contracts"/"execution-input-contract.json")
        self.assertEqual(legacy["schema_version"],"1.0.0")
        self.assertEqual(len(legacy["contracts"]),27)
    def test_positive_and_negative_fixtures_cover_every_envelope(self):
        for name in NAMES:
            validator=Draft202012Validator(read(CONTRACTS/f"{name}.schema.json"),format_checker=FormatChecker())
            self.assertEqual(list(validator.iter_errors(read(CONTRACTS/"fixtures"/"valid"/f"{name}.json"))),[],name)
            self.assertTrue(list(validator.iter_errors(read(CONTRACTS/"fixtures"/"invalid"/f"{name}.json"))),name)
    def test_domain_oracle_matrix_covers_exactly_twelve_profiles(self):
        rows={x["domain_id"]:x for x in self.matrix["domains"]}
        canonical={x["id"]:x for x in self.map["domains"]}
        self.assertEqual(set(rows),EXPECTED)
        self.assertEqual(set(canonical),EXPECTED)
        for did,row in rows.items():
            self.assertEqual(row["acceptance_oracle"],canonical[did]["oracle"])
            for field in ("owner_role","lead_skill_family","skill_families","supported_scope","activation_triggers","inputs","outputs","dependencies","permission_boundary","failure_behavior","acceptance_criteria","evidence_requirements"):
                self.assertTrue(row.get(field),(did,field))
    def test_stage_sequence_guardrails_are_preserved(self):
        stages=self.map["sequencing_baseline"]["stages"]
        self.assertEqual(set(stages[0]["primary_domains"]),{"OHPI-SD-01","OHPI-SD-03","OHPI-SD-04","OHPI-SD-05","OHPI-SD-07"})
        self.assertEqual(set(stages[0]["guardrail_domains"]),{"OHPI-SD-02","OHPI-SD-09"})
        self.assertEqual(set(stages[1]["primary_domains"]),{"OHPI-SD-06","OHPI-SD-08","OHPI-SD-11"})
        self.assertIn("OHPI-SD-10",stages[1]["conditional_domains"])
        self.assertEqual(set(stages[2]["primary_domains"]),{"OHPI-SD-12"})
    def test_authority_and_ledger_ownership_are_not_duplicated(self):
        records={x["contract"]:x for x in self.ownership["record_ownership"]}
        self.assertEqual(set(records),{"Intent","Source","Requirement","WorkPackage","Decision","AuthorizationReference","ExecutionReceipt","Evidence","LifecycleState"})
        self.assertIn("HSO when accepted",records["ExecutionReceipt"]["execution_ledger_owner"])
        self.assertIn("no local",records["ExecutionReceipt"]["execution_ledger_owner"])
        authorities={x["concern"]:x["owner"] for x in self.ownership["authorities"]}
        self.assertEqual(authorities["human_approval_authority"],"GOV-01")
        self.assertEqual(authorities["product_local_routing"],"BSO-00")
        self.assertEqual(authorities["capability_identity_and_lifecycle_registry"],"HSAR")
    def test_existing_27_field_input_contract_is_unchanged(self):
        legacy=read(ROOT/"docs"/"contracts"/"execution-input-contract.json")
        self.assertEqual(legacy["schema_version"],"1.0.0")
        self.assertEqual(len(legacy["contracts"]),27)
    def test_nested_contract_boundaries_fail_closed(self):
        cases = [
            ("intent", lambda x: x["scope"].update({"unexpected": "value"})),
            ("source", lambda x: x["revision"].update({"commit_sha": "not-a-sha"})),
            ("requirement", lambda x: x["domain_ids"].__setitem__(0, "OHPI-SD-99")),
            ("work-package", lambda x: x.update({"environment": "UNDECLARED_ENVIRONMENT"})),
            ("decision", lambda x: (x.update({"human_decision_required": True}), x.update({"authority_boundary": "NONE"}))),
            ("authorization-reference", lambda x: x.update({"authority": "SYSDEV"})),
            ("execution-receipt", lambda x: (x.update({"operation": "WRITE"}), x.update({"authorization_reference_id": ""}))),
            ("evidence", lambda x: x["reviewer"].update({"independence": "UNDECLARED"})),
            ("lifecycle-state", lambda x: x.update({"deployment_state": "PRODUCTION"})),
        ]
        for name, mutate in cases:
            schema = read(CONTRACTS / f"{name}.schema.json")
            instance = read(CONTRACTS / "fixtures" / "valid" / f"{name}.json")
            mutate(instance)
            issues = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(instance))
            self.assertTrue(issues, name)

    def test_domain_map_is_validated_against_strict_schema(self):
        schema = read(OHPI / "domain-contract.schema.json")
        Draft202012Validator.check_schema(schema)
        self.assertEqual(list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(self.map)), [])
        invalid = json.loads(json.dumps(self.map))
        invalid["domains"][0]["unknown_field"] = True
        self.assertTrue(list(Draft202012Validator(schema).iter_errors(invalid)))

    def test_stage_one_cannot_target_production_or_mutation(self):
        schema=read(CONTRACTS/"work-package.schema.json")
        instance=read(CONTRACTS/"fixtures"/"valid"/"work-package.json")
        instance["environment"]="PRODUCTION"
        self.assertTrue(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(instance)))
        instance=read(CONTRACTS/"fixtures"/"valid"/"work-package.json")
        instance["permission_profile"]="AUTHORIZED_TRANSFORMATION"
        self.assertTrue(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(instance)))

    def test_source_revision_and_evidence_revision_are_sha_bound(self):
        source_schema=read(CONTRACTS/"source.schema.json")
        source=read(CONTRACTS/"fixtures"/"valid"/"source.json")
        source["revision"]["commit_sha"]="not-a-sha"
        self.assertTrue(list(Draft202012Validator(source_schema,format_checker=FormatChecker()).iter_errors(source)))
        evidence_schema=read(CONTRACTS/"evidence.schema.json")
        evidence=read(CONTRACTS/"fixtures"/"valid"/"evidence.json")
        evidence["source_revision"]["commit_sha"]="not-a-sha"
        self.assertTrue(list(Draft202012Validator(evidence_schema,format_checker=FormatChecker()).iter_errors(evidence)))

    def test_domain_map_declared_root_fields_are_schema_bound(self):
        schema=read(OHPI/"domain-contract.schema.json")
        self.assertEqual(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(self.map)),[])
        invalid=json.loads(json.dumps(self.map))
        invalid["execution_authority"]="SYSDEV"
        self.assertTrue(list(Draft202012Validator(schema).iter_errors(invalid)))

    def test_four_lifecycle_axes_remain_orthogonal(self):
        required=set(read(CONTRACTS/"lifecycle-state.schema.json")["required"])
        self.assertTrue({"development_maturity","evidence_confidence","authorization_scope","deployment_state"}.issubset(required))

    def test_write_receipt_requires_action_id_and_base_sha(self):
        schema=read(CONTRACTS/"execution-receipt.schema.json")
        instance=read(CONTRACTS/"fixtures"/"valid"/"execution-receipt.json")
        instance["operation"]="WRITE"
        instance["authorization_reference_id"]="AUTH-SYSDEV-WRITE-001"
        instance["base_sha"]="a"*64
        instance["action_id"]=None
        self.assertTrue(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(instance)))
        instance["action_id"]="ACT-SYSDEV-WRITE-001"
        instance.pop("base_sha")
        self.assertTrue(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(instance)))
        instance["base_sha"]="a"*64
        self.assertEqual(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(instance)),[])

    def test_independent_review_requires_identified_reviewer(self):
        schema=read(CONTRACTS/"evidence.schema.json")
        evidence=read(CONTRACTS/"fixtures"/"valid"/"evidence.json")
        evidence["reviewer"]["independence"]="INDEPENDENT"
        evidence["reviewer"]["identity"]=None
        self.assertTrue(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(evidence)))

        evidence["evidence_type"]="INDEPENDENT_REVIEW"
        evidence["reviewer"]["identity"]="reviewer@example.invalid"
        evidence["reviewer"]["independence"]="NOT_REVIEWED"
        self.assertTrue(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(evidence)))

        evidence["reviewer"]["independence"]="INDEPENDENT"
        self.assertEqual(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(evidence)),[])

    def test_cross_envelope_authorization_binding_rejects_tampering(self):
        pair=read(CONTRACTS/"fixtures"/"valid"/"write-authorization-binding.json")
        self.assertEqual(validate_authorization_binding(
            pair["execution_receipt"],pair["authorization_reference"],[pair["ci_evidence"]]
        ),[])

        mutations=(
            ("action_id",lambda p:p["execution_receipt"].update(action_id="ACT-OTHER")),
            ("authorization_reference_id",lambda p:p["execution_receipt"].update(authorization_reference_id="AUTH-OTHER")),
            ("target_repository",lambda p:p["execution_receipt"].update(target_repository="other/repository")),
            ("operation",lambda p:p["execution_receipt"].update(operation="BUILD")),
            ("base_sha",lambda p:p["execution_receipt"].update(base_sha="f"*64)),
            ("exact_head_sha",lambda p:p["execution_receipt"]["source_revision"].update(commit_sha="f"*64)),
            ("scope_digest",lambda p:p["execution_receipt"].update(scope_digest="sha256:"+"f"*64)),
            ("CI_digest",lambda p:p["ci_evidence"].update(digest="sha256:"+"f"*64)),
            ("CI_result",lambda p:p["ci_evidence"].update(result="FAIL")),
            ("expired_authorization",lambda p:p["authorization_reference"].update(expires_at="2026-12-21T01:59:59Z")),
            ("nonce_reuse",lambda p:p["authorization_reference"].update(nonce_state="UNUSED")),
            ("unapproved_decision",lambda p:p["authorization_reference"].update(decision="REJECTED")),
        )
        for label,mutate in mutations:
            altered=json.loads(json.dumps(pair))
            mutate(altered)
            errors=validate_authorization_binding(
                altered["execution_receipt"],altered["authorization_reference"],[altered["ci_evidence"]]
            )
            self.assertTrue(errors,label)


    def test_expiry_boundary_is_exclusive(self):
        pair=read(CONTRACTS/"fixtures"/"valid"/"write-authorization-binding.json")
        pair["authorization_reference"]["expires_at"]=pair["execution_receipt"]["started_at"]
        errors=validate_authorization_binding(
            pair["execution_receipt"],pair["authorization_reference"],[pair["ci_evidence"]]
        )
        self.assertTrue(any("at or after authorization expiry" in error for error in errors))

    def test_migrate_and_migration_are_cross_envelope_compatible(self):
        authorization_schema=read(CONTRACTS/"authorization-reference.schema.json")
        receipt_schema=read(CONTRACTS/"execution-receipt.schema.json")
        for authorization_operation,receipt_operation in (
            ("MIGRATE","MIGRATE"),
            ("MIGRATION","MIGRATION"),
            ("MIGRATE","MIGRATION"),
            ("MIGRATION","MIGRATE"),
        ):
            pair=read(CONTRACTS/"fixtures"/"valid"/"write-authorization-binding.json")
            pair["authorization_reference"]["operation"]=authorization_operation
            pair["execution_receipt"]["operation"]=receipt_operation
            label=f"authorization={authorization_operation}, receipt={receipt_operation}"
            self.assertEqual(
                list(Draft202012Validator(authorization_schema,format_checker=FormatChecker()).iter_errors(pair["authorization_reference"])),
                [],label
            )
            self.assertEqual(
                list(Draft202012Validator(receipt_schema,format_checker=FormatChecker()).iter_errors(pair["execution_receipt"])),
                [],label
            )
            self.assertEqual(
                validate_authorization_binding(pair["execution_receipt"],pair["authorization_reference"],[pair["ci_evidence"]]),
                [],label
            )

    def test_migration_alias_requires_write_authorization_bindings(self):
        schema=read(CONTRACTS/"execution-receipt.schema.json")
        validator=Draft202012Validator(schema,format_checker=FormatChecker())
        fixture=read(CONTRACTS/"fixtures"/"valid"/"execution-receipt.json")
        for operation in ("MIGRATE","MIGRATION"):
            bound=json.loads(json.dumps(fixture))
            bound.update({
                "operation": operation,
                "authorization_reference_id": "AUTH-SYSDEV-MIGRATION-001",
                "action_id": "ACT-SYSDEV-MIGRATION-001",
                "base_sha": "a"*64,
            })
            self.assertEqual(list(validator.iter_errors(bound)), [], operation)
            for field in ("authorization_reference_id","action_id","base_sha"):
                for mutation in ("missing","null","empty"):
                    altered=json.loads(json.dumps(bound))
                    if mutation=="missing":
                        altered.pop(field)
                    elif mutation=="null":
                        altered[field]=None
                    else:
                        altered[field]=""
                    with self.subTest(operation=operation,field=field,mutation=mutation):
                        self.assertTrue(list(validator.iter_errors(altered)), (operation,field,mutation))

    def test_empty_included_intent_scope_is_rejected(self):
        schema=read(CONTRACTS/"intent.schema.json")
        instance=read(CONTRACTS/"fixtures"/"valid"/"intent.json")
        instance["scope"]["included"]=[]
        self.assertTrue(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(instance)))

if __name__=="__main__": unittest.main()
