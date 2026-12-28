# SPDX-License-Identifier: Apache-2.0
"""Deterministic consumer-side validation for cross-domain learning records.

This module validates metadata and declared evidence relationships. It does not
store records, authorize execution, promote lifecycle states, verify reviewer
identity, recalculate artifact digests, or replace recipient-domain acceptance.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS = ROOT / "docs" / "contracts" / "collective-intelligence"
FORMAT_CHECKER = FormatChecker()
PROMOTION_STATES = {
    "CROSS_DOMAIN_TESTING",
    "CROSS_DOMAIN_VERIFIED",
    "SHARED_STANDARD",
    "TRANSFER_CONDITIONAL",
}
VERIFIED_STATES = {"CROSS_DOMAIN_VERIFIED", "SHARED_STANDARD"}
CANDIDATE_ASSESSMENTS = {"TRANSFER_CANDIDATE", "UNIVERSAL_CANDIDATE"}
ACCEPTABLE_EVIDENCE_STATES = {"CHECKED", "INDEPENDENTLY_VERIFIED"}


def _load_schema(filename: str) -> dict[str, Any]:
    schema = json.loads((CONTRACTS / filename).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return schema


def _schema_errors(
    payload: dict[str, Any], schema_filename: str, label: str
) -> list[str]:
    validator = Draft202012Validator(
        _load_schema(schema_filename), format_checker=FORMAT_CHECKER
    )
    errors = []
    for error in sorted(
        validator.iter_errors(payload),
        key=lambda item: (tuple(str(part) for part in item.absolute_path), item.message),
    ):
        path = ".".join(str(part) for part in error.absolute_path) or "$"
        errors.append(f"{label} schema at {path}: {error.message}")
    return errors


def validate_cross_domain_transfer(
    transfer: dict[str, Any], source_experience: dict[str, Any]
) -> list[str]:
    """Return deterministic validation errors; an empty list means contract pass.

    The function is deliberately read-only. It never changes the status supplied
    by the caller and never treats a transfer proposal as an accepted standard.
    """
    errors = _schema_errors(
        transfer, "cross-domain-transfer.schema.json", "transfer"
    )
    errors.extend(
        _schema_errors(
            source_experience, "engineering-experience.schema.json", "source experience"
        )
    )
    if errors:
        return errors

    source = transfer["source"]
    recipient = transfer["recipient"]
    experience_source = source_experience["source"]
    experience_access = source_experience["access"]
    transfer_access = transfer["access"]
    status = transfer["status"]

    if source["domain"] == recipient["domain"]:
        errors.append(
            "source and recipient domains must differ for a cross-domain transfer"
        )

    expected_source = {
        "experience_record_id": source_experience["record_id"],
        "product": experience_source["product"],
        "domain": experience_source["domain"],
        "source_revision": experience_source["source_revision"],
    }
    for field, expected in expected_source.items():
        if source[field] != expected:
            errors.append(
                f"transfer.source.{field} does not match the linked source experience"
            )

    if source_experience["status"] not in {
        "PATTERN_CANDIDATE",
        "TRANSFER_PROPOSED",
        "CROSS_DOMAIN_TESTING",
        "CROSS_DOMAIN_VERIFIED",
        "SHARED_STANDARD",
        "TRANSFER_CONDITIONAL",
        "TRANSFER_REJECTED",
    }:
        errors.append("source experience has not reached PATTERN_CANDIDATE")

    transferability = source_experience.get("transferability", {})
    if transferability.get("assessment") not in CANDIDATE_ASSESSMENTS:
        errors.append("source experience is not classified as transferable")
    if recipient["domain"] not in transferability.get("target_domains", []):
        errors.append("recipient domain is not declared in source transferability targets")

    checked_source_evidence = [
        item
        for item in source_experience["evidence"]
        if item["verification_status"] in ACCEPTABLE_EVIDENCE_STATES
    ]
    if not checked_source_evidence:
        errors.append(
            "source experience requires at least one CHECKED or INDEPENDENTLY_VERIFIED evidence item"
        )

    if status in PROMOTION_STATES:
        if experience_access["cross_domain_allowed"] is not True:
            errors.append("source experience access does not permit cross-domain transfer")
        if transfer_access["cross_domain_allowed"] is not True:
            errors.append("transfer access does not permit cross-domain use")
        if not recipient.get("owner_ref", "").strip():
            errors.append("recipient.owner_ref is required after TRANSFER_PROPOSED")
        if not transfer["test_plan"].get("fixture_refs"):
            errors.append("recipient-domain validation requires at least one fixture_ref")

    if status in VERIFIED_STATES:
        validation = transfer["validation"]
        verified_test_reports = [
            item
            for item in validation["evidence"]
            if item["kind"] == "test-report"
            and item["verification_status"] in ACCEPTABLE_EVIDENCE_STATES
        ]
        if not verified_test_reports:
            errors.append(
                "CROSS_DOMAIN_VERIFIED requires CHECKED or INDEPENDENTLY_VERIFIED test-report evidence"
            )

    if status == "SHARED_STANDARD":
        validation = transfer["validation"]
        independent_reviews = [
            item
            for item in validation["evidence"]
            if item["kind"] == "review"
            and item["verification_status"] == "INDEPENDENTLY_VERIFIED"
        ]
        if not independent_reviews:
            errors.append(
                "SHARED_STANDARD requires INDEPENDENTLY_VERIFIED review evidence"
            )
        decision = transfer.get("decision", {})
        if not decision.get("rationale", "").strip():
            errors.append("SHARED_STANDARD requires a documented decision rationale")
        if not decision.get("decision_owner_ref", "").strip():
            errors.append("SHARED_STANDARD requires an identified decision owner")

    if status == "TRANSFER_CONDITIONAL":
        conditions = transfer.get("decision", {}).get("conditions", [])
        if not conditions:
            errors.append("TRANSFER_CONDITIONAL requires at least one explicit condition")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a cross-domain transfer against its source experience."
    )
    parser.add_argument("--transfer", required=True, type=Path)
    parser.add_argument("--experience", required=True, type=Path)
    args = parser.parse_args(argv)

    try:
        transfer = json.loads(args.transfer.read_text(encoding="utf-8"))
        experience = json.loads(args.experience.read_text(encoding="utf-8"))
        errors = validate_cross_domain_transfer(transfer, experience)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        report = {"result": "FAIL", "errors": [f"input or validation error: {exc}"]}
        print(json.dumps(report, indent=2, sort_keys=True))
        return 2

    report = {
        "result": "PASS" if not errors else "FAIL",
        "transfer_id": transfer.get("transfer_id"),
        "source_experience_id": experience.get("record_id"),
        "status_observed": transfer.get("status"),
        "errors": errors,
        "note": "Validation does not promote lifecycle state or constitute recipient-domain acceptance.",
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
