# SPDX-License-Identifier: Apache-2.0
"""Verify architecture evidence against immutable Git objects.

This verifier is offline and read-only. It validates source identity, repository
identity, commit ancestry, Git blob object IDs and byte lengths. It does not
decide whether a source file semantically justifies a graph node.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
from collections import defaultdict
from pathlib import Path, PurePosixPath
from typing import Any, Mapping
from urllib.parse import unquote, urlsplit

from architecture_intelligence import analyze_architecture


class EvidenceVerificationError(ValueError):
    """A source-evidence contract or Git object could not be verified."""


def _git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[bytes]:
    env = os.environ.copy()
    for key in (
        "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
        "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR",
    ):
        env.pop(key, None)
    env.update({
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_NO_REPLACE_OBJECTS": "1",
    })
    command = [
        "git", "-C", str(repo), "--no-optional-locks",
        "-c", "core.fsmonitor=false", "-c", "core.untrackedCache=false",
        *args,
    ]
    result = subprocess.run(
        command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        check=False, env=env,
    )
    if check and result.returncode:
        detail = result.stderr.decode("utf-8", "replace").strip()
        raise EvidenceVerificationError(
            f"Git read failed ({' '.join(args[:2])}): {detail or result.returncode}"
        )
    return result


def _remote_identity(remote: str) -> str:
    remote = remote.strip()
    if remote.startswith("git@github.com:"):
        identity = remote.split(":", 1)[1]
    else:
        parsed = urlsplit(remote)
        if parsed.hostname != "github.com" or parsed.username or parsed.password:
            raise EvidenceVerificationError("origin must be a canonical GitHub repository URL")
        identity = parsed.path.strip("/")
    if identity.endswith(".git"):
        identity = identity[:-4]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", identity):
        raise EvidenceVerificationError("origin repository identity is malformed")
    return identity.lower()


def _locator_parts(locator: str, expected_repository: str) -> tuple[str, str]:
    parsed = urlsplit(locator)
    if (
        parsed.scheme != "https"
        or parsed.hostname != "github.com"
        or parsed.username
        or parsed.password
        or parsed.port is not None
        or parsed.query
        or parsed.fragment
    ):
        raise EvidenceVerificationError("source locator must be a canonical HTTPS GitHub blob URL")
    raw_parts = parsed.path.strip("/").split("/")
    if len(raw_parts) < 5 or raw_parts[2] != "blob":
        raise EvidenceVerificationError("source locator must use /{owner}/{repo}/blob/{commit}/{path}")
    repository = f"{raw_parts[0]}/{raw_parts[1]}".lower()
    if repository != expected_repository.lower():
        raise EvidenceVerificationError("source locator repository does not match the selected repository")
    revision = raw_parts[3]
    path = unquote("/".join(raw_parts[4:]))
    pure = PurePosixPath(path)
    if (
        not path
        or path.startswith("/")
        or "\\" in path
        or any(part in {"", ".", ".."} for part in pure.parts)
    ):
        raise EvidenceVerificationError("source locator path is not a safe repository-relative path")
    return revision, pure.as_posix()


def _expected_kind(path: str) -> str | None:
    if path.startswith(("docs/architecture/", "docs/orchestrator/")):
        return "ARCHITECTURE"
    if path.startswith(("docs/contracts/", "tools/sysdev/contracts/")):
        return "CONTRACT"
    if path.startswith("tests/"):
        return "TEST"
    if path.startswith("plugins/"):
        return "PACKAGE"
    if path.startswith("prototypes/") and path.endswith(".md"):
        return "DOCUMENTATION"
    if path.startswith(("tools/", "prototypes/")):
        return "IMPLEMENTATION"
    if path.startswith("docs/"):
        return "DOCUMENTATION"
    return None


def _source_records(model: Mapping[str, Any]) -> tuple[list[tuple[Mapping[str, Any], str]], list[str]]:
    records: list[tuple[Mapping[str, Any], str]] = []
    errors: list[str] = []
    for node in model.get("nodes", []):
        node_id = str(node.get("node_id", "<unknown>"))
        for index, evidence in enumerate(node.get("evidence_refs", [])):
            if not isinstance(evidence, Mapping):
                errors.append(f"{node_id}.evidence_refs[{index}] is not a typed source-evidence object")
            else:
                records.append((evidence, node_id))
    for oracle in model.get("acceptance_oracles", []):
        evidence = oracle.get("evidence_ref")
        if not isinstance(evidence, Mapping):
            errors.append(f"acceptance oracle {oracle.get('domain', '<unknown>')} has no typed source-evidence object")
        else:
            records.append((evidence, f"acceptance-oracle:{oracle.get('domain', '<unknown>')}"))
    return records, errors


def verify_architecture_evidence(
    model: Mapping[str, Any],
    repo_root: str | Path,
    repository_full_name: str,
) -> dict[str, Any]:
    """Verify all typed source evidence against a local Git repository snapshot."""
    errors: list[str] = []
    verified: list[dict[str, Any]] = []
    repo = Path(repo_root).resolve()
    source_revision = model.get("source_revision") if isinstance(model, Mapping) else None

    if not isinstance(model, Mapping):
        return {
            "result": "BLOCKED", "errors": ["architecture model must be an object"],
            "verified_source_count": 0, "state_changed": False,
        }
    if model.get("source_kind") != "REPOSITORY_SNAPSHOT":
        return {
            "result": "BLOCKED",
            "model_id": model.get("model_id"),
            "source_revision": source_revision,
            "errors": ["source evidence verification requires source_kind=REPOSITORY_SNAPSHOT"],
            "verified_source_count": 0,
            "state_changed": False,
        }

    structural = analyze_architecture(model)
    if structural.get("result") != "PASS":
        return {
            "result": "BLOCKED",
            "model_id": model.get("model_id"),
            "source_revision": source_revision,
            "structural_result": structural.get("result"),
            "errors": ["structural assessment must PASS before source evidence can be accepted"],
            "structural_findings": structural.get("findings", []),
            "verified_source_count": 0,
            "state_changed": False,
        }

    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", str(source_revision or "")):
        return {
            "result": "BLOCKED",
            "model_id": model.get("model_id"),
            "source_revision": source_revision,
            "errors": ["source_revision must be a full immutable Git commit SHA"],
            "verified_source_count": 0,
            "state_changed": False,
        }

    try:
        root = Path(_git(repo, "rev-parse", "--show-toplevel").stdout.decode().strip()).resolve()
        if root != repo:
            raise EvidenceVerificationError("repo_root must be the Git worktree root")
        remote = _git(repo, "remote", "get-url", "origin").stdout.decode().strip()
        origin = _remote_identity(remote)
        if origin != repository_full_name.lower():
            raise EvidenceVerificationError("origin repository does not match repository_full_name")
        object_format = _git(repo, "rev-parse", "--show-object-format").stdout.decode().strip()
        if object_format not in {"sha1", "sha256"}:
            raise EvidenceVerificationError(f"unsupported Git object format: {object_format}")
        expected_sha_length = 40 if object_format == "sha1" else 64
        if len(source_revision) != expected_sha_length:
            raise EvidenceVerificationError("source_revision length does not match repository Git object format")
        _git(repo, "cat-file", "-e", f"{source_revision}^{{commit}}")
        head = _git(repo, "rev-parse", "--verify", "HEAD").stdout.decode().strip()
        ancestry = _git(repo, "merge-base", "--is-ancestor", source_revision, head, check=False)
        if ancestry.returncode != 0:
            raise EvidenceVerificationError("snapshot source_revision is not an ancestor of the checked-out HEAD")
    except EvidenceVerificationError as exc:
        return {
            "result": "BLOCKED",
            "model_id": model.get("model_id"),
            "repository": repository_full_name,
            "source_revision": source_revision,
            "errors": [str(exc)],
            "verified_source_count": 0,
            "state_changed": False,
        }

    records, collection_errors = _source_records(model)
    errors.extend(collection_errors)
    unique: dict[str, tuple[Mapping[str, Any], list[str]]] = {}
    for evidence, referrer in records:
        evidence_id = evidence.get("evidence_id")
        if not isinstance(evidence_id, str) or not evidence_id.strip():
            errors.append(f"{referrer}: evidence_id is missing")
            continue
        if evidence_id in unique:
            existing, referrers = unique[evidence_id]
            if dict(existing) != dict(evidence):
                errors.append(f"{evidence_id}: duplicate evidence_id has conflicting metadata")
            else:
                referrers.append(referrer)
        else:
            unique[evidence_id] = (evidence, [referrer])

    digest_function = hashlib.new
    for evidence_id, (evidence, referrers) in sorted(unique.items()):
        locator = evidence.get("locator")
        evidence_revision = evidence.get("source_revision")
        evidence_kind = evidence.get("evidence_kind")
        expected_blob = evidence.get("git_blob_sha")
        expected_size = evidence.get("byte_length")
        if evidence_revision != source_revision:
            errors.append(f"{evidence_id}: evidence source_revision does not match model source_revision")
            continue
        if not isinstance(locator, str):
            errors.append(f"{evidence_id}: locator is missing")
            continue
        try:
            locator_revision, path = _locator_parts(locator, repository_full_name)
            if locator_revision != source_revision:
                raise EvidenceVerificationError("locator commit does not match model source_revision")
            if evidence_kind != _expected_kind(path):
                raise EvidenceVerificationError("evidence_kind does not match repository path category")
            if not isinstance(expected_blob, str) or len(expected_blob) != expected_sha_length:
                raise EvidenceVerificationError("git_blob_sha length does not match repository Git object format")
            if isinstance(expected_size, bool) or not isinstance(expected_size, int) or expected_size < 0:
                raise EvidenceVerificationError("byte_length must be a non-negative integer")

            object_spec = f"{source_revision}:{path}"
            object_type = _git(repo, "cat-file", "-t", object_spec).stdout.decode().strip()
            if object_type != "blob":
                raise EvidenceVerificationError("source locator does not resolve to a Git blob")
            observed_blob = _git(repo, "rev-parse", "--verify", object_spec).stdout.decode().strip()
            content = _git(repo, "cat-file", "blob", object_spec).stdout
            git_hasher = digest_function(object_format)
            git_hasher.update(f"blob {len(content)}\0".encode("ascii"))
            git_hasher.update(content)
            computed_blob = git_hasher.hexdigest()
            if observed_blob != expected_blob or computed_blob != expected_blob:
                raise EvidenceVerificationError("Git blob SHA does not match the pinned source evidence")
            if len(content) != expected_size:
                raise EvidenceVerificationError("source byte_length does not match the pinned source evidence")

            verified.append({
                "evidence_id": evidence_id,
                "evidence_kind": evidence_kind,
                "locator": locator,
                "path": path,
                "git_blob_sha": observed_blob,
                "byte_length": len(content),
                "referrers": sorted(referrers),
            })
        except EvidenceVerificationError as exc:
            errors.append(f"{evidence_id}: {exc}")

    return {
        "result": "PASS" if not errors and len(verified) == len(unique) else "BLOCKED",
        "model_id": model.get("model_id"),
        "product_ref": model.get("product_ref"),
        "repository": repository_full_name,
        "source_revision": source_revision,
        "checked_out_head": head,
        "git_object_format": object_format,
        "source_evidence_count": len(unique),
        "verified_source_count": len(verified),
        "verified_sources": verified,
        "errors": errors,
        "state_changed": False,
        "claim_boundary": (
            "PASS proves that each typed source locator resolves to the declared immutable Git blob "
            "at the model's exact source_revision and that the source commit is an ancestor of checked-out HEAD. "
            "It does not prove graph completeness or that a cited file semantically justifies its assigned node."
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify repository-derived architecture evidence against exact Git objects."
    )
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--model", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        model = json.loads(args.model.read_text(encoding="utf-8"))
        report = verify_architecture_evidence(model, args.repo, args.repository)
    except (OSError, json.JSONDecodeError, TypeError, ValueError) as exc:
        report = {
            "result": "BLOCKED",
            "errors": [f"input or verification error: {exc}"],
            "verified_source_count": 0,
            "state_changed": False,
        }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report.get("result") == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
