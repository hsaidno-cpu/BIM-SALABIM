# SPDX-License-Identifier: Apache-2.0
"""Compile typed, non-executable SYSDEV workpackage proposals.

The compiler reuses the existing Intent, Source, Requirement and Work Package
schemas. It never creates an HSO Action, grants authorization, dispatches work,
or promotes a lifecycle state to VERIFIED.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS = ROOT / "tools" / "sysdev" / "contracts"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from readonly_vertical_slice import safe_output_path, write_report_exclusive  # noqa: E402

SCHEMA_FILES = {
    "intent": CONTRACTS / "intent.schema.json",
    "source": CONTRACTS / "source.schema.json",
    "requirement": CONTRACTS / "requirement.schema.json",
    "work_package": CONTRACTS / "work-package.schema.json",
}
RISK_ORDER = {"LOW": 1, "MODERATE": 2, "HIGH": 3, "CRITICAL": 4, "UNKNOWN": 5}


class WorkpackageCompilationError(ValueError):
    """A proposal cannot safely satisfy the existing typed contracts."""


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def digest(value: Any) -> str:
    return "sha256:" + hashlib.sha256(canonical_json(value)).hexdigest()


def _read_schema(name: str) -> dict[str, Any]:
    try:
        schema = json.loads(SCHEMA_FILES[name].read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise WorkpackageCompilationError(f"cannot read canonical {name} schema: {exc}") from exc
    Draft202012Validator.check_schema(schema)
    return schema


def _validate_record(name: str, record: Any, label: str) -> None:
    schema = _read_schema(name)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(
        validator.iter_errors(record),
        key=lambda item: (
            tuple(str(part) for part in item.absolute_path),
            item.message,
        ),
    )
    if errors:
        first = errors[0]
        pointer = "/".join(str(part) for part in first.absolute_path) or "$"
        raise WorkpackageCompilationError(
            f"{label} violates canonical {name} contract at {pointer}: {first.message}"
        )


def _require_mapping(value: Any, label: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise WorkpackageCompilationError(f"{label} must be a JSON object")
    return value


def _criterion_text(value: Any) -> str:
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, Mapping):
        statement = value.get("statement")
        if isinstance(statement, str) and statement.strip():
            return statement.strip()
        criterion_id = value.get("criterion_id")
        if isinstance(criterion_id, str) and criterion_id.strip():
            return criterion_id.strip()
    raise WorkpackageCompilationError(
        "acceptance criteria must be strings or objects with a nonempty statement/criterion_id"
    )


def compile_workpackage(spec: Mapping[str, Any]) -> dict[str, Any]:
    """Compile a deterministic read-only Stage-I proposal against existing schemas."""
    spec = _require_mapping(spec, "spec")
    allowed_top_level = {
        "intent",
        "repository_context",
        "source_records",
        "requirements",
        "work_package",
    }
    unknown = sorted(set(spec) - allowed_top_level)
    if unknown:
        raise WorkpackageCompilationError(
            "unknown top-level spec properties are not accepted: " + ", ".join(unknown)
        )

    intent = dict(_require_mapping(spec.get("intent"), "intent"))
    context = dict(_require_mapping(spec.get("repository_context"), "repository_context"))
    work_package = dict(_require_mapping(spec.get("work_package"), "work_package"))
    _validate_record("intent", intent, "intent")

    if intent["task_mode"] != "READ_ONLY":
        raise WorkpackageCompilationError(
            "this compiler version only admits READ_ONLY Stage-I proposals"
        )
    if intent["stage_id"] != "stage_1" or work_package.get("stage_id") != "stage_1":
        raise WorkpackageCompilationError("WP01/WP02 compiler profile is limited to Stage-I")
    if work_package.get("environment") != "EXPLORATION":
        raise WorkpackageCompilationError("Stage-I workpackages must use EXPLORATION")
    if work_package.get("permission_profile") != "READ_ONLY":
        raise WorkpackageCompilationError("Stage-I workpackages must remain READ_ONLY")
    if work_package.get("status") not in {"DRAFT", "BLOCKED"}:
        raise WorkpackageCompilationError(
            "compiler may emit only DRAFT or BLOCKED workpackages; it cannot promote lifecycle state"
        )
    if work_package.get("authorization_reference_id") not in {None, ""}:
        raise WorkpackageCompilationError(
            "a proposal cannot carry or invent an authorization reference"
        )

    analysis_boundary = _require_mapping(
        context.get("analysis_boundary"), "repository_context.analysis_boundary"
    )
    if analysis_boundary.get("repository_mutation") is not False:
        raise WorkpackageCompilationError("repository context does not prove a read-only boundary")
    if analysis_boundary.get("host_invocation") != "NOT_VERIFIED":
        raise WorkpackageCompilationError("repository context has an invalid host-invocation claim")
    repository = _require_mapping(
        context.get("repository_context"), "repository_context.repository_context"
    )
    source_record = dict(_require_mapping(context.get("source_record"), "repository_context.source_record"))
    _validate_record("source", source_record, "repository_context.source_record")

    if source_record["access_state"] != "READABLE":
        raise WorkpackageCompilationError("primary repository source is not completely readable")
    if source_record["pagination_state"] != "COMPLETE":
        raise WorkpackageCompilationError("primary repository inventory is not complete")
    if source_record["revision"].get("commit_sha") != repository.get("commit_sha"):
        raise WorkpackageCompilationError("source-record commit does not match repository context")
    if source_record["revision"].get("tree_sha") != repository.get("tree_sha"):
        raise WorkpackageCompilationError("source-record tree does not match repository context")
    if repository.get("git_object_format") not in {"sha1", "sha256"}:
        raise WorkpackageCompilationError("repository context has an unsupported Git object format")
    required_length = 40 if repository["git_object_format"] == "sha1" else 64
    if len(str(repository.get("commit_sha", ""))) != required_length:
        raise WorkpackageCompilationError("repository commit ID does not match declared object format")

    target = dict(_require_mapping(work_package.get("target"), "work_package.target"))
    if target.get("repository") != source_record["canonical_locator"]:
        raise WorkpackageCompilationError(
            "workpackage target repository does not match the canonical source locator"
        )
    if target.get("base_sha") != repository["commit_sha"] or target.get("ref") != repository["commit_sha"]:
        raise WorkpackageCompilationError(
            "workpackage target ref/base SHA must bind to the exact inspected commit, not a moving branch"
        )

    source_records: list[dict[str, Any]] = [source_record]
    additional_sources = spec.get("source_records", [])
    if not isinstance(additional_sources, list):
        raise WorkpackageCompilationError("source_records must be an array")
    source_records.extend(
        dict(_require_mapping(item, f"source_records[{index}]"))
        for index, item in enumerate(additional_sources)
    )
    sources_by_id: dict[str, dict[str, Any]] = {}
    for index, source in enumerate(source_records):
        _validate_record("source", source, f"source_records[{index}]")
        source_id = source["source_id"]
        existing = sources_by_id.get(source_id)
        if existing and digest(existing) != digest(source):
            raise WorkpackageCompilationError(
                f"conflicting source records share source_id {source_id}"
            )
        sources_by_id[source_id] = source

    intent_source_refs = set(intent.get("source_refs", []))
    if not intent_source_refs:
        raise WorkpackageCompilationError("intent must reference at least one typed source")
    missing_intent_sources = sorted(intent_source_refs - set(sources_by_id))
    if missing_intent_sources:
        raise WorkpackageCompilationError(
            "intent references unknown source IDs: " + ", ".join(missing_intent_sources)
        )

    requirements = spec.get("requirements")
    if not isinstance(requirements, list) or not requirements:
        raise WorkpackageCompilationError("at least one typed requirement is required")
    requirements_by_id: dict[str, dict[str, Any]] = {}
    for index, raw_requirement in enumerate(requirements):
        requirement = dict(_require_mapping(raw_requirement, f"requirements[{index}]"))
        _validate_record("requirement", requirement, f"requirements[{index}]")
        requirement_id = requirement["requirement_id"]
        if requirement_id in requirements_by_id:
            raise WorkpackageCompilationError(f"duplicate requirement_id: {requirement_id}")
        if requirement["lifecycle_state"] in {"VERIFIED", "ACCEPTED"}:
            raise WorkpackageCompilationError(
                "compiler cannot assert requirements as VERIFIED or ACCEPTED"
            )
        referenced = set(requirement.get("source_ids", []))
        if not referenced:
            raise WorkpackageCompilationError(
                f"requirement {requirement_id} must be bound to at least one source"
            )
        missing = sorted(referenced - set(sources_by_id))
        if missing:
            raise WorkpackageCompilationError(
                f"requirement {requirement_id} references unknown source IDs: {', '.join(missing)}"
            )
        for source_id in referenced:
            source = sources_by_id[source_id]
            if source["access_state"] != "READABLE" or source["pagination_state"] != "COMPLETE":
                raise WorkpackageCompilationError(
                    f"requirement {requirement_id} references incomplete/unreadable source {source_id}"
                )
        if not set(requirement["domain_ids"]).issubset(set(intent["target_domains"])):
            raise WorkpackageCompilationError(
                f"requirement {requirement_id} introduces a domain outside the intent"
            )
        requirements_by_id[requirement_id] = requirement

    expected_requirement_ids = set(requirements_by_id)
    declared_requirement_ids = set(work_package.get("requirement_ids", []))
    if declared_requirement_ids != expected_requirement_ids:
        raise WorkpackageCompilationError(
            "workpackage requirement_ids must match the supplied typed requirements exactly"
        )
    if work_package.get("intent_id") != intent["intent_id"]:
        raise WorkpackageCompilationError("workpackage intent_id does not match the typed intent")

    scope = dict(_require_mapping(work_package.get("scope"), "work_package.scope"))
    intent_scope = dict(_require_mapping(intent.get("scope"), "intent.scope"))
    intent_included = set(intent_scope.get("included", []))
    intent_excluded = set(intent_scope.get("excluded", []))
    proposed_included = set(scope.get("included", []))
    proposed_excluded = set(scope.get("excluded", []))
    if not proposed_included or not proposed_included.issubset(intent_included):
        raise WorkpackageCompilationError(
            "workpackage included scope must be a nonempty subset of the intent's included scope"
        )
    if not intent_excluded.issubset(proposed_excluded):
        raise WorkpackageCompilationError(
            "workpackage may not remove any excluded scope from the originating intent"
        )
    if proposed_included.intersection(proposed_excluded):
        raise WorkpackageCompilationError("workpackage included and excluded scopes overlap")

    intent_domains = set(intent["target_domains"])
    requirement_domains = {
        domain_id
        for requirement in requirements_by_id.values()
        for domain_id in requirement["domain_ids"]
    }
    if set(work_package.get("domain_ids", [])) != intent_domains | requirement_domains:
        raise WorkpackageCompilationError(
            "workpackage domain_ids must equal the union of intent and requirement domains"
        )

    dependency_ids = set(work_package.get("dependencies", []))
    if work_package["work_package_id"] in dependency_ids:
        raise WorkpackageCompilationError("workpackage cannot depend on itself")

    intent_risk = intent.get("risk_class", "UNKNOWN")
    work_package_risk = work_package.get("risk_class", "UNKNOWN")
    if RISK_ORDER.get(work_package_risk, 0) < RISK_ORDER.get(intent_risk, 0):
        raise WorkpackageCompilationError("workpackage risk class may not be lower than the intent")

    criteria: list[str] = []
    for item in intent.get("acceptance_criteria", []):
        value = _criterion_text(item)
        if value not in criteria:
            criteria.append(value)
    for requirement in requirements_by_id.values():
        for item in requirement.get("acceptance_criteria", []):
            value = _criterion_text(item)
            if value not in criteria:
                criteria.append(value)
    supplied_criteria = list(dict.fromkeys(work_package.get("acceptance_criteria", [])))
    missing_criteria = [item for item in criteria if item not in supplied_criteria]
    if missing_criteria:
        supplied_criteria.extend(missing_criteria)
    work_package["acceptance_criteria"] = supplied_criteria

    stop_conditions = list(dict.fromkeys(work_package.get("stop_conditions", [])))
    for item in intent.get("stop_conditions", []):
        if item not in stop_conditions:
            stop_conditions.append(item)
    work_package["stop_conditions"] = stop_conditions

    scope_for_digest = {
        "intent_id": intent["intent_id"],
        "repository": target["repository"],
        "base_sha": target["base_sha"],
        "git_object_format": repository["git_object_format"],
        "included": sorted(proposed_included),
        "excluded": sorted(proposed_excluded),
        "requirement_ids": sorted(expected_requirement_ids),
        "domain_ids": sorted(intent_domains | requirement_domains),
        "permission_profile": "READ_ONLY",
        "operation": "READ_ONLY_ANALYSIS",
    }
    work_package["scope"]["scope_digest"] = digest(scope_for_digest)
    work_package["status"] = "DRAFT"
    work_package["authorization_reference_id"] = None
    _validate_record("work_package", work_package, "compiled work_package")

    source_rows = [
        {
            "source_id": source_id,
            "source_digest": source.get("content_digest"),
            "revision": source["revision"],
            "authority_class": source["authority_class"],
            "access_state": source["access_state"],
            "pagination_state": source["pagination_state"],
        }
        for source_id, source in sorted(sources_by_id.items())
    ]
    requirement_rows = [
        {
            "requirement_id": requirement_id,
            "digest": digest(requirement),
            "source_ids": sorted(requirement.get("source_ids", [])),
            "domain_ids": sorted(requirement["domain_ids"]),
        }
        for requirement_id, requirement in sorted(requirements_by_id.items())
    ]
    body = {
        "schema_version": "0.1.0",
        "proposal_kind": "SYSDEV_NON_EXECUTABLE_WORKPACKAGE_PROPOSAL",
        "proposal_state": "PROPOSED",
        "intent": intent,
        "source_records": source_rows,
        "requirements": requirement_rows,
        "work_package": work_package,
        "traceability": {
            "intent_id": intent["intent_id"],
            "source_ids": sorted(intent_source_refs),
            "requirement_ids": sorted(expected_requirement_ids),
            "repository_id": repository["repository_id"],
            "commit_sha": repository["commit_sha"],
            "tree_sha": repository["tree_sha"],
            "repository_manifest_digest": repository["manifest_digest"],
        },
        "hso_action_boundary": {
            "canonical_action_created": False,
            "canonical_action_id": None,
            "authorization_state": "NOT_REQUESTED",
            "execution_authorized": False,
            "dispatch_permitted": False,
            "authority_owner": "HSO/HACP",
            "note": (
                "This is a SYSDEV proposal only. HSO/HACP must validate its canonical "
                "Action contract, policy, approval and ledger requirements before any execution."
            ),
        },
    }
    body["digests"] = {
        "intent_digest": digest(intent),
        "source_set_digest": digest(source_rows),
        "requirement_set_digest": digest(requirement_rows),
        "work_package_digest": digest(work_package),
    }
    body["proposal_digest"] = digest(body)
    return body


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        spec = json.loads(args.spec.expanduser().read_text(encoding="utf-8"))
        result = compile_workpackage(spec)
        payload = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.output:
            if args.repo_root is None:
                raise WorkpackageCompilationError(
                    "--repo-root is required when writing a proposal file"
                )
            repo_root = args.repo_root.expanduser().resolve(strict=True)
            output = safe_output_path(repo_root, args.output)
            write_report_exclusive(output, payload)
            print(
                json.dumps(
                    {
                        "proposal_digest": result["proposal_digest"],
                        "work_package_id": result["work_package"]["work_package_id"],
                        "proposal_state": result["proposal_state"],
                        "execution_authorized": False,
                        "report_path": str(output),
                    }
                )
            )
        else:
            print(payload, end="")
        return 0
    except Exception as exc:
        print(f"WORKPACKAGE_COMPILATION_BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
