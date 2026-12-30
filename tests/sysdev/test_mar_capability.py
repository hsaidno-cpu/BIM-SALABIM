# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import contextlib
import copy
import io
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "tools" / "sysdev"
sys.path.insert(0, str(TOOLS))

# The production integration imports the existing SYSDEV compiler. Unit tests
# isolate MAR's adapter contract with a deterministic compiler stub; the
# existing SYSDEV suite owns tests for the real repository compiler.
_stub = types.ModuleType("repository_context_compiler")
class _ContextCompilationError(RuntimeError):
    pass

_compiler_result = None

def _compile_repository_context(*args, **kwargs):
    if isinstance(_compiler_result, Exception):
        raise _compiler_result
    return copy.deepcopy(_compiler_result)

_stub.ContextCompilationError = _ContextCompilationError
_stub.compile_repository_context = _compile_repository_context
_previous_compiler_module = sys.modules.get("repository_context_compiler")
sys.modules["repository_context_compiler"] = _stub
_readonly_stub = types.ModuleType("readonly_vertical_slice")
_state_snapshot = {"head_sha": "a" * 64, "status_clean": True, "refs_digest": "sha256:" + "r" * 64}

def _readonly_state_snapshot(repo):
    return copy.deepcopy(_state_snapshot)

_readonly_stub.snapshot = _readonly_state_snapshot
_previous_readonly_module = sys.modules.get("readonly_vertical_slice")
sys.modules["readonly_vertical_slice"] = _readonly_stub

from mar.benchmarks import evaluate_benchmark, list_benchmarks, load_benchmark_corpus
from mar.cli import main as mar_main
from mar.comparison import compare_snapshots
from mar.contracts import ContractValidationError, validate_contract
from mar.evidence import build_evidence_envelope, contains_secret_fields, redact_secrets
from mar.failure_intelligence import classify_event, confirm_root_cause
from mar.forensics import ForensicError, inspect_repository, path_collisions
import mar.forensics as mar_forensics
# Let the dedicated integration test import the real source compiler/runner in the target repository.
if _previous_compiler_module is None:
    sys.modules.pop("repository_context_compiler", None)
else:
    sys.modules["repository_context_compiler"] = _previous_compiler_module
if _previous_readonly_module is None:
    sys.modules.pop("readonly_vertical_slice", None)
else:
    sys.modules["readonly_vertical_slice"] = _previous_readonly_module
from mar.handoff import build_hso_review_packet
from mar.identity import reconcile_identities
from mar.preflight import PreflightError, check_plan_freshness, compile_migration_plan, topological_order, validate_migration_plan
from mar.recovery_simulation import SimulationError, simulate_recovery
from mar.workbench import build_workbench_projection


def sha(seed: str, length: int = 64) -> str:
    return (seed * length)[:length]


def source_file(path: str, digest: str, *, mode: str = "100644") -> dict:
    return {"path": path, "mode": mode, "object_type": "blob", "git_object_id": sha(digest, 64),
            "git_object_format": "sha256", "byte_length": len(digest),
            "raw_content_sha256": "sha256:" + sha(digest, 64), "read_state": "READABLE", "classification": "SOURCE"}


def snapshot(commit: str, files: list[dict], *, enumeration: str = "COMPLETE", access: str = "READABLE") -> dict:
    return {"schema_version": "0.1.0", "snapshot_id": "MAR-SNP-" + commit[:20],
            "source": {"repository_id": "acme/repo", "canonical_locator": "https://github.com/acme/repo",
                       "commit_sha": commit, "tree_sha": sha("b", 64), "git_object_format": "sha256",
                       "manifest_digest": "sha256:" + sha("c", 64), "entry_count": len(files),
                       "blob_count": len(files), "gitlink_count": 0, "total_blob_bytes": sum(x["byte_length"] for x in files),
                       "enumeration_state": enumeration, "access_state": access, "files": copy.deepcopy(files),
                       "dependency_inventory": [], "path_collisions": []}, "limitations": []}


