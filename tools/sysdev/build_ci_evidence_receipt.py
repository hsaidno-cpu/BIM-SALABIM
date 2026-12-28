# SPDX-License-Identifier: Apache-2.0
"""Assemble a machine-readable GitHub Actions validation receipt.

This receipt records what the GitHub-hosted runner executed and what artifacts
it emitted. It is not a signature, GOV-01 authorization, HSO Action receipt,
application-host invocation, or domain acceptance.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
from typing import Any

REQUIRED_STEPS = (
    "PACKAGE_VALIDATION_OUTCOME",
    "KM04_VALIDATION_OUTCOME",
    "KM05_EXECUTION_OUTCOME",
    "KM05_REPORT_VALIDATION_OUTCOME",
    "ARCHITECTURE_ASSESSMENT_OUTCOME",
    "SOURCE_EVIDENCE_VERIFICATION_OUTCOME",
    "ARCHI_REFERENCE_WORKFLOW_OUTCOME",
    "SYSDEV_REGRESSION_OUTCOME",
    "PACKAGE_MIGRATION_OUTCOME",
)
REQUIRED_FILES = (
    "package-validation.log",
    "km04-contract-validation.log",
    "sysdev-readonly-slice.json",
    "km05-report-validation.log",
    "archi-architecture-synthetic-assessment.json",
    "sysdev-architecture-synthetic-assessment.json",
    "archi-architecture-repository-assessment.json",
    "sysdev-architecture-repository-assessment.json",
    "archi-source-evidence-verification.json",
    "sysdev-source-evidence-verification.json",
    "archi-reference-workflow-tests.log",
    "sysdev-regression-tests.log",
    "package-migration-tests.log",
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_receipt(
    evidence_dir: str | Path,
    context: dict[str, str],
    step_outcomes: dict[str, str],
) -> dict[str, Any]:
    root = Path(evidence_dir)
    root.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    for key in ("repository", "head_sha", "run_id", "run_attempt", "workflow"):
        if not context.get(key):
            errors.append(f"missing run context: {key}")
    if not context.get("head_sha", "") or len(context["head_sha"]) not in (40, 64):
        errors.append("head_sha must be a full immutable commit SHA")

    for key in REQUIRED_STEPS:
        outcome = step_outcomes.get(key, "not_recorded")
        if outcome != "success":
            errors.append(f"required step {key} did not succeed: {outcome}")

    artifacts: list[dict[str, Any]] = []
    for filename in REQUIRED_FILES:
        path = root / filename
        if not path.is_file():
            errors.append(f"required evidence artifact missing: {filename}")
            continue
        artifacts.append({
            "path": filename,
            "byte_length": path.stat().st_size,
            "sha256": _sha256(path),
        })

    for filename in (
        "archi-architecture-synthetic-assessment.json",
        "sysdev-architecture-synthetic-assessment.json",
        "archi-architecture-repository-assessment.json",
        "sysdev-architecture-repository-assessment.json",
    ):
        path = root / filename
        if not path.is_file():
            continue
        try:
            report = json.loads(path.read_text(encoding="utf-8"))
            if report.get("result") != "PASS" or report.get("state_changed") is not False:
                errors.append(f"{filename} is not a non-mutating PASS")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{filename} is not valid JSON: {exc}")

    source_snapshot_revisions: dict[str, str] = {}
    for filename in (
        "archi-source-evidence-verification.json",
        "sysdev-source-evidence-verification.json",
    ):
        path = root / filename
        if not path.is_file():
            continue
        try:
            report = json.loads(path.read_text(encoding="utf-8"))
            if report.get("result") != "PASS":
                errors.append(f"{filename} did not PASS source verification")
            if report.get("verified_source_count", 0) <= 0:
                errors.append(f"{filename} contains no verified source evidence")
            source_snapshot_revisions[filename] = report.get("source_revision", "")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{filename} is not valid JSON: {exc}")

    receipt: dict[str, Any] = {
        "receipt_type": "GITHUB_ACTIONS_VALIDATION_RECEIPT",
        "receipt_version": "0.1.0",
        "result": "PASS" if not errors else "FAIL",
        "repository": context.get("repository"),
        "head_sha": context.get("head_sha"),
        "base_sha": context.get("base_sha"),
        "run_id": context.get("run_id"),
        "run_attempt": context.get("run_attempt"),
        "workflow": context.get("workflow"),
        "event": context.get("event"),
        "ref": context.get("ref"),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "execution_host": "GITHUB_ACTIONS_RUNNER",
        "product_host_invocation": False,
        "product_runtime_acceptance": "NOT_ESTABLISHED",
        "source_snapshot_revisions": source_snapshot_revisions,
        "step_outcomes": step_outcomes,
        "artifacts": sorted(artifacts, key=lambda item: item["path"]),
        "errors": errors,
        "claim_boundary": (
            "This receipt records step outcomes and artifact digests from the GitHub Actions runner. "
            "It is not a cryptographic signature or independent review; it does not prove product-host "
            "invocation, HSO authorization, runtime acceptance or domain approval."
        ),
    }
    canonical = json.dumps(receipt, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    receipt["receipt_sha256"] = hashlib.sha256(canonical).hexdigest()
    return receipt


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build an exact-run GitHub Actions validation receipt.")
    parser.add_argument("--evidence-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)

    context = {
        "repository": os.environ.get("GITHUB_REPOSITORY", ""),
        "head_sha": os.environ.get("SOURCE_HEAD_SHA", ""),
        "base_sha": os.environ.get("SOURCE_BASE_SHA", ""),
        "run_id": os.environ.get("GITHUB_RUN_ID", ""),
        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT", ""),
        "workflow": os.environ.get("GITHUB_WORKFLOW", ""),
        "event": os.environ.get("GITHUB_EVENT_NAME", ""),
        "ref": os.environ.get("GITHUB_REF", ""),
    }
    outcomes = {key: (os.environ.get(key) or "not_recorded") for key in REQUIRED_STEPS}
    receipt = build_receipt(args.evidence_dir, context, outcomes)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))
    return 0 if receipt["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
