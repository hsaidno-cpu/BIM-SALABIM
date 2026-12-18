# SPDX-License-Identifier: Apache-2.0
import unittest
from datetime import datetime, timezone

from tools.orchestrator_sync.policy import (
    SyncChange, canonical_digest, evaluate_change, idempotency_key,
    validate_authorization,
)


class SyncPolicyTests(unittest.TestCase):
    def notion_change(self, **overrides):
        values = dict(
            source_system="notion", source_kind="concept", source_id="page-123",
            source_revision="rev-7", payload_digest="sha256:abc",
            target_system="github", target_kind="versioned_snapshot",
            target_locator="docs/notion-snapshots/page-123.md",
        )
        values.update(overrides)
        return SyncChange(**values)

    def github_evidence(self, **overrides):
        values = dict(
            source_system="github", source_kind="pull_request", source_id="pr-9",
            source_revision="head-sha-123", payload_digest="sha256:def",
            target_system="notion", target_kind="evidence_index",
            target_locator="https://app.notion.com/page-123",
            target_fields=("GitHub PR", "Head SHA", "Evidence Locator"),
        )
        values.update(overrides)
        return SyncChange(**values)

    def test_notion_knowledge_becomes_draft_pr_only(self):
        result = evaluate_change(self.notion_change())
        self.assertEqual(result.disposition, "PREPARE_DRAFT_PR")
        self.assertTrue(result.automatic_write_allowed)
        self.assertTrue(result.draft_pr_required)
        self.assertTrue(result.human_review_required)

    def test_notion_snapshot_target_is_path_allowlisted(self):
        result = evaluate_change(self.notion_change(target_locator="src/main.py"))
        self.assertEqual(result.disposition, "BLOCK_TARGET")
        self.assertFalse(result.automatic_write_allowed)

    def test_notion_approval_objects_are_not_mirrored_automatically(self):
        result = evaluate_change(self.notion_change(source_kind="approval"))
        self.assertEqual(result.disposition, "HOLD_SOURCE_KIND")
        self.assertFalse(result.automatic_write_allowed)

    def test_github_evidence_only_updates_notion_evidence_index(self):
        result = evaluate_change(self.github_evidence())
        self.assertEqual(result.disposition, "UPDATE_EVIDENCE_METADATA")
        self.assertTrue(result.automatic_write_allowed)
        self.assertFalse(result.human_review_required)

    def test_github_cannot_overwrite_notion_status_or_approval(self):
        result = evaluate_change(self.github_evidence(
            target_fields=("Evidence Locator", "status", "approval")
        ))
        self.assertEqual(result.disposition, "BLOCK_AUTHORITY_OVERWRITE")
        self.assertFalse(result.automatic_write_allowed)

    def test_github_code_change_cannot_be_pushed_as_notion_evidence_only(self):
        result = evaluate_change(self.github_evidence(source_kind="code_change"))
        self.assertEqual(result.disposition, "HOLD_SOURCE_KIND")

    def test_unknown_target_fails_closed(self):
        result = evaluate_change(self.notion_change(
            target_system="unknown", target_kind="mirror"
        ))
        self.assertEqual(result.disposition, "HOLD_UNKNOWN_AUTHORITY")

    def test_missing_revision_or_digest_fails_closed(self):
        result = evaluate_change(self.notion_change(source_revision="", payload_digest=""))
        self.assertEqual(result.disposition, "HOLD_INCOMPLETE_SOURCE")

    def test_digest_and_idempotency_are_stable(self):
        self.assertEqual(canonical_digest({"b": 2, "a": 1}),
                         canonical_digest({"a": 1, "b": 2}))
        a = idempotency_key("GitHub", "evt-1", "commit-1", "sha-a", "notion", "evidence")
        b = idempotency_key("github", "evt-1", "commit-1", "sha-a", "notion", "evidence")
        self.assertEqual(a, b)
        self.assertNotEqual(a, idempotency_key(
            "github", "evt-2", "commit-1", "sha-a", "notion", "evidence"
        ))

    def test_exact_authorization_passes_only_for_matching_binding(self):
        now = datetime(2026, 12, 18, 3, 0, tzinfo=timezone.utc)
        expected = {
            "action_id": "BSB-MIG-ORCH-20261218-001",
            "repository": "hsaidno-cpu/BIM-SALABIM",
            "operation": "create-migration-branch-and-draft-pr",
            "base_sha": "base-sha",
            "expected_head_sha": "head-sha",
            "scope_digest": "tree-sha",
            "evidence_digest": "NOT_RUN",
        }
        envelope = {
            **expected,
            "approving_authority": "GOV-01",
            "decision": "APPROVE",
            "issued_at": "2026-12-18T02:00:00+00:00",
            "expires_at": "2026-12-18T04:00:00+00:00",
            "nonce": "one-time-nonce-001",
            "receipt_locator": "notion://approval/placeholder",
        }
        valid, _ = validate_authorization(envelope, expected, now)
        self.assertTrue(valid)
        envelope["expected_head_sha"] = "different-head"
        valid, reason = validate_authorization(envelope, expected, now)
        self.assertFalse(valid)
        self.assertIn("expected_head_sha", reason)

    def test_expired_authorization_is_rejected(self):
        now = datetime(2026, 12, 18, 5, 0, tzinfo=timezone.utc)
        expected = {
            "action_id":"x", "repository":"r", "operation":"op", "base_sha":"b",
            "expected_head_sha":"h", "scope_digest":"s", "evidence_digest":"e",
        }
        envelope = {
            **expected, "approving_authority":"GOV-01", "decision":"APPROVE",
            "issued_at":"2026-12-18T02:00:00+00:00",
            "expires_at":"2026-12-18T04:00:00+00:00",
            "nonce":"n", "receipt_locator":"receipt",
        }
        valid, reason = validate_authorization(envelope, expected, now)
        self.assertFalse(valid)
        self.assertIn("expired", reason)


if __name__ == "__main__":
    unittest.main()