def check(check_id: str, status: str = "PASS") -> dict:
    return {"schema_version": "0.1.0", "check_id": check_id, "check_name": check_id.replace("_", " "),
            "status": status, "mandatory": True, "evidence_refs": [f"fixture://{check_id}"],
            "evaluated_source_refs": ["SRC-TEST"], "reason": "synthetic test observation", "evaluated_at": "2026-12-30T00:00:00Z"}


def source_preflight_spec() -> dict:
    return {"plan_id": "MAR-PLAN-TEST-001", "profile_id": "SOURCE_MIGRATION",
            "profile_inputs": {"source_identity": "acme/repo", "exact_commit_sha": sha("a", 64),
                               "tree_sha": sha("b", 64), "object_format": "sha256", "scope_digest": "sha256:" + sha("c", 64)},
            "source_refs": ["SRC-TEST"],
            "target_ref": {"repository_id": "acme/repo", "commit_sha": sha("a", 64),
                           "tree_sha": sha("b", 64), "object_format": "sha256"},
            "scope": {"included": ["docs/"], "excluded": [".git/", "secrets"]},
            "nodes": [
                {"node_id": "inventory", "node_type": "FORENSIC", "target_ref": "SRC-TEST", "operation_intent": "INVENTORY", "precondition_refs": ["fixture://source"], "verification_refs": ["fixture://inventory-evidence"]},
                {"node_id": "compare", "node_type": "DIFFERENTIAL", "target_ref": "SRC-TEST", "operation_intent": "COMPARE", "precondition_refs": ["fixture://inventory-evidence"], "verification_refs": ["fixture://comparison-evidence"]}
            ],
            "edges": [{"from": "inventory", "to": "compare", "relation": "MUST_PRECEDE", "evidence_refs": ["fixture://dependency-evidence"]}],
            "checks": [check(name) for name in ["SOURCE_IDENTITY", "SOURCE_INTEGRITY", "ENUMERATION_COMPLETENESS",
                                                   "PATH_BLOB_COMPARISON", "ACCESS_BOUNDARY"]],
            "toolchain": [{"name": "python", "version": "3.x"}],
            "verification_requirements": ["Read back target at exact revision"],
            "recovery_constraints": ["No external mutation in MVP"], "limitations": []}


class CanonicalAndEvidenceTests(unittest.TestCase):
    def test_redaction_drops_secret_keys_and_redacts_secret_text(self):
        source = {"access_token": "abc123secret", "note": "Authorization: Bearer verylongtokenvalue", "safe": "visible"}
        redacted = redact_secrets(source)
        self.assertNotIn("access_token", redacted)
        self.assertIn("[REDACTED]", redacted["note"])
        self.assertFalse(contains_secret_fields(redacted))
        self.assertEqual(source["access_token"], "abc123secret")  # input was not mutated

    def test_evidence_envelope_is_contract_valid_and_deterministic_by_result(self):
        payload = {"status": "PASS", "result": {"count": 2}}
        one = build_evidence_envelope(analysis_type="TEST", input_refs=["SRC-1"], result_payload=payload,
            execution_mode="READ_ONLY", repository_refs=[{"repository_id": "acme/repo", "commit_sha": sha("a",64),
            "tree_sha": sha("b",64), "object_format": "sha256", "manifest_digest": "sha256:"+sha("c",64)}])
        two = build_evidence_envelope(analysis_type="TEST", input_refs=["SRC-1"], result_payload=payload,
            execution_mode="READ_ONLY", repository_refs=[{"repository_id": "acme/repo", "commit_sha": sha("a",64),
            "tree_sha": sha("b",64), "object_format": "sha256", "manifest_digest": "sha256:"+sha("c",64)}])
        self.assertEqual(one["result_digest"], two["result_digest"])
        self.assertTrue(one["evidence_id"].startswith("MAR-EVD-"))
        validate_contract("evidence_envelope", one)

    def test_invalid_evidence_mode_is_rejected(self):
        envelope = build_evidence_envelope(analysis_type="TEST", input_refs=[], result_payload={}, execution_mode="READ_ONLY")
        envelope["execution_mode"] = "GOVERNED_EXECUTION"
        with self.assertRaises(ContractValidationError):
            validate_contract("evidence_envelope", envelope)


