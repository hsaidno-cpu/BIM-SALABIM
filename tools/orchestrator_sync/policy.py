# SPDX-License-Identifier: Apache-2.0
"""Fail-closed authority-aware synchronization policy.

This module separates change detection from authorization. It is safe for
read-only/dry-run classification without provider credentials.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib
import json
from typing import Any, Mapping


NOTION_KNOWLEDGE_KINDS = frozenset({
    "concept", "requirement", "architecture", "prompt", "sop",
    "roadmap_reference", "work_item_definition",
})
GITHUB_EVIDENCE_KINDS = frozenset({
    "commit", "pull_request", "ci_run", "release", "artifact",
})
DENIED_TARGET_FIELDS = frozenset({
    "status", "approval", "priority", "dependency_state", "owner",
    "roadmap_state", "milestone_state", "acceptance_state",
})


@dataclass(frozen=True)
class SyncChange:
    source_system: str
    source_kind: str
    source_id: str
    source_revision: str
    payload_digest: str
    target_system: str
    target_kind: str
    target_locator: str
    target_fields: tuple[str, ...] = ()


@dataclass(frozen=True)
class SyncDecision:
    disposition: str
    direction: str
    automatic_write_allowed: bool
    draft_pr_required: bool
    human_review_required: bool
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def canonical_digest(value: Any) -> str:
    """Return a deterministic SHA-256 digest for JSON-compatible data."""
    encoded = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return "sha256:" + hashlib.sha256(encoded).hexdigest()


def idempotency_key(
    provider: str,
    event_id: str,
    source_id: str,
    source_revision: str,
    target: str,
    operation: str,
) -> str:
    values = {
        "provider": provider.lower(),
        "event_id": event_id,
        "source_id": source_id,
        "source_revision": source_revision,
        "target": target,
        "operation": operation,
    }
    return canonical_digest(values)


def evaluate_change(change: SyncChange) -> SyncDecision:
    """Classify permitted propagation; unknown ownership always fails closed."""
    required = (
        change.source_system, change.source_kind, change.source_id,
        change.source_revision, change.payload_digest, change.target_system,
        change.target_kind, change.target_locator,
    )
    if any(not value for value in required):
        return SyncDecision(
            "HOLD_INCOMPLETE_SOURCE", "unknown", False, False, True,
            "A stable source identity, revision, digest and target are mandatory.",
        )

    source = change.source_system.lower()
    target = change.target_system.lower()

    if source == "notion" and target == "github":
        if change.source_kind not in NOTION_KNOWLEDGE_KINDS:
            return SyncDecision(
                "HOLD_SOURCE_KIND", "notion-to-github", False, False, True,
                "This Notion object type is not eligible for automatic mirroring.",
            )
        if not (
            change.target_kind == "versioned_snapshot"
            and change.target_locator.startswith("docs/notion-snapshots/")
        ):
            return SyncDecision(
                "BLOCK_TARGET", "notion-to-github", False, False, True,
                "Notion knowledge may only be mirrored under docs/notion-snapshots/.",
            )
        return SyncDecision(
            "PREPARE_DRAFT_PR", "notion-to-github", True, True, True,
            "Create/update a versioned source snapshot and draft PR; never merge.",
        )

    if source == "github" and target == "notion":
        if change.source_kind not in GITHUB_EVIDENCE_KINDS:
            return SyncDecision(
                "HOLD_SOURCE_KIND", "github-to-notion", False, False, True,
                "GitHub source kind is not eligible for evidence-index propagation.",
            )
        if change.target_kind != "evidence_index":
            return SyncDecision(
                "BLOCK_TARGET", "github-to-notion", False, False, True,
                "GitHub changes may update only an existing Notion evidence index.",
            )
        denied = DENIED_TARGET_FIELDS.intersection(change.target_fields)
        if denied:
            return SyncDecision(
                "BLOCK_AUTHORITY_OVERWRITE", "github-to-notion", False, False, True,
                "GitHub cannot write Notion authority fields: "
                + ", ".join(sorted(denied)),
            )
        return SyncDecision(
            "UPDATE_EVIDENCE_METADATA", "github-to-notion", True, False, False,
            "Update only allowlisted evidence locators, SHAs, digests and run links.",
        )

    return SyncDecision(
        "HOLD_UNKNOWN_AUTHORITY", "unknown", False, False, True,
        "No authority mapping exists for this source/target pair.",
    )


def validate_authorization(
    envelope: Mapping[str, Any],
    expected: Mapping[str, str],
    now: datetime | None = None,
) -> tuple[bool, str]:
    """Validate exact-head GOV-01 binding; nonce uniqueness is separately consumed."""
    required = (
        "action_id", "repository", "operation", "base_sha",
        "expected_head_sha", "scope_digest", "evidence_digest",
        "approving_authority", "decision", "issued_at", "expires_at",
        "nonce", "receipt_locator",
    )
    missing = [field for field in required if not envelope.get(field)]
    if missing:
        return False, "missing authorization fields: " + ", ".join(missing)
    if envelope["approving_authority"] != "GOV-01":
        return False, "approval authority is not GOV-01"
    if envelope["decision"] != "APPROVE":
        return False, "approval decision is not APPROVE"

    binding_fields = (
        "action_id", "repository", "operation", "base_sha",
        "expected_head_sha", "scope_digest", "evidence_digest",
    )
    mismatches = [
        field for field in binding_fields
        if field not in expected or envelope[field] != expected[field]
    ]
    if mismatches:
        return False, "authorization binding mismatch: " + ", ".join(mismatches)

    now = now or datetime.now(timezone.utc)
    try:
        issued = datetime.fromisoformat(str(envelope["issued_at"]).replace("Z", "+00:00"))
        expires = datetime.fromisoformat(str(envelope["expires_at"]).replace("Z", "+00:00"))
    except ValueError:
        return False, "issued_at or expires_at is not valid ISO-8601"
    if issued.tzinfo is None or expires.tzinfo is None:
        return False, "authorization timestamps must include a timezone"
    if issued > now:
        return False, "authorization is not yet valid"
    if expires <= now:
        return False, "authorization has expired"
    return True, "exact GOV-01 binding validated; consume nonce before mutation"
