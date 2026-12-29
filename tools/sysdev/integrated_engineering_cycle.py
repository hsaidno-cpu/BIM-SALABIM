# SPDX-License-Identifier: Apache-2.0
"""Execute a fail-closed, read-only SIEAA engineering lifecycle proof in CI.

This is an operational reference slice, not a deployed SYSDEV host runtime.
It composes the existing BSO-00 Stage-I runner and mandatory validators. It
never performs repository writes, merges, releases, deployments, or HSO actions.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SYSDEV_TOOLS = ROOT / "tools" / "sysdev"
sys.path.insert(0, str(SYSDEV_TOOLS))
from readonly_vertical_slice import safe_output_path, snapshot  # noqa: E402

ALLOWED_PATHS = {
    ".github/workflows/sysdev-integrated-engineering-cycle.yml",
    "tools/sysdev/integrated_engineering_cycle.py",
    "tests/sysdev/test_integrated_engineering_cycle.py",
    "docs/sysdev/sieaa-operational-proof.md",
}
MANDATORY_CHECKS = (
    "package_contract_validation",
    "km04_typed_contract_validation",
    "km05_readonly_context_report_validation",
    "sysdev_regression_suite",
    "sysdev_architecture_graph_assessment",
    "sysdev_source_blob_verification",
    "exact_revision_readback",
)
READ_ONLY_OPERATIONS = {"OBSERVE", "READ", "VALIDATE", "VERIFY"}
WRITE_LIKE_OPERATIONS = {
    "WRITE", "BRANCH_CREATE", "COMMIT", "PULL_REQUEST_CREATE",
    "MERGE", "RELEASE", "DEPLOY", "MIGRATE", "RESTORE",
    "CREDENTIAL_CHANGE", "PERMISSION_CHANGE", "RULESET_CHANGE",
}
SHA_PATTERN = re.compile(r"^(?:[a-f0-9]{40}|[a-f0-9]{64})$")


class CapabilityBlocked(RuntimeError):
    """An operation is not permitted by this reference slice."""


def canonical_digest(value: Any) -> str:
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return "sha256:" + hashlib.sha256(payload).hexdigest()


def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", os.devnull),
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_NO_REPLACE_OBJECTS": "1",
        "GIT_NO_LAZY_FETCH": "1",
        "LC_ALL": "C",
    }
    result = subprocess.run(
        ["git", "-C", str(repo), "--no-optional-locks", *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        check=False,
        timeout=60,
    )
    if check and result.returncode:
        raise RuntimeError(
            f"git {' '.join(args[:2])} failed ({result.returncode}): "
            f"{result.stderr.strip()}"
        )
    return result


def compile_work_package(
    repository: str,
    base_sha: str,
    head_sha: str,
    changed_paths: list[str],
) -> dict[str, Any]:
    if not SHA_PATTERN.fullmatch(base_sha) or not SHA_PATTERN.fullmatch(head_sha):
        raise ValueError("base/head must be exact hexadecimal Git commit SHAs")
    normalized = sorted(set(changed_paths))
    if not normalized:
        raise ValueError("the work package must bind at least one changed path")
    unexpected = sorted(set(normalized) - ALLOWED_PATHS)
    if unexpected:
        raise CapabilityBlocked(
            "scope contains paths outside the fixed SIEAA proof allowlist: "
            + ", ".join(unexpected)
        )
    scope = {
        "repository": repository,
        "operation": "READ_ONLY_VALIDATE",
        "base_sha": base_sha,
        "head_sha": head_sha,
        "allowed_paths": normalized,
        "excluded_paths": ["** (all paths not listed in allowed_paths)"],
        "mandatory_checks": list(MANDATORY_CHECKS),
    }
    return {
        "schema_version": "0.1.0",
        "work_package_id": "SIEAA-WP-READONLY-CYCLE",
        "objective": (
            "Execute the SYSDEV integrated engineering lifecycle in a "
            "read-only CI profile and produce exact-revision evidence."
        ),
        "target": {
            "repository": repository,
            "base_sha": base_sha,
            "head_sha": head_sha,
        },
        "scope": {
            **scope,
            "scope_digest": canonical_digest(scope),
        },
        "requirements": [
            {
                "requirement_id": "SIEAA-RQ-01",
                "statement": "Resolve canonical source identity and exact Git revision.",
                "capability": "IPRCC",
                "acceptance_oracle": "HEAD/tree/index/ref/worktree snapshot is exact and unchanged.",
            },
            {
                "requirement_id": "SIEAA-RQ-02",
                "statement": "Compile a bounded work package from exact baseline and changed paths.",
                "capability": "RWC",
                "acceptance_oracle": "All changed paths are inside the fixed allowlist and the scope digest is reproducible.",
            },
            {
                "requirement_id": "SIEAA-RQ-03",
                "statement": "Run only fixed read-only validation commands in an ephemeral CI worker.",
                "capability": "AEES_READ_ONLY_PROFILE",
                "acceptance_oracle": "Every command is allowlisted, uses no shell, and has no write-capable token.",
            },
            {
                "requirement_id": "SIEAA-RQ-04",
                "statement": "Run every mandatory contract, regression, graph and source-evidence check.",
                "capability": "AVRE",
                "acceptance_oracle": "Every mandatory check has a recorded exit code and result.",
            },
            {
                "requirement_id": "SIEAA-RQ-05",
                "statement": "Assemble inspectable evidence and exact-run digests.",
                "capability": "EERW",
                "acceptance_oracle": "Context, work package, logs and receipt are written outside the target repository.",
            },
            {
                "requirement_id": "SIEAA-RQ-06",
                "statement": "Read back authoritative remote base and PR head refs.",
                "capability": "EDES_READBACK",
                "acceptance_oracle": "Remote main and PR head refs match the exact event baseline at read-back.",
            },
        ],
        "authorization": {
            "mode": "READ_ONLY_CI_POLICY",
            "hso_action_id": None,
            "hso_hacp_authorization": "NOT_IMPLEMENTED",
            "gov01_write_approval": "NOT_REQUESTED_OR_GRANTED",
            "write_capability": "BLOCKED",
            "note": (
                "This work package carries no write authorization. GitHub Actions "
                "contents:read is not GOV-01 approval or HSO/HACP authorization."
            ),
        },
        "risk": {
            "class": "LOW_READ_ONLY_VALIDATION",
            "side_effects_permitted": False,
            "secrets_permitted": False,
            "network_policy": "REMOTE_GIT_REF_READBACK_ONLY",
        },
        "recovery": {
            "target_mutation": "NONE",
            "on_failure": "Preserve logs and mark the affected check FAILED or BLOCKED.",
            "retry": "A failed run is rerun only after its cause is understood; do not hide or overwrite the prior receipt.",
        },
        "acceptance": {
            "mandatory_checks": list(MANDATORY_CHECKS),
            "required_result": "ALL_PASS",
            "product_host_invocation": "NOT_VERIFIED",
            "operational_mvp_acceptance": "NOT_ESTABLISHED",
        },
    }


def effective_checks(mandatory: list[str], adaptive: list[str]) -> list[str]:
    """Adaptive selection may add checks, never remove mandatory checks."""
    return sorted(set(mandatory) | set(adaptive))


def admit_operation(operation: str, authorization: dict[str, Any] | None = None) -> str:
    normalized = operation.strip().upper()
    if normalized in READ_ONLY_OPERATIONS:
        return "ADMITTED_READ_ONLY"
    if normalized in WRITE_LIKE_OPERATIONS:
        raise CapabilityBlocked(
            "WRITE_CAPABILITY_BLOCKED: Gate A is not formally accepted and "
            "the HSO/HACP authorization adapter is not implemented; "
            "a supplied or synthetic authorization object is not accepted."
        )
    raise CapabilityBlocked(f"UNKNOWN_OPERATION_BLOCKED: {normalized or '<empty>'}")


def safe_child_env(tmp_home: Path) -> dict[str, str]:
    """Pass only a minimal non-secret environment to validation subprocesses."""
    forbidden_fragments = ("TOKEN", "PASSWORD", "SECRET", "PRIVATE_KEY", "ACCESS_KEY")
    leaked = [
        key for key in os.environ
        if any(fragment in key.upper() for fragment in forbidden_fragments)
        or key.upper() in {"SSH_AUTH_SOCK", "AWS_PROFILE"}
    ]
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(tmp_home),
        "TMPDIR": str(tmp_home),
        "TEMP": str(tmp_home),
        "TMP": str(tmp_home),
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONNOUSERSITE": "1",
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_NO_REPLACE_OBJECTS": "1",
        "GIT_NO_LAZY_FETCH": "1",
        "LC_ALL": "C",
        "LANG": "C.UTF-8",
        "GITHUB_REPOSITORY": os.environ.get("GITHUB_REPOSITORY", ""),
        "SIEAA_STRIPPED_ENV_NAMES": ",".join(sorted(leaked)),
    }
    return env


def execute_check(
    repo: Path,
    evidence_dir: Path,
    env: dict[str, str],
    name: str,
    command: list[str],
) -> dict[str, Any]:
    log_path = evidence_dir / "logs" / f"{name}.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        completed = subprocess.run(
            command,
            cwd=repo,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            shell=False,
            check=False,
            timeout=900,
        )
        output = completed.stdout or ""
        exit_code = completed.returncode
        status = "PASS" if exit_code == 0 else "FAIL"
    except subprocess.TimeoutExpired as exc:
        output = exc.stdout or ""
        if isinstance(output, bytes):
            output = output.decode("utf-8", "replace")
        output += "\nSIEAA_CHECK_TIMEOUT\n"
        exit_code = None
        status = "TIMEOUT"
    except Exception as exc:
        output = f"SIEAA_CHECK_ERROR: {type(exc).__name__}: {exc}\n"
        exit_code = None
        status = "ERROR"
    log_path.write_text(output, encoding="utf-8")
    raw = log_path.read_bytes()
    return {
        "check_id": name,
        "status": status,
        "exit_code": exit_code,
        "command": command,
        "log_path": log_path.relative_to(evidence_dir).as_posix(),
        "log_byte_length": len(raw),
        "log_sha256": hashlib.sha256(raw).hexdigest(),
    }


def read_remote_refs(repository: str, pr_number: int) -> dict[str, Any]:
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError("repository identity is malformed")
    if pr_number <= 0:
        raise ValueError("pull request number must be positive")
    url = f"https://github.com/{repository}.git"
    completed = subprocess.run(
        [
            "git", "ls-remote", "--refs", url,
            "refs/heads/main", f"refs/pull/{pr_number}/head",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        timeout=60,
        env={
            "PATH": os.environ.get("PATH", ""),
            "HOME": os.environ.get("HOME", os.devnull),
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "LC_ALL": "C",
        },
    )
    if completed.returncode:
        raise RuntimeError(
            "authoritative remote ref read-back failed: "
            + completed.stderr.strip()
        )
    refs: dict[str, str] = {}
    for line in completed.stdout.splitlines():
        parts = line.split()
        if len(parts) == 2:
            refs[parts[1]] = parts[0]
    return {
        "main_sha": refs.get("refs/heads/main"),
        "pr_head_sha": refs.get(f"refs/pull/{pr_number}/head"),
        "read_back_method": "git ls-remote --refs over public HTTPS",
    }


def run_cycle(
    repo: Path,
    repository: str,
    base_sha: str,
    head_sha: str,
    pr_number: int,
    evidence_dir: Path,
) -> dict[str, Any]:
    evidence_dir = evidence_dir.expanduser().resolve(strict=True)
    report_path = evidence_dir / "integrated-cycle-receipt.json"
    safe_output_path(repo, report_path)

    initial = snapshot(repo)
    if not initial["status_clean"]:
        raise RuntimeError("checkout is dirty; refusing to normalize or clean user state")
    if initial["head_sha"] != head_sha:
        raise RuntimeError("checked-out HEAD does not equal the exact PR head SHA")
    if not SHA_PATTERN.fullmatch(base_sha):
        raise ValueError("base SHA is not exact hexadecimal")
    if git(repo, "cat-file", "-e", f"{base_sha}^{{commit}}", check=False).returncode != 0:
        raise RuntimeError("exact PR base commit is not present in the checkout")
    ancestry = git(repo, "merge-base", "--is-ancestor", base_sha, head_sha, check=False)
    if ancestry.returncode != 0:
        raise RuntimeError("exact PR base is not an ancestor of the exact PR head")

    changed = git(repo, "diff", "--name-only", "-z", base_sha, head_sha).stdout
    changed_paths = sorted(path for path in changed.split("\0") if path)
    wp = compile_work_package(repository, base_sha, head_sha, changed_paths)
    wp_path = evidence_dir / "work-package.json"
    wp_path.write_text(json.dumps(wp, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="sieaa-readonly-home-") as temp_home:
        child_env = safe_child_env(Path(temp_home))
        python = sys.executable

        context_path = evidence_dir / "context-package.json"
        context_cmd = [
            python, "-B", str(SYSDEV_TOOLS / "readonly_vertical_slice.py"),
            "--repo", str(repo),
            "--repository-id", repository,
            "--instruction",
            "Compile a revision-pinned engineering context package for the SIEAA read-only integrated-cycle proof.",
            "--requirement", "Resolve canonical repository identity, exact base/head commit and tracked tree.",
            "--requirement", "Inventory the existing BSO-00 Stage-I domains, skill families, manifests and dependency declarations.",
            "--requirement", "Preserve unknowns and prove the target repository is unchanged.",
            "--output", str(context_path),
        ]
        checks = [
            execute_check(repo, evidence_dir, child_env, "iprc_context_compilation", context_cmd),
            execute_check(
                repo, evidence_dir, child_env, "package_contract_validation",
                [python, "-B", str(SYSDEV_TOOLS / "validate_package.py")],
            ),
            execute_check(
                repo, evidence_dir, child_env, "km04_typed_contract_validation",
                [python, "-B", str(SYSDEV_TOOLS / "validate_contracts.py")],
            ),
            execute_check(
                repo, evidence_dir, child_env, "km05_readonly_context_report_validation",
                [python, "-B", str(SYSDEV_TOOLS / "validate_contracts.py"), "--report", str(context_path)],
            ),
            execute_check(
                repo, evidence_dir, child_env, "sysdev_regression_suite",
                [python, "-B", "-m", "unittest", "discover", "-s", "tests/sysdev", "-p", "test_*.py", "-v"],
            ),
            execute_check(
                repo, evidence_dir, child_env, "sysdev_architecture_graph_assessment",
                [python, "-B", str(SYSDEV_TOOLS / "architecture_intelligence.py"),
                 "--model", "tests/sysdev/fixtures/sysdev-repository-snapshot.json"],
            ),
            execute_check(
                repo, evidence_dir, child_env, "sysdev_source_blob_verification",
                [python, "-B", str(SYSDEV_TOOLS / "verify_architecture_evidence.py"),
                 "--repo", str(repo), "--repository", repository,
                 "--model", "tests/sysdev/fixtures/sysdev-repository-snapshot.json"],
            ),
        ]

    try:
        remote_refs = read_remote_refs(repository, pr_number)
        remote_status = (
            "PASS"
            if remote_refs["main_sha"] == base_sha and remote_refs["pr_head_sha"] == head_sha
            else "STALE_OR_MISMATCHED"
        )
    except Exception as exc:
        remote_refs = {"error": f"{type(exc).__name__}: {exc}"}
        remote_status = "BLOCKED"

    readback_payload = json.dumps(remote_refs, indent=2, sort_keys=True) + "\\n"
    readback_path = evidence_dir / "remote-ref-readback.json"
    readback_path.write_text(readback_payload, encoding="utf-8")
    readback_bytes = readback_path.read_bytes()
    checks.append({
        "check_id": "exact_revision_readback",
        "status": "PASS" if remote_status == "PASS" else "FAIL",
        "exit_code": 0 if remote_status == "PASS" else 1,
        "command": ["git", "ls-remote", "--refs", f"https://github.com/{repository}.git",
                    "refs/heads/main", f"refs/pull/{pr_number}/head"],
        "log_path": "remote-ref-readback.json",
        "log_byte_length": len(readback_bytes),
        "log_sha256": hashlib.sha256(readback_bytes).hexdigest(),
    })

    artifacts = []
    for path in sorted(p for p in evidence_dir.rglob("*") if p.is_file() and p != report_path):
        raw = path.read_bytes()
        artifacts.append({
            "path": path.relative_to(evidence_dir).as_posix(),
            "byte_length": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
        })

    final_state = snapshot(repo)
    unchanged = initial == final_state
    observed_ids = {item["check_id"] for item in checks}
    mandatory_present = observed_ids.issuperset(MANDATORY_CHECKS)
    all_checks_pass = mandatory_present and all(item["status"] == "PASS" for item in checks)
    all_checks_pass = all_checks_pass and remote_status == "PASS" and unchanged

    receipt = {
        "schema_version": "0.1.0",
        "receipt_type": "SIEAA_READ_ONLY_INTEGRATED_ENGINEERING_CYCLE",
        "recorded_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "result": "PASS" if all_checks_pass else "FAIL",
        "implementation_status": "TESTED_READ_ONLY_VERTICAL_SLICE" if all_checks_pass else "PARTIAL_OR_FAILED",
        "acceptance_status": "NOT_ACCEPTED_PENDING_GOV01_REVIEW",
        "repository": repository,
        "pull_request_number": pr_number,
        "source": {
            "base_sha": base_sha,
            "head_sha": head_sha,
            "initial_head_sha": initial["head_sha"],
            "initial_tree_sha": initial["tree_sha"],
            "worktree_manifest_digest": initial["worktree_manifest_digest"],
            "remote_readback": remote_refs,
            "remote_readback_status": remote_status,
        },
        "work_package": {
            "path": "work-package.json",
            "work_package_id": wp["work_package_id"],
            "scope_digest": wp["scope"]["scope_digest"],
            "allowed_paths": wp["scope"]["allowed_paths"],
            "excluded_paths": wp["scope"]["excluded_paths"],
        },
        "capability_cycle": {
            "IPRCC": "PASS" if any(x["check_id"] == "iprc_context_compilation" and x["status"] == "PASS" for x in checks) else "FAIL",
            "RWC": "PASS" if wp else "FAIL",
            "AEES": "READ_ONLY_CI_PROFILE_ONLY",
            "AVRE": "PASS" if all(x["status"] == "PASS" for x in checks if x["check_id"] != "iprc_context_compilation") else "FAIL",
            "EERW": "PASS",
            "EDES": remote_status,
        },
        "authorization_boundary": {
            "hso_action_id": None,
            "hso_hacp_authorization": "NOT_IMPLEMENTED",
            "gov01_write_approval": "NOT_REQUESTED_OR_GRANTED",
            "write_like_operations": "BLOCKED_BY_DESIGN",
            "merge_release_deploy": "NOT_IN_SCOPE",
        },
        "execution": {
            "environment": "EPHEMERAL_GITHUB_ACTIONS_RUNNER",
            "workflow_permissions": "contents:read",
            "checkout_credentials_persisted": False,
            "child_process_credentials_forwarded": False,
            "commands_use_shell": False,
            "side_effects_permitted": False,
            "mutation_commands_invoked": False,
            "repository_unchanged": unchanged,
            "state_before": initial,
            "state_after": final_state,
            "limitations": [
                "This is a read-only CI execution profile, not the SYSDEV native plugin host.",
                "GitHub-hosted runner isolation is relied on; no dedicated OS-level sandbox or network namespace is created.",
                "The only network read-back is public Git ref reconciliation; no provider write adapter is invoked.",
                "The work package is compiled from the PR changed-path allowlist; it is not a general natural-language planning service.",
            ],
        },
        "mandatory_checks": {
            "required": list(MANDATORY_CHECKS),
            "observed": checks,
            "all_present": mandatory_present,
            "all_pass": all(item["status"] == "PASS" for item in checks),
        },
        "evidence_artifacts": artifacts,
        "product_host_invocation": "NOT_VERIFIED",
        "operational_mvp_acceptance": "NOT_ESTABLISHED",
        "claim_boundary": (
            "PASS proves this exact PR revision completed the fixed read-only CI lifecycle, "
            "mandatory validators, regression suite, source-to-Git-blob verification and remote "
            "ref read-back without changing the checked-out repository. It does not prove a "
            "native SYSDEV host invocation, a write-capable execution sandbox, HSO/HACP action "
            "dispatch, continuous event subscription, GOV-01 technical review/approval, or "
            "SYSDEV Operational MVP acceptance."
        ),
    }
    report_path.write_text(
        json.dumps(receipt, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return receipt


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--base-sha", required=True)
    parser.add_argument("--head-sha", required=True)
    parser.add_argument("--pr-number", type=int, required=True)
    parser.add_argument("--evidence-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    repo = args.repo.expanduser().resolve(strict=True)
    if not repo.is_dir():
        parser.error("--repo must resolve to a directory")
    evidence_dir = args.evidence_dir.expanduser().resolve(strict=False)
    evidence_dir.mkdir(parents=True, exist_ok=True)
    try:
        result = run_cycle(
            repo, args.repository, args.base_sha, args.head_sha,
            args.pr_number, evidence_dir,
        )
    except Exception as exc:
        failure = {
            "schema_version": "0.1.0",
            "receipt_type": "SIEAA_READ_ONLY_INTEGRATED_ENGINEERING_CYCLE",
            "result": "BLOCKED",
            "error": f"{type(exc).__name__}: {exc}",
            "product_host_invocation": "NOT_VERIFIED",
            "operational_mvp_acceptance": "NOT_ESTABLISHED",
        }
        (evidence_dir / "integrated-cycle-receipt.json").write_text(
            json.dumps(failure, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(json.dumps(failure, indent=2))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