class ForensicTests(unittest.TestCase):
    def setUp(self):
        global _compiler_result, _state_snapshot
        _state_snapshot = {"head_sha": sha("a", 64), "status_clean": True, "refs_digest": "sha256:" + sha("r", 64)}
        mar_forensics.compile_repository_context = _compile_repository_context
        mar_forensics.ContextCompilationError = _ContextCompilationError
        mar_forensics.readonly_state_snapshot = _readonly_state_snapshot
        self.fake_context = {"source_record": {"source_id": "SRC-REPO-ACME-REPO", "access_state": "READABLE",
            "limitations": [], "revision": {"commit_sha": sha("a",64), "tree_sha": sha("b",64)}},
            "repository_context": {"repository_id": "acme/repo", "canonical_locator": "https://github.com/acme/repo",
                "commit_sha": sha("a",64), "tree_sha": sha("b",64), "git_object_format": "sha256",
                "manifest_digest": "sha256:"+sha("c",64), "entry_count": 2, "blob_count": 2,
                "gitlink_count": 0, "total_blob_bytes": 14, "files": [
                    {"path": "Readme.md", "mode": "100644", "object_type": "blob", "object_id": sha("d",64),
                     "byte_length": 7, "content_digest": "sha256:"+sha("d",64), "read_state": "READABLE", "classification": "DOCUMENTATION"},
                    {"path": "src/core.py", "mode": "100644", "object_type": "blob", "object_id": sha("e",64),
                     "byte_length": 7, "content_digest": "sha256:"+sha("e",64), "read_state": "READABLE", "classification": "SOURCE"}],
                "dependency_inventory": []}}
        _compiler_result = self.fake_context

    def test_inspect_exact_sha_wraps_existing_compiler_and_emits_evidence(self):
        report = inspect_repository(".", sha("a",64), expected_repository="acme/repo")
        self.assertEqual(report["source"]["commit_sha"], sha("a",64))
        self.assertEqual(report["source"]["entry_count"], 2)
        self.assertEqual(report["source"]["files"][0]["git_object_format"], "sha256")
        self.assertFalse(report["source"]["path_collisions"])
        self.assertIn("evidence", report)
        self.assertTrue(report["execution"]["repository_unchanged"])
        self.assertEqual(report["execution"]["state_before_digest"], report["execution"]["state_after_digest"])

    def test_forensic_compiler_blocker_fails_closed(self):
        global _compiler_result
        _compiler_result = _ContextCompilationError("dirty or untracked repository")
        with self.assertRaises(ForensicError):
            inspect_repository(".", sha("a",64))

    def test_changed_repository_fingerprint_blocks_forensic_result(self):
        states = iter([
            {"head_sha": sha("a",64), "status_clean": True, "refs_digest": "before"},
            {"head_sha": sha("a",64), "status_clean": True, "refs_digest": "after"},
        ])
        original = mar_forensics.readonly_state_snapshot
        mar_forensics.readonly_state_snapshot = lambda repo: next(states)
        try:
            with self.assertRaises(ForensicError):
                inspect_repository(".", sha("a",64), expected_repository="acme/repo")
        finally:
            mar_forensics.readonly_state_snapshot = original

    def test_casefold_and_unicode_collisions_are_reported(self):
        rows = [{"path": "Readme.md"}, {"path": "README.md"}, {"path": "cafe\u0301.txt"}, {"path": "caf\u00e9.txt"}]
        collisions = path_collisions(rows)
        self.assertEqual(len(collisions), 2)


