# SPDX-License-Identifier: Apache-2.0
"""CLI for the internal SYSDEV Migration Assurance & Recovery capability.

All commands are read-only, plan-only, or synthetic-only. No network client,
Action dispatcher, database, credential reader, or target mutation is exposed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

from .benchmarks import evaluate_benchmark, list_benchmarks, load_benchmark_corpus
from .comparison import compare_snapshots
from .contracts import validate_contract
from .canonical import object_digest
from .evidence import contains_secret_fields, redact_secrets
from .failure_intelligence import classify_event
from .forensics import inspect_repository
from .handoff import build_hso_review_packet
from .identity import reconcile_identities
from .preflight import compile_migration_plan
from .recovery_simulation import simulate_recovery
from .workbench import build_workbench_projection


def read_json(path: str | Path) -> Any:
    try:
        return json.loads(Path(path).expanduser().read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc


def write_json(payload: Any, output: str | None, *, protected_repo: Path | None = None) -> None:
    safe_payload = redact_secrets(payload)
    if contains_secret_fields(safe_payload):
        raise ValueError("output still contains secret-bearing fields or unredacted secret values")
    serialized = json.dumps(safe_payload, indent=2, sort_keys=True, ensure_ascii=True) + "\n"
    if output in (None, "-"):
        sys.stdout.write(serialized)
        return
    target = Path(output).expanduser()
    if protected_repo is not None:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from readonly_vertical_slice import safe_output_path, write_report_exclusive  # noqa: E402
        safe = safe_output_path(protected_repo.expanduser().resolve(strict=True), target)
        write_report_exclusive(safe, serialized)
        return
    resolved = target.resolve(strict=False)
    if not resolved.parent.is_dir():
        raise ValueError("output parent directory must already exist")
    cursor = resolved.parent
    while True:
        git_marker = cursor / ".git"
        bare_git_markers = [cursor / "HEAD", cursor / "objects", cursor / "refs", cursor / "config"]
        if git_marker.exists() or all(marker.exists() for marker in bare_git_markers):
            raise ValueError("output path is inside a Git working tree or bare repository; choose an external report directory")
        if cursor.parent == cursor:
            break
        cursor = cursor.parent
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(str(resolved), flags, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(serialized)
            stream.flush()
            os.fsync(stream.fileno())
    except Exception:
        try:
            resolved.unlink()
        except FileNotFoundError:
            pass
        raise


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    inventory = sub.add_parser("inventory", help="inspect an exact Git SHA using the existing SYSDEV source compiler")
    inventory.add_argument("--repo", required=True, type=Path)
    inventory.add_argument("--sha", required=True)
    inventory.add_argument("--repository-id")
    inventory.add_argument("--authority-class", default="UNKNOWN", choices=["CANONICAL", "SNAPSHOT", "REFERENCE", "UNKNOWN", "CONFLICTED"])
    inventory.add_argument("--data-classification", default="UNKNOWN", choices=["PUBLIC", "INTERNAL", "CONFIDENTIAL", "RESTRICTED", "UNKNOWN"])
    inventory.add_argument("--rights-status", default="UNKNOWN", choices=["CLEARED", "RESTRICTED", "UNKNOWN", "NOT_APPLICABLE"])
    inventory.add_argument("--max-total-bytes", type=int, default=256 * 1024 * 1024)
    inventory.add_argument("--output", default="-")

    compare = sub.add_parser("compare", help="compare two immutable MAR source snapshot JSON files")
    compare.add_argument("--baseline", required=True)
    compare.add_argument("--observed", required=True)
    compare.add_argument("--output", default="-")

    identity = sub.add_parser("identity", help="build an exact-key identity crosswalk")
    identity.add_argument("--source", required=True)
    identity.add_argument("--target", required=True)
    identity.add_argument("--output", default="-")

    diagnose = sub.add_parser("diagnose", help="classify a redacted CI/log event without confirming root cause")
    diagnose.add_argument("--event", required=True)
    diagnose.add_argument("--output", default="-")

    preflight = sub.add_parser("preflight", help="compile a fail-closed PLAN_ONLY migration plan")
    preflight.add_argument("--spec", required=True)
    preflight.add_argument("--output", default="-")

    simulation = sub.add_parser("simulate-recovery", help="run a synthetic-only recovery simulation")
    simulation.add_argument("--fixture", required=True)
    simulation.add_argument("--crash-before-step")
    simulation.add_argument("--resume", action="store_true")
    simulation.add_argument("--checkpoint-every", type=int, default=1)
    simulation.add_argument("--output", default="-")

    validate = sub.add_parser("validate", help="validate a MAR contract artifact")
    validate.add_argument("--type", required=True, choices=["evidence_envelope", "failure_finding", "preflight_check", "migration_plan", "benchmark_fixture"])
    validate.add_argument("--input", required=True)
    validate.add_argument("--output", default="-")

    benchmark = sub.add_parser("benchmark", help="list benchmark definitions or evaluate a source-bound fixture")
    benchmark.add_argument("--list", action="store_true")
    benchmark.add_argument("--id", choices=[f"B0{i}" for i in range(1, 6)])
    benchmark.add_argument("--fixture")
    benchmark.add_argument("--output", default="-")

    packet = sub.add_parser("hso-packet", help="prepare a review-only HSO/HACP handoff; does not create an Action")
    packet.add_argument("--plan", required=True)
    packet.add_argument("--output", default="-")

    projection = sub.add_parser("workbench", help="build a read-only evidence projection without persistence")
    projection.add_argument("--evidence", required=True)
    projection.add_argument("--findings")
    projection.add_argument("--plans")
    projection.add_argument("--hso-refs")
    projection.add_argument("--output", default="-")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "inventory":
            result = inspect_repository(args.repo, args.sha, expected_repository=args.repository_id,
                authority_class=args.authority_class, data_classification=args.data_classification,
                rights_status=args.rights_status, max_total_bytes=args.max_total_bytes)
            write_json(result, args.output, protected_repo=args.repo)
        elif args.command == "compare":
            result = compare_snapshots(read_json(args.baseline), read_json(args.observed))
            write_json(result, args.output)
        elif args.command == "identity":
            result = reconcile_identities(read_json(args.source), read_json(args.target))
            write_json(result, args.output)
        elif args.command == "diagnose":
            result = classify_event(read_json(args.event))
            write_json(result, args.output)
        elif args.command == "preflight":
            result = compile_migration_plan(read_json(args.spec))
            write_json(result, args.output)
        elif args.command == "simulate-recovery":
            result = simulate_recovery(read_json(args.fixture), crash_before_step=args.crash_before_step,
                resume_after_recovery=args.resume, checkpoint_every=args.checkpoint_every)
            write_json(result, args.output)
        elif args.command == "validate":
            instance = read_json(args.input)
            if args.type == "migration_plan":
                validate_migration_plan(instance)
            else:
                validate_contract(args.type, instance)
            result = {"validation": "PASS", "contract_type": args.type,
                      "instance_digest": object_digest(instance)}
            write_json(result, args.output)
        elif args.command == "benchmark":
            if args.list or not args.id:
                result = {"benchmarks": list_benchmarks(), "corpus": load_benchmark_corpus()["index"],
                          "acceptance_note": "Synthetic contract fixtures are versioned; historical source fixtures remain blocked until immutable inputs and independent expected outputs are bound."}
            else:
                if not args.fixture:
                    raise ValueError("--fixture is required with --id")
                result = evaluate_benchmark(args.id, read_json(args.fixture))
            write_json(result, args.output)
        elif args.command == "hso-packet":
            result = build_hso_review_packet(read_json(args.plan))
            write_json(result, args.output)
        elif args.command == "workbench":
            result = build_workbench_projection(evidence_artifacts=read_json(args.evidence),
                findings=read_json(args.findings) if args.findings else [],
                plans=read_json(args.plans) if args.plans else [],
                hso_read_model_refs=read_json(args.hso_refs) if args.hso_refs else [])
            write_json(result, args.output)
        else:  # pragma: no cover - argparse prevents this
            raise ValueError(f"unsupported command: {args.command}")
        return 0
    except Exception as exc:
        print(f"MAR_{args.command.upper().replace('-', '_')}_BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
