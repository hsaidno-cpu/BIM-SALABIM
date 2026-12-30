# SPDX-License-Identifier: Apache-2.0
"""Exact-SHA source forensics; reuses the canonical SYSDEV repository compiler."""
from __future__ import annotations
import sys
import unicodedata
from pathlib import Path
from typing import Any
from .canonical import object_digest
from .evidence import build_evidence_envelope

_SYSDEV_TOOLS = Path(__file__).resolve().parents[1]
if str(_SYSDEV_TOOLS) not in sys.path:
    sys.path.insert(0, str(_SYSDEV_TOOLS))
try:  # Parent modules exist in the full SYSDEV repository; keep non-inventory CLI commands importable standalone.
    from repository_context_compiler import ContextCompilationError, compile_repository_context  # noqa: E402
except ImportError:  # pragma: no cover - exercised by standalone patch tooling
    class ContextCompilationError(RuntimeError):
        pass
    compile_repository_context = None

try:
    from readonly_vertical_slice import snapshot as readonly_state_snapshot  # noqa: E402
except ImportError:  # pragma: no cover - exercised by standalone patch tooling
    readonly_state_snapshot = None


class ForensicError(RuntimeError):
    """Exact-source forensic collection failed closed."""


def path_collisions(files: list[dict[str, Any]]) -> list[dict[str, Any]]:
    buckets: dict[tuple[str, str], list[str]] = {}
    for row in files:
        path = row["path"]
        buckets.setdefault(("CASEFOLD", path.casefold()), []).append(path)
        buckets.setdefault(("NFC", unicodedata.normalize("NFC", path)), []).append(path)
    result, seen = [], set()
    for (kind, _), paths in buckets.items():
        distinct = tuple(sorted(set(paths)))
        if len(distinct) > 1 and (kind, distinct) not in seen:
            result.append({"collision_kind": kind, "paths": list(distinct)})
            seen.add((kind, distinct))
    return sorted(result, key=lambda x: (x["collision_kind"], x["paths"]))


def inspect_repository(repo: str | Path, exact_commit_sha: str, *, expected_repository: str | None = None,
                       authority_class: str = "UNKNOWN", data_classification: str = "UNKNOWN",
                       rights_status: str = "UNKNOWN", max_total_bytes: int = 256 * 1024 * 1024) -> dict[str, Any]:
    """Read an exact commit from a clean checkout; the existing compiler refuses dirty trees and filters."""
    try:
        if compile_repository_context is None or readonly_state_snapshot is None:
            raise ForensicError("exact-SHA inventory requires the existing SYSDEV repository_context_compiler.py and readonly_vertical_slice.py modules")
        repo_path = Path(repo).expanduser().resolve(strict=True)
        state_before = readonly_state_snapshot(repo_path)
        context = compile_repository_context(repo_path, exact_commit_sha, expected_repository=expected_repository,
            authority_class=authority_class, data_classification=data_classification,
            rights_status=rights_status, max_total_bytes=max_total_bytes)
        state_after = readonly_state_snapshot(repo_path)
        if state_before != state_after:
            raise ForensicError("repository/Git metadata fingerprint changed during forensic inspection; result is rejected")
    except ForensicError:
        raise
    except (ContextCompilationError, OSError, ValueError, RuntimeError) as exc:
        raise ForensicError(str(exc)) from exc
    repository, source_record = context["repository_context"], context["source_record"]
    files = [{
        "path": row["path"], "mode": row["mode"], "object_type": row["object_type"],
        "git_object_id": row["object_id"], "git_object_format": repository["git_object_format"],
        "byte_length": row["byte_length"], "raw_content_sha256": row["content_digest"],
        "read_state": row["read_state"], "classification": row["classification"],
    } for row in repository["files"]]
    core = {
        "repository_id": repository["repository_id"], "canonical_locator": repository["canonical_locator"],
        "commit_sha": repository["commit_sha"], "tree_sha": repository["tree_sha"],
        "git_object_format": repository["git_object_format"], "manifest_digest": repository["manifest_digest"],
        "entry_count": repository["entry_count"], "blob_count": repository["blob_count"],
        "gitlink_count": repository["gitlink_count"], "total_blob_bytes": repository["total_blob_bytes"],
        "enumeration_state": "PARTIAL" if repository["gitlink_count"] else "COMPLETE",
        "access_state": source_record["access_state"], "files": files,
        "dependency_inventory": repository["dependency_inventory"], "path_collisions": path_collisions(files),
    }
    snapshot = {"schema_version": "0.1.0", "snapshot_id": "MAR-SNP-" + object_digest(core).split(":", 1)[1][:20],
                "source": core, "source_record": source_record, "limitations": list(source_record.get("limitations", [])),
                "execution": {"repository_unchanged": True, "state_before_digest": object_digest(state_before),
                              "state_after_digest": object_digest(state_after), "external_side_effects": False,
                              "execution_mode": "READ_ONLY"}}
    snapshot["evidence"] = build_evidence_envelope(
        analysis_type="REPOSITORY_FORENSICS", input_refs=[source_record["source_id"]], result_payload=snapshot,
        execution_mode="READ_ONLY", repository_refs=[{
            "repository_id": repository["repository_id"], "commit_sha": repository["commit_sha"],
            "tree_sha": repository["tree_sha"], "object_format": repository["git_object_format"],
            "manifest_digest": repository["manifest_digest"]}],
        scope={"operation": "EXACT_SHA_SOURCE_INVENTORY", "repository": repository["repository_id"]},
        toolchain=[{"name": "git", "version": "HOST_VERSION_NOT_PINNED"}], limitations=snapshot["limitations"])
    return snapshot