class DifferentialAndIdentityTests(unittest.TestCase):
    def test_compare_reports_row_level_deltas_and_preserves_inputs(self):
        baseline = snapshot(sha("a",64), [source_file("a.py", "a"), source_file("b.py", "b")])
        observed = snapshot(sha("d",64), [source_file("a.py", "a"), source_file("c.py", "c")])
        before_digest = json.dumps(baseline, sort_keys=True)
        result = compare_snapshots(baseline, observed)
        self.assertEqual(result["result"], "DIFFERENT")
        self.assertEqual(result["summary"]["UNCHANGED"], 1)
        self.assertEqual(result["summary"]["REMOVED"], 1)
        self.assertEqual(result["summary"]["ADDED"], 1)
        self.assertFalse(result["baseline_mutated"])
        self.assertEqual(before_digest, json.dumps(baseline, sort_keys=True))
        self.assertEqual(result["baseline_ref"]["object_format"], "sha256")

    def test_incomplete_access_never_becomes_pass(self):
        one = snapshot(sha("a",64), [source_file("a.py", "a")], enumeration="PARTIAL")
        two = snapshot(sha("b",64), [source_file("a.py", "a")])
        self.assertEqual(compare_snapshots(one, two)["result"], "PARTIAL")

    def test_cross_repository_comparison_requires_explicit_mapping(self):
        one = snapshot(sha("a",64), [source_file("a.py", "a")])
        two = snapshot(sha("b",64), [source_file("a.py", "a")])
        two["source"]["repository_id"] = "other/repo"
        with self.assertRaises(ValueError):
            compare_snapshots(one, two)

    def test_identity_crosswalk_uses_exact_keys_not_names(self):
        left = [{"entity_type":"skill","namespace":"sysdev","stable_id":"SRC-01","name":"Source Intelligence",
                 "source_ref":"old://source/SRC-01", "evidence_refs":["evidence://old/SRC-01"]}]
        right = [{"entity_type":"skill","namespace":"sysdev","stable_id":"SRC-01","name":"Renamed Source Skill",
                  "source_ref":"new://source/SRC-01", "evidence_refs":["evidence://new/SRC-01"]},
                 {"entity_type":"skill","namespace":"sysdev","stable_id":"NEW-02","name":"Source Intelligence",
                  "source_ref":"new://source/NEW-02", "evidence_refs":["evidence://new/NEW-02"]}]
        result = reconcile_identities(left, right)
        relations = {row["stable_id"]: row["relation"] for row in result["mapping"]}
        self.assertEqual(relations["SRC-01"], "EXACT_MATCH")
        self.assertEqual(relations["NEW-02"], "ADDED")
        self.assertFalse(result["name_similarity_used_as_identity"])

    def test_exact_identity_without_provenance_remains_unverified(self):
        row = {"entity_type":"plugin", "namespace":"hso", "stable_id":"P-01"}
        result = reconcile_identities([row], [row])
        self.assertEqual(result["result"], "PARTIAL")
        self.assertEqual(result["mapping"][0]["relation"], "UNVERIFIED")

    def test_duplicate_identity_rows_are_ambiguous(self):
        row = {"entity_type":"plugin","namespace":"hsmart","stable_id":"HSAR-1", "source_ref":"source://HSAR-1", "evidence_refs":["evidence://HSAR-1"]}
        result = reconcile_identities([row, row], [row])
        self.assertEqual(result["result"], "PARTIAL")
        self.assertEqual(result["unresolved_count"], 1)


