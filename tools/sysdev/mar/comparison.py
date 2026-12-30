# SPDX-License-Identifier: Apache-2.0
"""Deterministic path/blob-level differential assurance."""
from __future__ import annotations
from typing import Any
import re
from .canonical import object_digest
from .evidence import build_evidence_envelope


class ComparisonError(ValueError):
    """Two snapshots cannot be compared safely."""


def _file_map(snapshot: dict[str, Any]) -> dict[str, dict[str, Any]]:
    source = snapshot.get("source")
    if not isinstance(source, dict) or not isinstance(source.get("files"), list):
        raise ComparisonError("snapshot requires source metadata and file inventory")
    result = {}
    object_format = source.get("git_object_format")
    oid_length = 40 if object_format == "sha1" else 64 if object_format == "sha256" else 0
    if not oid_length:
        raise ComparisonError("snapshot has no supported Git object format")
    for row in source["files"]:
        if not isinstance(row, dict) or not isinstance(row.get("path"), str) or not row["path"]:
            raise ComparisonError("snapshot contains an invalid path row")
        if row["path"] in result:
            raise ComparisonError(f"duplicate path: {row['path']}")
        object_id = row.get("git_object_id")
        if not isinstance(object_id, str) or len(object_id) != oid_length:
            raise ComparisonError(f"path {row['path']} has a Git object ID inconsistent with {object_format}")
        if row.get("object_type") == "blob":
            digest = row.get("raw_content_sha256")
            if digest is not None and (not isinstance(digest, str) or not re.fullmatch(r"sha256:[a-f0-9]{64}", digest)):
                raise ComparisonError(f"path {row['path']} has an invalid raw-content SHA-256")
        result[row["path"]] = row
    return result


