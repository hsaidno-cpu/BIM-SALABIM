# SPDX-License-Identifier: Apache-2.0
"""Compile a deterministic, read-only repository context from an exact Git commit.

This tool reads Git objects only. It does not fetch providers, mutate refs, run
repository code, install dependencies, or write into the inspected repository.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from readonly_vertical_slice import (  # noqa: E402
    dependency_rows,
    git,
    safe_output_path,
    safe_repo_id,
    snapshot,
    write_report_exclusive,
)

SHA1_RE = re.compile(r"^[a-f0-9]{40}$")
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")
DATA_CLASSIFICATIONS = {"PUBLIC", "INTERNAL", "CONFIDENTIAL", "RESTRICTED", "UNKNOWN"}
AUTHORITY_CLASSES = {"CANONICAL", "SNAPSHOT", "REFERENCE", "UNKNOWN", "CONFLICTED"}
RIGHTS_STATES = {"CLEARED", "RESTRICTED", "UNKNOWN", "NOT_APPLICABLE"}
DEFAULT_MAX_TOTAL_BYTES = 256 * 1024 * 1024
BATCH_SIZE = 64


class ContextCompilationError(RuntimeError):
    """A requested repository context cannot be compiled safely."""


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def sha256_digest(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def classify_path(path: str) -> str:
    name = Path(path).name.casefold()
    lower = path.casefold()
    if lower.startswith(".github/workflows/"):
        return "WORKFLOW"
    if name in {
        "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock",
        "pyproject.toml", "requirements.txt", "requirements-dev.txt",
        "cargo.toml", "cargo.lock", "go.mod", "go.sum",
    } or name.endswith((".lock", ".lockb")):
        return "DEPENDENCY_MANIFEST"
    if lower.startswith(("tests/", "test/")) or name.startswith("test_") or ".test." in name:
        return "TEST"
    if lower.startswith(("docs/", "doc/")) or name in {"readme", "readme.md", "changelog.md"}:
        return "DOCUMENTATION"
    if lower.startswith((".github/", "config/", "configs/")) or name.endswith(
        (".toml", ".yaml", ".yml", ".ini", ".cfg", ".json", ".xml")
    ):
        return "CONFIGURATION"
    if Path(path).suffix.casefold() in {
        ".py", ".rs", ".go", ".ts", ".tsx", ".js", ".jsx", ".sql",
        ".sh", ".ps1", ".java", ".kt", ".c", ".h", ".cpp", ".cs",
    }:
        return "SOURCE"
    return "OTHER"


def repository_id_from_remote(remote_url: str) -> str:
    """Return owner/repository only for recognizable GitHub remotes."""
    return safe_repo_id(remote_url)


def _safe_git_environment() -> dict[str, str]:
    env = os.environ.copy()
    protected = {
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY",
        "GIT_ALTERNATE_OBJECT_DIRECTORIES",
        "GIT_COMMON_DIR",
        "GIT_CONFIG_PARAMETERS",
        "GIT_CONFIG_COUNT",
    }
    for key in protected:
        env.pop(key, None)
    for key in list(env):
        if key.startswith("GIT_CONFIG_KEY_") or key.startswith("GIT_CONFIG_VALUE_"):
            env.pop(key, None)
    env.update(
        {
            "GIT_OPTIONAL_LOCKS": "0",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_NO_REPLACE_OBJECTS": "1",
            "GIT_NO_LAZY_FETCH": "1",
            "LC_ALL": "C",
        }
    )
    return env


def _cat_file_sizes(repo: Path, object_ids: list[str]) -> dict[str, int]:
    """Read all object sizes in batched Git metadata queries."""
    sizes: dict[str, int] = {}
    for start in range(0, len(object_ids), BATCH_SIZE):
        chunk = object_ids[start : start + BATCH_SIZE]
        command = [
            "git",
            "-C",
            str(repo),
            "--no-optional-locks",
            "-c",
            "core.fsmonitor=false",
            "-c",
            "core.untrackedCache=false",
            "cat-file",
            "--batch-check=%(objectname) %(objecttype) %(objectsize)",
        ]
        completed = subprocess.run(
            command,
            input=("\\n".join(chunk) + "\\n").encode("ascii"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=_safe_git_environment(),
            check=False,
        )
        if completed.returncode != 0:
            detail = completed.stderr.decode("utf-8", "replace").strip()
            raise ContextCompilationError(f"git cat-file --batch-check failed: {detail}")
        rows = completed.stdout.decode("ascii", "strict").splitlines()
        if len(rows) != len(chunk):
            raise ContextCompilationError("truncated git cat-file size response")
        for expected_oid, row in zip(chunk, rows):
            parts = row.split()
            if len(parts) != 3 or parts[0] != expected_oid or parts[1] != "blob":
                raise ContextCompilationError(f"expected blob metadata for {expected_oid}; got {row!r}")
            try:
                sizes[expected_oid] = int(parts[2])
            except ValueError as exc:
                raise ContextCompilationError(f"invalid blob size for {expected_oid}") from exc
    return sizes


def _cat_file_batch(repo: Path, object_ids: list[str], max_total_bytes: int) -> dict[str, dict[str, Any]]:
    """Read blob bytes in bounded batches to calculate size and SHA-256."""
    result: dict[str, dict[str, Any]] = {}
    for start in range(0, len(object_ids), BATCH_SIZE):
        chunk = object_ids[start : start + BATCH_SIZE]
        command = [
            "git",
            "-C",
            str(repo),
            "--no-optional-locks",
            "-c",
            "core.fsmonitor=false",
            "-c",
            "core.untrackedCache=false",
            "cat-file",
            "--batch",
        ]
        completed = subprocess.run(
            command,
            input=("\n".join(chunk) + "\n").encode("ascii"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=_safe_git_environment(),
            check=False,
        )
        if completed.returncode != 0:
            detail = completed.stderr.decode("utf-8", "replace").strip()
            raise ContextCompilationError(f"git cat-file --batch failed: {detail}")
        output = completed.stdout
        cursor = 0
        for expected_oid in chunk:
            header_end = output.find(b"\n", cursor)
            if header_end < 0:
                raise ContextCompilationError("truncated git cat-file batch header")
            header = output[cursor:header_end].decode("ascii", "strict").split()
            cursor = header_end + 1
            if len(header) != 3 or header[0] != expected_oid or header[1] != "blob":
                raise ContextCompilationError(
                    f"expected blob {expected_oid}; Git returned {header!r}"
                )
            try:
                size = int(header[2])
            except ValueError as exc:
                raise ContextCompilationError(f"invalid blob size for {expected_oid}") from exc
            if size < 0 or size > max_total_bytes:
                raise ContextCompilationError(
                    f"blob {expected_oid} exceeds the configured total-byte limit"
                )
            end = cursor + size
            if end > len(output) or end >= len(output) or output[end : end + 1] != b"\n":
                raise ContextCompilationError(f"truncated Git object bytes for {expected_oid}")
            data = output[cursor:end]
            result[expected_oid] = {
                "byte_length": size,
                "content_digest": sha256_digest(data),
            }
            cursor = end + 1
        if cursor != len(output):
            raise ContextCompilationError("unexpected trailing bytes in Git batch output")
    return result


def _tree_entries(repo: Path, tree_sha: str) -> list[dict[str, str]]:
    raw = git(repo, "ls-tree", "-r", "-z", "--full-tree", tree_sha)
    rows: list[dict[str, str]] = []
    for item in raw.split(b"\0"):
        if not item:
            continue
        try:
            metadata, path_bytes = item.split(b"\t", 1)
            mode, object_type, object_id = metadata.decode("ascii").split(" ", 2)
        except (ValueError, UnicodeDecodeError) as exc:
            raise ContextCompilationError("Git tree entry could not be parsed") from exc
        if object_type not in {"blob", "commit"}:
            raise ContextCompilationError(
                f"unsupported Git tree object type {object_type!r}"
            )
        rows.append(
            {
                "path": os.fsdecode(path_bytes),
                "mode": mode,
                "object_type": object_type,
                "object_id": object_id,
            }
        )
    rows.sort(key=lambda item: item["path"])
    return rows


def compile_repository_context(
    repo: Path,
    commit_sha: str,
    *,
    expected_repository: str | None = None,
    authority_class: str = "UNKNOWN",
    data_classification: str = "UNKNOWN",
    rights_status: str = "UNKNOWN",
    max_total_bytes: int = DEFAULT_MAX_TOTAL_BYTES,
) -> dict[str, Any]:
    """Compile an immutable repository context from the checked-out exact HEAD."""
    repo = repo.expanduser().resolve(strict=True)
    if not repo.is_dir():
        raise ContextCompilationError("--repo must resolve to a directory")
    if authority_class not in AUTHORITY_CLASSES:
        raise ContextCompilationError(f"unsupported authority class: {authority_class}")
    if data_classification not in DATA_CLASSIFICATIONS:
        raise ContextCompilationError(f"unsupported data classification: {data_classification}")
    if rights_status not in RIGHTS_STATES:
        raise ContextCompilationError(f"unsupported rights status: {rights_status}")
    if max_total_bytes <= 0:
        raise ContextCompilationError("max_total_bytes must be positive")
    if not (SHA1_RE.fullmatch(commit_sha) or SHA256_RE.fullmatch(commit_sha)):
        raise ContextCompilationError("commit_sha must be a full lowercase SHA-1 or SHA-256 object ID")

    state = snapshot(repo)
    if not state["status_clean"]:
        raise ContextCompilationError(
            "dirty or untracked repository; exact-source context requires a clean checkout"
        )

    object_format = git(repo, "rev-parse", "--show-object-format").decode("ascii").strip()
    expected_length = {"sha1": 40, "sha256": 64}.get(object_format)
    if expected_length is None:
        raise ContextCompilationError(f"unsupported Git object format: {object_format}")
    if len(commit_sha) != expected_length:
        raise ContextCompilationError(
            f"{object_format} repository requires {expected_length}-character commit IDs"
        )

    resolved_commit = git(repo, "rev-parse", "--verify", f"{commit_sha}^{{commit}}").decode("ascii").strip()
    if resolved_commit != commit_sha:
        raise ContextCompilationError("commit_sha is not a full exact commit object ID")
    if state["head_sha"] != commit_sha:
        raise ContextCompilationError(
            "checked-out HEAD differs from requested commit_sha; checkout the exact commit first"
        )
    tree_sha = git(repo, "rev-parse", "--verify", f"{commit_sha}^{{tree}}").decode("ascii").strip()
    if tree_sha != state["tree_sha"]:
        raise ContextCompilationError("resolved commit tree differs from the checked-out source snapshot")

    remote_url = git(repo, "remote", "get-url", "origin", allow_failure=True).decode(
        "utf-8", "replace"
    ).strip()
    observed_repository = repository_id_from_remote(remote_url)
    expected_id = safe_repo_id(expected_repository) if expected_repository else None
    if expected_repository and expected_id == "UNKNOWN/UNKNOWN":
        raise ContextCompilationError("expected_repository must be owner/name")
    if expected_id and observed_repository != "UNKNOWN/UNKNOWN" and observed_repository != expected_id:
        raise ContextCompilationError(
            f"origin repository {observed_repository} does not match expected {expected_id}"
        )
    repository_id = observed_repository if observed_repository != "UNKNOWN/UNKNOWN" else (
        expected_id or "UNKNOWN/UNKNOWN"
    )
    canonical_locator = (
        f"https://github.com/{repository_id}"
        if repository_id != "UNKNOWN/UNKNOWN"
        else f"urn:sysdev:local-repository:{commit_sha[:16]}"
    )

    entries = _tree_entries(repo, tree_sha)
    blob_ids = [item["object_id"] for item in entries if item["object_type"] == "blob"]
    blob_sizes = _cat_file_sizes(repo, sorted(set(blob_ids)))
    total_bytes = sum(blob_sizes.values())
    if total_bytes > max_total_bytes:
        raise ContextCompilationError(
            f"repository blob bytes ({total_bytes}) exceed configured limit ({max_total_bytes})"
        )
    blob_metadata = _cat_file_batch(repo, sorted(set(blob_ids)), max_total_bytes)

    files: list[dict[str, Any]] = []
    dependency_inventory: list[dict[str, Any]] = []
    gitlinks = 0
    for item in entries:
        path = item["path"]
        if item["object_type"] == "commit":
            gitlinks += 1
            files.append(
                {
                    **item,
                    "entry_kind": "GITLINK",
                    "classification": "SUBMODULE",
                    "byte_length": None,
                    "content_digest": None,
                    "read_state": "POINTER_ONLY_NOT_DEREFERENCED",
                }
            )
            continue
        metadata = blob_metadata[item["object_id"]]
        row = {
            **item,
            "entry_kind": "BLOB",
            "classification": classify_path(path),
            "byte_length": metadata["byte_length"],
            "content_digest": metadata["content_digest"],
            "read_state": "READABLE",
        }
        files.append(row)
        basename = Path(path).name
        if basename in {
            "package.json",
            "requirements.txt",
            "requirements-dev.txt",
            "pyproject.toml",
            "Cargo.toml",
            "go.mod",
        }:
            raw_blob = git(repo, "cat-file", "blob", item["object_id"])
            rows = dependency_rows(path, raw_blob)
            dependency_inventory.append(
                {
                    "manifest_path": path,
                    "git_blob_sha": item["object_id"],
                    "content_digest": metadata["content_digest"],
                    "ecosystem": basename,
                    "dependencies": rows,
                    "parse_state": "PARSED" if rows or not raw_blob.strip() else "EMPTY_OR_UNDECLARED",
                }
            )

    manifest_core = {
        "repository_id": repository_id,
        "object_format": object_format,
        "commit_sha": commit_sha,
        "tree_sha": tree_sha,
        "files": files,
        "dependency_inventory": dependency_inventory,
    }
    manifest_digest = sha256_digest(canonical_json(manifest_core))
    observed_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    source_id_fragment = re.sub(r"[^A-Z0-9-]+", "-", repository_id.upper()).strip("-")
    source_id_fragment = source_id_fragment or f"LOCAL-{commit_sha[:12].upper()}"
    source_id = ("SRC-REPO-" + source_id_fragment)[:80]
    limitations: list[str] = []
    if gitlinks:
        limitations.append(
            f"{gitlinks} submodule/gitlink entries were inventoried as immutable pointers; child repositories were not fetched."
        )
    if repository_id == "UNKNOWN/UNKNOWN":
        limitations.append("Canonical owner/repository identity was not asserted by origin or caller.")
    source_record = {
        "contract_version": "0.2.0",
        "source_id": source_id,
        "source_system": "LOCAL_REPOSITORY",
        "object_type": "repository_snapshot",
        "canonical_locator": canonical_locator,
        "authority_class": authority_class,
        "revision": {
            "revision_id": f"{object_format}:{commit_sha}",
            "ref": commit_sha,
            "commit_sha": commit_sha,
            "tree_sha": tree_sha,
        },
        "retrieved_at": observed_at,
        "content_digest": manifest_digest,
        "access_state": "PARTIAL" if gitlinks else "READABLE",
        "pagination_state": "COMPLETE",
        "pagination": {
            "method": "git ls-tree -r -z --full-tree",
            "complete": True,
            "entry_count": len(entries),
            "blob_count": len(blob_ids),
            "gitlink_count": gitlinks,
            "next_cursor": None,
        },
        "data_classification": data_classification,
        "rights_status": rights_status,
        "parent_source_ids": [],
        "limitations": limitations,
    }
    return {
        "schema_version": "0.1.0",
        "context_kind": "SYSDEV_REPOSITORY_CONTEXT",
        "source_record": source_record,
        "repository_context": {
            "repository_id": repository_id,
            "canonical_locator": canonical_locator,
            "commit_sha": commit_sha,
            "tree_sha": tree_sha,
            "git_object_format": object_format,
            "observed_branch": state["branch"],
            "checkout_state": "CLEAN",
            "worktree_manifest_digest": state["worktree_manifest_digest"],
            "entry_count": len(entries),
            "blob_count": len(blob_ids),
            "gitlink_count": gitlinks,
            "total_blob_bytes": total_bytes,
            "manifest_digest": manifest_digest,
            "files": files,
            "dependency_inventory": dependency_inventory,
        },
        "analysis_boundary": {
            "level": "EXACT_SOURCE_INVENTORY_AND_DECLARED_DEPENDENCIES",
            "semantic_architecture_analysis": "NOT_PERFORMED",
            "requirement_to_file_semantics": "NOT_PERFORMED",
            "remote_provider_acquisition": "NOT_PERFORMED",
            "host_invocation": "NOT_VERIFIED",
            "repository_mutation": False,
            "target_builds_or_tests": False,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--commit-sha", required=True)
    parser.add_argument("--expected-repository")
    parser.add_argument("--authority-class", choices=sorted(AUTHORITY_CLASSES), default="UNKNOWN")
    parser.add_argument("--data-classification", choices=sorted(DATA_CLASSIFICATIONS), default="UNKNOWN")
    parser.add_argument("--rights-status", choices=sorted(RIGHTS_STATES), default="UNKNOWN")
    parser.add_argument("--max-total-bytes", type=int, default=DEFAULT_MAX_TOTAL_BYTES)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        repo = args.repo.expanduser().resolve(strict=True)
        result = compile_repository_context(
            repo,
            args.commit_sha,
            expected_repository=args.expected_repository,
            authority_class=args.authority_class,
            data_classification=args.data_classification,
            rights_status=args.rights_status,
            max_total_bytes=args.max_total_bytes,
        )
        payload = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.output:
            output = safe_output_path(repo, args.output)
            write_report_exclusive(output, payload)
            print(
                json.dumps(
                    {
                        "source_id": result["source_record"]["source_id"],
                        "commit_sha": result["repository_context"]["commit_sha"],
                        "manifest_digest": result["repository_context"]["manifest_digest"],
                        "entry_count": result["repository_context"]["entry_count"],
                        "report_path": str(output),
                        "host_invocation": "NOT_VERIFIED",
                    }
                )
            )
        else:
            print(payload, end="")
        return 0
    except Exception as exc:
        print(f"REPOSITORY_CONTEXT_BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