class FailureIntelligenceTests(unittest.TestCase):
    def test_missing_configuration_diagnosis_does_not_read_secret_value(self):
        finding = classify_event({"message":"Missing required configuration: HSO_SYNC_TOKEN",
            "status":"FAIL", "evidence_refs":["run://123/job/4"], "affected_targets":["Mission Control"]})
        self.assertEqual(finding["failure_mode"], "MISSING_CONFIGURATION")
        self.assertEqual(finding["domain"], "CONFIGURATION")
        self.assertEqual(finding["root_cause_status"], "HYPOTHESIS")
        self.assertIsNone(finding["confidence"])
        self.assertEqual(finding["causal_hypotheses"][0]["evidence_refs"], ["run://123/job/4"])

    def test_no_evidence_means_no_causal_hypothesis(self):
        finding = classify_event({"message":"rate limit HTTP 429", "status":"FAIL"})
        self.assertEqual(finding["failure_mode"], "RATE_LIMITED")
        self.assertEqual(finding["persistence"], "TRANSIENT")
        self.assertEqual(finding["root_cause_status"], "NOT_INVESTIGATED")
        self.assertEqual(finding["causal_hypotheses"], [])

    def test_contract_mismatch_classified_separately_from_os(self):
        finding = classify_event({"message":"test expected drifted but got driftedFiles KeyError", "status":"FAIL",
            "evidence_refs":["sha://source-test"], "affected_targets":["HSMART"]})
        self.assertEqual(finding["failure_mode"], "CONTRACT_MISMATCH")
        self.assertEqual(finding["domain"], "TEST_CONTRACT")

    def test_root_cause_confirmation_requires_evidence_and_reproduction(self):
        finding = classify_event({"message":"baseline drift observed", "status":"FAIL", "evidence_refs":["evidence://initial"]})
        with self.assertRaises(ValueError):
            confirm_root_cause(finding, {"causal_mechanism":"baseline pin differs"})
        confirmed = confirm_root_cause(finding, {"causal_mechanism":"The pin digest is stale relative to the source blob.",
            "deterministic_reproduction":True, "alternative_hypotheses_reviewed":True,
            "confirmation_evidence_refs":["evidence://reproduction"]})
        self.assertEqual(confirmed["root_cause_status"], "CONFIRMED")
        self.assertEqual(confirmed["causal_hypotheses"][0]["status"], "CONFIRMED")
        self.assertIsNone(confirmed["confidence"])  # confirmation is not a calibrated probability
        self.assertEqual(confirmed["evidence"]["analysis_type"], "ROOT_CAUSE_CONFIRMATION")


