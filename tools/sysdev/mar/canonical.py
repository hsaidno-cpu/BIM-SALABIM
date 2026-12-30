# SPDX-License-Identifier: Apache-2.0
"""Canonical serialization and digest helpers."""
from __future__ import annotations
import hashlib
import json
from typing import Any


def canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def sha256_digest(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def object_digest(value: Any) -> str:
    return sha256_digest(canonical_json_bytes(value))