def compare_snapshots(baseline: dict[str, Any], observed: dict[str, Any]) -> dict[str, Any]:
    """Compare exact snapshots while preserving both input baselines."""
    before, after = baseline.get("source", {}), observed.get("source", {})
    if before.get("repository_id") != after.get("repository_id"):
        raise ComparisonError("repository identities differ; explicit cross-repository mapping is required")
    if not before.get("commit_sha") or not after.get("commit_sha"):
        raise ComparisonError("both snapshots must contain exact commit SHAs")
    before_length = 40 if before.get("git_object_format") == "sha1" else 64 if before.get("git_object_format") == "sha256" else 0
    after_length = 40 if after.get("git_object_format") == "sha1" else 64 if after.get("git_object_format") == "sha256" else 0
    if not before_length or before_length != after_length:
        raise ComparisonError("both snapshots must use the same supported Git object format")
    if (len(before["commit_sha"]) != before_length or len(after["commit_sha"]) != after_length
            or not re.fullmatch(r"[a-f0-9]{%d}" % before_length, before["commit_sha"])
            or not re.fullmatch(r"[a-f0-9]{%d}" % after_length, after["commit_sha"])):
        raise ComparisonError("both snapshots must use full immutable commit object IDs")
    for side, source in (("baseline", before), ("observed", after)):
        if not isinstance(source.get("tree_sha"), str) or not re.fullmatch(r"[a-f0-9]{%d}" % before_length, source["tree_sha"]):
            raise ComparisonError(f"{side} snapshot must carry a full immutable tree SHA")
    left, right = _file_map(baseline), _file_map(observed)
    deltas = []
    for path in sorted(set(left) | set(right)):
        old, new = left.get(path), right.get(path)
        if old is None:
            status, details = "ADDED", {"old": None, "new": new}
        elif new is None:
            status, details = "REMOVED", {"old": old, "new": None}
        elif old.get("object_type") != new.get("object_type"):
            status, details = "TYPE_CHANGED", {"old": old, "new": new}
        else:
            old_digest, new_digest = old.get("raw_content_sha256"), new.get("raw_content_sha256")
            comparable = bool(old_digest and new_digest)
            mode_changed = old.get("mode") != new.get("mode")
            if not comparable:
                status = "UNKNOWN"
            elif old_digest != new_digest:
                status = "CONTENT_MODIFIED"
            elif mode_changed:
                status = "MODE_CHANGED"
            else:
                status = "UNCHANGED"
            details = {"old": {"mode": old.get("mode"), "git_object_id": old.get("git_object_id"), "raw_content_sha256": old_digest, "byte_length": old.get("byte_length")},
                       "new": {"mode": new.get("mode"), "git_object_id": new.get("git_object_id"), "raw_content_sha256": new_digest, "byte_length": new.get("byte_length")},
                       "content_comparable": comparable}
        deltas.append({"path": path, "status": status, **details})
    incomplete = (before.get("enumeration_state") != "COMPLETE" or after.get("enumeration_state") != "COMPLETE"
                  or before.get("access_state") != "READABLE" or after.get("access_state") != "READABLE"
                  or any(row["status"] == "UNKNOWN" for row in deltas)
                  or bool(before.get("path_collisions")) or bool(after.get("path_collisions")))
    changed = [row for row in deltas if row["status"] != "UNCHANGED"]
    removed_by_digest: dict[str, list[str]] = {}
    added_by_digest: dict[str, list[str]] = {}
    for row in deltas:
        if row["status"] == "REMOVED" and row.get("old", {}).get("raw_content_sha256"):
            removed_by_digest.setdefault(row["old"]["raw_content_sha256"], []).append(row["path"])
        elif row["status"] == "ADDED" and row.get("new", {}).get("raw_content_sha256"):
            added_by_digest.setdefault(row["new"]["raw_content_sha256"], []).append(row["path"])
    rename_candidates = []
    for digest in sorted(set(removed_by_digest) & set(added_by_digest)):
        if len(removed_by_digest[digest]) == 1 and len(added_by_digest[digest]) == 1:
            rename_candidates.append({"from": removed_by_digest[digest][0], "to": added_by_digest[digest][0],
                                      "raw_content_sha256": digest, "status": "RENAME_CANDIDATE_NOT_CONFIRMED"})
    result = {
        "schema_version": "0.1.0",
        "comparison_id": "MAR-DIFF-" + object_digest({"base": before.get("commit_sha"), "head": after.get("commit_sha"), "deltas": deltas}).split(":", 1)[1][:20],
        "result": "PARTIAL" if incomplete else ("PASS" if not changed else "DIFFERENT"),
        "baseline_ref": {"repository_id": before.get("repository_id"), "commit_sha": before.get("commit_sha"), "tree_sha": before.get("tree_sha"), "object_format": before.get("git_object_format"), "manifest_digest": before.get("manifest_digest")},
        "observed_ref": {"repository_id": after.get("repository_id"), "commit_sha": after.get("commit_sha"), "tree_sha": after.get("tree_sha"), "object_format": after.get("git_object_format"), "manifest_digest": after.get("manifest_digest")},
        "summary": {name: sum(row["status"] == name for row in deltas) for name in ("UNCHANGED","ADDED","REMOVED","CONTENT_MODIFIED","MODE_CHANGED","TYPE_CHANGED","UNKNOWN")},
        "path_deltas": deltas, "rename_candidates": rename_candidates, "baseline_mutated": False,
        "limitations": sorted(set(baseline.get("limitations", []) + observed.get("limitations", []))),
    }
    result["evidence"] = build_evidence_envelope(analysis_type="DIFFERENTIAL_SOURCE_ASSURANCE",
        input_refs=[baseline.get("snapshot_id", "BASELINE_UNKNOWN"), observed.get("snapshot_id", "OBSERVED_UNKNOWN")],
        result_payload=result, execution_mode="READ_ONLY", repository_refs=[result["baseline_ref"], result["observed_ref"]],
        scope={"operation": "PATH_BLOB_COMPARISON", "repository_id": before.get("repository_id")}, limitations=result["limitations"])
    return result