class PreflightTests(unittest.TestCase):
    def test_acyclic_plan_is_eligible_for_review_not_authorized(self):
        plan = compile_migration_plan(source_preflight_spec())
        self.assertEqual(plan["decision"], "ELIGIBLE_FOR_HSO_REVIEW")
        self.assertEqual(plan["dependency_graph"]["ordered_node_ids"], ["inventory", "compare"])
        self.assertEqual(plan["execution_mode"], "PLAN_ONLY")
        self.assertIsNone(plan["action_id"])
        self.assertFalse(plan["dispatch_allowed"])
        self.assertFalse(plan["execution_authorized"])
        validate_migration_plan(plan)
        self.assertEqual(build_hso_review_packet(plan)["requested_decision"], "REVIEW_ONLY")

    def test_mandatory_unknown_check_blocks_readiness(self):
        spec = source_preflight_spec()
        spec["checks"][0]["status"] = "UNKNOWN"
        plan = compile_migration_plan(spec)
        self.assertEqual(plan["decision"], "BLOCKED")
        self.assertIn("SOURCE_IDENTITY", plan["hard_blockers"])

    def test_empty_check_set_is_rejected(self):
        spec = source_preflight_spec()
        spec["checks"] = []
        with self.assertRaises(PreflightError):
            compile_migration_plan(spec)

    def test_missing_profile_check_blocks_readiness(self):
        spec = source_preflight_spec()
        spec["checks"] = [item for item in spec["checks"] if item["check_id"] != "ACCESS_BOUNDARY"]
        plan = compile_migration_plan(spec)
        self.assertEqual(plan["decision"], "BLOCKED")
        self.assertIn("PROFILE_CHECKS_MISSING", plan["hard_blockers"])

    def test_hso_packet_rejects_a_plan_with_authorization_flags(self):
        plan = compile_migration_plan(source_preflight_spec())
        plan["execution_authorized"] = True
        with self.assertRaises(Exception):
            build_hso_review_packet(plan)

    def test_cycle_fails_closed_into_blocked_plan(self):
        spec = source_preflight_spec()
        spec["edges"].append({"from":"compare", "to":"inventory", "relation":"MUST_PRECEDE", "evidence_refs":["fixture://cycle-evidence"]})
        plan = compile_migration_plan(spec)
        self.assertEqual(plan["decision"], "BLOCKED")
        self.assertFalse(plan["dependency_graph"]["acyclic"])

    def test_non_source_profile_uses_typed_non_git_target_identity(self):
        spec = source_preflight_spec()
        spec["profile_id"] = "DATABASE_SCHEMA_MIGRATION"
        spec["profile_inputs"] = {"database_identity":"db:mission-control", "schema_revision":"schema:17",
            "migration_scope":"tables:read-only-audit", "backup_evidence":"evidence://backup", "target_revision":"schema:18"}
        spec["target_ref"] = {"target_id":"db:mission-control", "revision_id":"schema:17"}
        spec["checks"] = [check(name) for name in ["SCHEMA_COMPATIBILITY", "CONSTRAINTS_AND_INDEXES", "DATA_INTEGRITY",
            "BACKUP_VERIFICATION", "TRANSACTION_BOUNDARY", "RECOVERY_STRATEGY"]]
        plan = compile_migration_plan(spec)
        self.assertEqual(plan["decision"], "ELIGIBLE_FOR_HSO_REVIEW")
        self.assertEqual(plan["target_ref"]["revision_id"], "schema:17")

    def test_dry_run_requires_synthetic_isolation_and_no_external_side_effects(self):
        spec = source_preflight_spec()
        spec["request_dry_run"] = True
        plan = compile_migration_plan(spec)
        self.assertEqual(plan["decision"], "BLOCKED")
        spec["dry_run_environment"] = "SYNTHETIC_ONLY"
        spec["external_side_effects"] = False
        plan = compile_migration_plan(spec)
        self.assertEqual(plan["decision"], "READY_FOR_DRY_RUN")
        self.assertEqual(plan["dry_run_isolation"], {"environment": "SYNTHETIC_ONLY", "external_side_effects": False})
        validate_migration_plan(plan)
        self.assertFalse(plan["dispatch_allowed"])

    def test_stale_plan_detects_scope_source_and_toolchain_change(self):
        plan = compile_migration_plan(source_preflight_spec())
        current = dict(plan["freshness_bindings"])
        current["scope_digest"] = "sha256:" + sha("z", 64)
        self.assertEqual(check_plan_freshness(plan, current)["status"], "STALE")
        current = dict(plan["freshness_bindings"])
        current["toolchain_digest"] = "sha256:" + sha("y", 64)
        self.assertEqual(check_plan_freshness(plan, current)["changed_bindings"], ["toolchain_digest"])

    def test_dependency_edge_without_evidence_or_declared_assumption_is_rejected(self):
        nodes = [
            {"node_id":"a", "node_type":"FORENSIC", "target_ref":"SRC", "operation_intent":"INVENTORY", "precondition_refs":[], "verification_refs":[]},
            {"node_id":"b", "node_type":"DIFFERENTIAL", "target_ref":"SRC", "operation_intent":"COMPARE", "precondition_refs":[], "verification_refs":[]}
        ]
        with self.assertRaises(PreflightError):
            topological_order(nodes, [{"from":"a", "to":"b", "relation":"MUST_PRECEDE"}])

    def test_graph_cycles_are_rejected_by_topological_order(self):
        with self.assertRaises(PreflightError):
            topological_order([{"node_id":"a"},{"node_id":"b"}], [{"from":"a","to":"b"},{"from":"b","to":"a"}])


class RecoverySimulationTests(unittest.TestCase):
    def fixture(self):
        return {"environment":"SYNTHETIC_ONLY", "initial_state":{"migration":{"version":0}}, "steps":[
            {"step_id":"one","operation_id":"op-1","op":"SET","path":"migration.version","value":1},
            {"step_id":"two","operation_id":"op-2","op":"SET","path":"migration.checkpoint","value":"saved"},
            {"step_id":"three","operation_id":"op-3","op":"SET","path":"migration.version","value":2}]}

    def test_crash_checkpoint_and_resume_are_synthetic_only(self):
        result = simulate_recovery(self.fixture(), crash_before_step="three", resume_after_recovery=True, checkpoint_every=2)
        self.assertEqual(result["status"], "RESUMED_AFTER_SIMULATED_RECOVERY")
        self.assertEqual(result["final_state"]["migration"]["version"], 2)
        self.assertFalse(result["external_side_effects"])
        self.assertFalse(result["dispatch_allowed"])

    def test_non_synthetic_environment_is_rejected(self):
        fixture = self.fixture()
        fixture["environment"] = "PRODUCTION"
        with self.assertRaises(SimulationError):
            simulate_recovery(fixture)

    def test_unknown_crash_step_is_rejected(self):
        with self.assertRaises(SimulationError):
            simulate_recovery(self.fixture(), crash_before_step="typo")

    def test_idempotency_key_conflict_is_rejected(self):
        fixture = {"environment":"SYNTHETIC_ONLY", "initial_state":{}, "steps":[
            {"step_id":"one","operation_id":"same","op":"SET","path":"a","value":1},
            {"step_id":"two","operation_id":"same","op":"SET","path":"a","value":2}]}
        with self.assertRaises(SimulationError):
            simulate_recovery(fixture)


