# SPDX-License-Identifier: Apache-2.0
"""SQLite event/nonce receipt store, not an Action Ledger or task database."""
from __future__ import annotations

from datetime import datetime, timezone
import sqlite3
from pathlib import Path


class EventStore:
    def __init__(self, path: str | Path) -> None:
        self.path = str(path)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path, timeout=10)
        conn.row_factory = sqlite3.Row
        return conn

    def _initialize(self) -> None:
        with self._connect() as conn:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS event_receipts (
                    provider TEXT NOT NULL,
                    event_id TEXT NOT NULL,
                    payload_digest TEXT NOT NULL,
                    state TEXT NOT NULL CHECK (
                        state IN ('PROCESSING','SUCCEEDED','FAILED')
                    ),
                    attempts INTEGER NOT NULL DEFAULT 1,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    error_code TEXT,
                    PRIMARY KEY (provider, event_id)
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS approval_nonces (
                    nonce TEXT PRIMARY KEY,
                    action_id TEXT NOT NULL,
                    consumed_at TEXT NOT NULL
                )
            """)

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat()

    def claim(self, provider: str, event_id: str, payload_digest: str) -> bool:
        """Claim a new/failed event; duplicate in-flight or successful events skip."""
        if not provider or not event_id or not payload_digest:
            raise ValueError("provider, event_id and payload_digest are required")
        now = self._now()
        with self._connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute(
                "SELECT state FROM event_receipts WHERE provider=? AND event_id=?",
                (provider, event_id),
            ).fetchone()
            if row is None:
                conn.execute(
                    "INSERT INTO event_receipts "
                    "(provider,event_id,payload_digest,state,attempts,created_at,updated_at) "
                    "VALUES (?,?,?,'PROCESSING',1,?,?)",
                    (provider, event_id, payload_digest, now, now),
                )
                return True
            if row["state"] in ("PROCESSING", "SUCCEEDED"):
                return False
            conn.execute(
                "UPDATE event_receipts SET payload_digest=?, state='PROCESSING', "
                "attempts=attempts+1, updated_at=?, error_code=NULL "
                "WHERE provider=? AND event_id=?",
                (payload_digest, now, provider, event_id),
            )
            return True

    def complete(self, provider: str, event_id: str) -> None:
        with self._connect() as conn:
            cur = conn.execute(
                "UPDATE event_receipts SET state='SUCCEEDED', updated_at=?, error_code=NULL "
                "WHERE provider=? AND event_id=? AND state='PROCESSING'",
                (self._now(), provider, event_id),
            )
            if cur.rowcount != 1:
                raise ValueError("event is not currently claimed")

    def fail(self, provider: str, event_id: str, error_code: str) -> None:
        if not error_code:
            raise ValueError("error_code is required")
        with self._connect() as conn:
            cur = conn.execute(
                "UPDATE event_receipts SET state='FAILED', updated_at=?, error_code=? "
                "WHERE provider=? AND event_id=? AND state='PROCESSING'",
                (self._now(), error_code, provider, event_id),
            )
            if cur.rowcount != 1:
                raise ValueError("event is not currently claimed")

    def consume_nonce(self, nonce: str, action_id: str) -> bool:
        """Atomically consume a one-time approval nonce; returns False on reuse."""
        if not nonce or not action_id:
            raise ValueError("nonce and action_id are required")
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT OR IGNORE INTO approval_nonces(nonce,action_id,consumed_at) "
                "VALUES (?,?,?)",
                (nonce, action_id, self._now()),
            )
            return cur.rowcount == 1

    def get(self, provider: str, event_id: str) -> dict | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM event_receipts WHERE provider=? AND event_id=?",
                (provider, event_id),
            ).fetchone()
            return dict(row) if row else None
