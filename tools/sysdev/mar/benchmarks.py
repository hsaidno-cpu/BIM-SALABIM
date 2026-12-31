# SPDX-License-Identifier: Apache-2.0
"""Permanent MAR historical benchmark definitions and binding checks."""
from __future__ import annotations
from typing import Any, Mapping
import re
from .canonical import object_digest
from .comparison import compare_snapshots
from .failure_intelligence import classify_event
from .identity import reconcile_identities
from .contracts import validate_contract
import json
from pathlib import Path

BENCHMARKS = [
    {"benchmark_id":"B01","name":"864 versus 869 path manifests","primary_wp":["WP-01","WP-03"],"initial_binding_state":"BLOCKED_FIXTURE_BINDING_REQUIRED","required_inputs":["original_864_manifest","observed_869_manifest","immutable_source_refs"]},
    {"benchmark_id":"B02","name":"28 versus 30 package identities","primary_wp":["WP-01","WP-02","WP-03"],"initial_binding_state":"BLOCKED_FIXTURE_BINDING_REQUIRED","required_inputs":["historical_28_identity_rows","observed_30_identity_rows","owner_evidence_refs"]},
    {"benchmark_id":"B03","name":"HSMART drifted versus driftedFiles contract mismatch","primary_wp":["WP-02"],"initial_binding_state":"HISTORICAL_SEED_REQUIRES_EXACT_SHA_BINDING","required_inputs":["exact_source_sha","producer_field","consumer_field","evidence_refs"]},
    {"benchmark_id":"B04","name":"Mission Control missing configuration","primary_wp":["WP-02","WP-03"],"initial_binding_state":"HISTORICAL_SEED_REQUIRES_EXACT_RUN_BINDING","required_inputs":["exact_source_sha","workflow_run_ref","missing_configuration_names","evidence_refs"]},
    {"benchmark_id":"B05","name":"PR behind main and dependency impact","primary_wp":["WP-01","WP-02","WP-03"],"initial_binding_state":"HISTORICAL_SEED_REQUIRES_CURRENT_REF_BINDING","required_inputs":["base_sha","head_sha","merge_base_sha","evidence_refs"]},
]


def load_benchmark_corpus() -> dict[str, Any]:
    """Load and validate the permanent synthetic benchmark descriptors."""
    root = Path(__file__).resolve().parent / "fixtures" / "benchmarks"
    index = json.loads((root / "index.json").read_text(encoding="utf-8"))
    descriptors = []
    for filename in index.get("fixtures", []):
        descriptor = json.loads((root / filename).read_text(encoding="utf-8"))
        validate_contract("benchmark_fixture", descriptor)
        if descriptor.get("claims_historical_source_bound") is not False:
            raise ValueError("synthetic benchmark fixtures must not claim historical source binding")
        descriptors.append(descriptor)
    ids = [item.get("benchmark_id") for item in descriptors]
    if len(ids) != len(set(ids)) or set(ids) != {item["benchmark_id"] for item in BENCHMARKS}:
        raise ValueError("benchmark fixture index must contain exactly B01..B05 once")
    return {"index": index, "fixtures": descriptors}


def list_benchmarks() -> list[dict[str, Any]]:
    corpus = load_benchmark_corpus()
    by_id = {item["benchmark_id"]: item for item in corpus["fixtures"]}
    return [{**dict(item), "fixture_id": by_id[item["benchmark_id"]]["fixture_id"],
             "fixture_version": by_id[item["benchmark_id"]]["fixture_version"],
             "binding_state": by_id[item["benchmark_id"]]["binding_state"],
             "fixture_kind": by_id[item["benchmark_id"]]["fixture_kind"]} for item in BENCHMARKS]