class BenchmarkAndWorkbenchTests(unittest.TestCase):
    def test_benchmark_catalog_contains_five_historical_cases(self):
        self.assertEqual([x["benchmark_id"] for x in list_benchmarks()], ["B01","B02","B03","B04","B05"])
        corpus = load_benchmark_corpus()
        self.assertEqual(len(corpus["fixtures"]), 5)
        self.assertTrue(all(item["fixture_kind"] == "SYNTHETIC_CONTRACT_ONLY" for item in corpus["fixtures"]))
        self.assertTrue(all(item["claims_historical_source_bound"] is False for item in corpus["fixtures"]))

    def test_b01_requires_original_864_and_observed_869_rows(self):
        baseline = snapshot(sha("a",64), [source_file(f"p/{i:04}.txt", "a") for i in range(864)])
        observed = snapshot(sha("b",64), [source_file(f"p/{i:04}.txt", "a") for i in range(869)])
        result = evaluate_benchmark("B01", {"fixture_id":"B01-test", "original_864_manifest":baseline,
            "observed_869_manifest":observed, "immutable_source_refs":["src://historical","src://observed"],
            "evidence_refs":["evidence://manifest-digests"]})
        self.assertEqual(result["state"], "DIAGNOSTIC_COMPLETE")
        self.assertEqual(result["comparison"]["summary"]["ADDED"], 5)
        self.assertFalse(result["comparison"]["baseline_mutated"])
        self.assertEqual(result["comparison"]["baseline_ref"]["commit_sha"], baseline["source"]["commit_sha"])

    def test_b01_does_not_accept_arbitrary_counts(self):
        baseline = snapshot(sha("a",64), [source_file("one.txt", "a")])
        observed = snapshot(sha("b",64), [source_file("one.txt", "a")])
        result = evaluate_benchmark("B01", {"fixture_id":"invalid-counts", "original_864_manifest":baseline,
            "observed_869_manifest":observed, "immutable_source_refs":["src://a"], "evidence_refs":["evidence://x"]})
        self.assertEqual(result["state"], "BLOCKED")

    def test_b02_preserves_28_and_30_identity_counts(self):
        source = [{"entity_type":"plugin","namespace":"hso","stable_id":f"P{i:02}","source_ref":f"old:{i}"} for i in range(28)]
        target = copy.deepcopy(source) + [{"entity_type":"plugin","namespace":"hso","stable_id":f"P{i:02}","source_ref":f"new:{i}"} for i in range(28,30)]
        for row in source:
            row.update({"source_ref":"old://"+row["stable_id"], "evidence_refs":["evidence://old/"+row["stable_id"]]})
        for row in target:
            row.update({"source_ref":"new://"+row["stable_id"], "evidence_refs":["evidence://new/"+row["stable_id"]]})
        result = evaluate_benchmark("B02", {"fixture_id":"B02-test", "historical_28_identity_rows":source,
            "observed_30_identity_rows":target, "owner_evidence_refs":["evidence://owners"], "evidence_refs":["evidence://catalog"]})
        self.assertEqual(result["state"], "DIAGNOSTIC_COMPLETE")
        self.assertEqual(result["crosswalk"]["source_count"], 28)
        self.assertEqual(result["crosswalk"]["target_count"], 30)
        self.assertEqual(result["crosswalk"]["result"], "PASS")

    def test_b03_contract_mismatch_and_b04_secret_presence_are_metadata_only(self):
        b03 = evaluate_benchmark("B03", {"fixture_id":"B03", "exact_source_sha":sha("a",64),
            "producer_field":"driftedFiles", "consumer_field":"drifted", "evidence_refs":["run://hsmart-ci"]})
        self.assertEqual(b03["diagnosis"]["failure_mode"], "CONTRACT_MISMATCH")
        b04 = evaluate_benchmark("B04", {"fixture_id":"B04", "exact_source_sha":sha("b",64),
            "workflow_run_ref":"run://hso-sync", "missing_configuration_names":["HSO_SYNC_TOKEN"],
            "evidence_refs":["run://hso-sync"]})
        self.assertEqual(b04["diagnosis"]["failure_mode"], "MISSING_CONFIGURATION")
        self.assertFalse(b04["secret_values_requested_or_stored"])

    def test_b04_rejects_configuration_values_not_key_names(self):
        with self.assertRaises(ValueError):
            evaluate_benchmark("B04", {"fixture_id":"B04-invalid", "exact_source_sha":sha("b",64),
                "workflow_run_ref":"run://hso-sync", "missing_configuration_names":["HSO_SYNC_TOKEN=real-secret-value"],
                "evidence_refs":["run://hso-sync"]})

    def test_b05_does_not_infer_conflict_from_behind_count(self):
        result = evaluate_benchmark("B05", {"fixture_id":"B05", "base_sha":sha("a",64), "head_sha":sha("b",64),
            "merge_base_sha":sha("c",64), "behind_by":66, "ahead_by":13, "evidence_refs":["pr://45"]})
        self.assertEqual(result["state"], "DIAGNOSTIC_COMPLETE")
        self.assertEqual(result["divergence"]["merge_conflict"], "NOT_ASSESSED")
        self.assertFalse(result["divergence"]["behind_count_alone_proves_conflict"])

    def test_workbench_is_read_only_projection_and_redacts_secrets(self):
        projection = build_workbench_projection(evidence_artifacts=[{"evidence_id":"E1","api_key":"do-not-store"}],
            hso_read_model_refs=["hso://action/read-model/123"])
        self.assertFalse(projection["owns_action_ledger"])
        self.assertFalse(projection["can_write_hso_state"])
        self.assertNotIn("api_key", projection["evidence_artifacts"][0])


