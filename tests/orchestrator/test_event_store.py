# SPDX-License-Identifier: Apache-2.0
import tempfile
import unittest
from pathlib import Path

from tools.orchestrator_sync.event_store import EventStore


class EventStoreTests(unittest.TestCase):
    def test_duplicate_success_is_idempotently_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = EventStore(Path(tmp) / "events.sqlite")
            self.assertTrue(store.claim("notion", "evt-1", "sha256:a"))
            store.complete("notion", "evt-1")
            self.assertFalse(store.claim("notion", "evt-1", "sha256:a"))
            row = store.get("notion", "evt-1")
            self.assertEqual(row["state"], "SUCCEEDED")
            self.assertEqual(row["attempts"], 1)

    def test_failed_event_can_be_retried_and_attempt_counted(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = EventStore(Path(tmp) / "events.sqlite")
            self.assertTrue(store.claim("github", "evt-2", "sha256:b"))
            store.fail("github", "evt-2", "TRANSIENT_PROVIDER_ERROR")
            self.assertTrue(store.claim("github", "evt-2", "sha256:b"))
            row = store.get("github", "evt-2")
            self.assertEqual(row["state"], "PROCESSING")
            self.assertEqual(row["attempts"], 2)

    def test_duplicate_inflight_event_is_not_claimed_twice(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = EventStore(Path(tmp) / "events.sqlite")
            self.assertTrue(store.claim("github", "evt-3", "sha256:c"))
            self.assertFalse(store.claim("github", "evt-3", "sha256:c"))

    def test_invalid_receipt_cannot_be_completed(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = EventStore(Path(tmp) / "events.sqlite")
            with self.assertRaises(ValueError):
                store.complete("github", "missing")

    def test_approval_nonce_is_single_use(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = EventStore(Path(tmp) / "events.sqlite")
            self.assertTrue(store.consume_nonce("nonce-1", "action-1"))
            self.assertFalse(store.consume_nonce("nonce-1", "action-1"))
            self.assertFalse(store.consume_nonce("nonce-1", "action-2"))
            self.assertTrue(store.consume_nonce("nonce-2", "action-1"))


if __name__ == "__main__":
    unittest.main()