def evaluate_benchmark(benchmark_id: str, fixture: Mapping[str, Any]) -> dict[str, Any]:
    descriptor = next((item for item in BENCHMARKS if item["benchmark_id"] == benchmark_id), None)
    if descriptor is None:
        raise ValueError(f"unknown MAR benchmark: {benchmark_id}")
    missing = [key for key in descriptor["required_inputs"] if key not in fixture or fixture[key] in (None, "", [])]
    result: dict[str, Any] = {"benchmark_id":benchmark_id,"name":descriptor["name"],"fixture_id":fixture.get("fixture_id"),
        "state":"BLOCKED" if missing else "EVALUATED","missing_inputs":missing,
        "expected_behavior":descriptor["initial_binding_state"],
        "source_refs":sorted(set(str(ref) for ref in fixture.get("evidence_refs",[]) if isinstance(ref,str))),
        "claims_test_passed":False}
    if missing:
        result["reason"] = "Benchmark cannot be accepted until all immutable fixture inputs are bound."
    elif benchmark_id == "B01":
        baseline = fixture["original_864_manifest"]
        observed = fixture["observed_869_manifest"]
        if (len(baseline.get("source", {}).get("files", [])) != 864 or len(observed.get("source", {}).get("files", [])) != 869
                or baseline.get("source", {}).get("entry_count") != 864 or observed.get("source", {}).get("entry_count") != 869):
            result["state"] = "BLOCKED"
            result["reason"] = "B01 requires the original 864-path manifest and the distinct 869-entry observed inventory."
        else:
            comparison = compare_snapshots(baseline, observed)
            result["comparison"] = comparison
            result["state"] = "DIAGNOSTIC_COMPLETE" if comparison["result"] in {"PASS","DIFFERENT"} else "BLOCKED"
    elif benchmark_id == "B02":
        historical = fixture["historical_28_identity_rows"]
        observed = fixture["observed_30_identity_rows"]
        if len(historical) != 28 or len(observed) != 30:
            result["state"] = "BLOCKED"
            result["reason"] = "B02 requires the exact 28-row historical and 30-row observed identity inputs."
        else:
            crosswalk = reconcile_identities(historical, observed)
            result["crosswalk"] = crosswalk
            result["owner_evidence_refs"] = fixture["owner_evidence_refs"]
            result["state"] = "DIAGNOSTIC_COMPLETE" if crosswalk["result"] == "PASS" else "PARTIAL"
    elif benchmark_id == "B03":
        if (not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", str(fixture["exact_source_sha"]))
                or not isinstance(fixture["producer_field"], str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,127}", fixture["producer_field"])
                or not isinstance(fixture["consumer_field"], str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,127}", fixture["consumer_field"])):
            result["state"] = "BLOCKED"
            result["reason"] = "B03 requires an immutable full source SHA."
            result["fixture_digest"] = object_digest(fixture)
            return result
        result["diagnosis"] = classify_event({"message":f"expected {fixture['consumer_field']} but got {fixture['producer_field']}",
            "status":"FAIL","evidence_refs":fixture["evidence_refs"],"affected_targets":["HSMART",fixture["exact_source_sha"]]})
        result["expected_failure_mode"] = "CONTRACT_MISMATCH"
        result["os_specific_bug_inferred"] = False
        result["state"] = "DIAGNOSTIC_COMPLETE" if result["diagnosis"]["failure_mode"] == "CONTRACT_MISMATCH" else "FAILED"
    elif benchmark_id == "B04":
        names = fixture["missing_configuration_names"]
        if not isinstance(names, list) or not all(isinstance(item,str) and re.fullmatch(r"[A-Z][A-Z0-9_]{1,127}", item) for item in names):
            raise ValueError("B04 accepts environment/configuration key names only, never secret values or free text")
        result["diagnosis"] = classify_event({"message":"Missing required configuration: "+", ".join(names),"status":"FAIL","evidence_refs":fixture["evidence_refs"]})
        result["secret_values_requested_or_stored"] = False
        result["state"] = "DIAGNOSTIC_COMPLETE" if result["diagnosis"]["failure_mode"] == "MISSING_CONFIGURATION" else "FAILED"
    elif benchmark_id == "B05":
        revisions = [str(fixture[key]) for key in ("base_sha", "head_sha", "merge_base_sha")]
        if any(not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", value) for value in revisions) or len({len(value) for value in revisions}) != 1:
            result["state"] = "BLOCKED"
            result["reason"] = "B05 requires full immutable base/head/merge-base SHAs using one object format."
            result["fixture_digest"] = object_digest(fixture)
            return result
        if any(not isinstance(fixture.get(key), int) or fixture[key] < 0 for key in ("behind_by", "ahead_by") if key in fixture):
            result["state"] = "BLOCKED"
            result["reason"] = "B05 ahead_by/behind_by observations must be nonnegative integers when supplied."
            result["fixture_digest"] = object_digest(fixture)
            return result
        result["divergence"] = {key:fixture[key] for key in ("base_sha","head_sha","merge_base_sha")}
        result["divergence"].update({"behind_by":fixture.get("behind_by"),"ahead_by":fixture.get("ahead_by"),
            "merge_conflict":"NOT_ASSESSED","requires_exact_head_revalidation":True,
            "behind_count_alone_proves_conflict":False})
        result["state"] = "DIAGNOSTIC_COMPLETE"
    result["fixture_digest"] = object_digest(fixture)
    return result