class CliTests(unittest.TestCase):
    def test_diagnose_cli_emits_json(self):
        with tempfile.TemporaryDirectory() as temp:
            event = Path(temp) / "event.json"
            event.write_text(json.dumps({"message":"Missing required configuration: HSO_SYNC_TOKEN", "status":"FAIL",
                "evidence_refs":["run://123"]}), encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = mar_main(["diagnose", "--event", str(event)])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(output.getvalue())["failure_mode"], "MISSING_CONFIGURATION")

    def test_validate_cli_accepts_contract_envelope(self):
        envelope = build_evidence_envelope(analysis_type="TEST", input_refs=[], result_payload={"x":1}, execution_mode="READ_ONLY")
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "evidence.json"
            source.write_text(json.dumps(envelope), encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = mar_main(["validate", "--type", "evidence_envelope", "--input", str(source)])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(output.getvalue())["validation"], "PASS")

    def test_cli_refuses_output_inside_git_worktree(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "repo"
            root.mkdir()
            (root / ".git").mkdir()
            event = Path(temp) / "event.json"
            event.write_text(json.dumps({"message":"rate limited", "status":"FAIL"}), encoding="utf-8")
            target = root / "report.json"
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                code = mar_main(["diagnose", "--event", str(event), "--output", str(target)])
            self.assertEqual(code, 2)
            self.assertFalse(target.exists())

    def test_cli_refuses_to_overwrite_existing_output(self):
        with tempfile.TemporaryDirectory() as temp:
            event = Path(temp) / "event.json"
            target = Path(temp) / "out.json"
            event.write_text(json.dumps({"message":"rate limited", "status":"FAIL"}), encoding="utf-8")
            target.write_text("preserve", encoding="utf-8")
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                code = mar_main(["diagnose", "--event", str(event), "--output", str(target)])
            self.assertEqual(code, 2)
            self.assertEqual(target.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main(verbosity=2)
