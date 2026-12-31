# SPDX-License-Identifier: Apache-2.0
"""Evidence envelope generation and conservative secret redaction."""
from __future__ import annotations
import copy
import re
from datetime import datetime, timezone
from typing import Any, Mapping
from .canonical import object_digest
from .contracts import validate_contract

_SECRET_KEY = re.compile(r"(?:access[_-]?token|refresh[_-]?token|client[_-]?secret|api[_-]?key|password|passwd|private[_-]?key|bearer[_-]?token|cookie|session[_-]?secret|secret|token)", re.I)
_SECRET_TEXT = (
    re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]{8,}"),
    re.compile(r"(?i)((?:api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|password|private[_-]?key|cookie|secret|token)\s*[=:]\s*)[^\s,;]+"),
)


def redact_secrets(value: Any) -> Any:
    """Return a redacted deep copy; never mutate source records."""
    if isinstance(value, Mapping):
        # Drop secret-bearing keys entirely. Keeping the key would make a later
        # secret-field scan ambiguous and risks preserving provider-specific names.
        return {str(k): redact_secrets(v) for k, v in value.items() if not _SECRET_KEY.search(str(k))}
    if isinstance(value, (list, tuple)):
        return [redact_secrets(item) for item in value]
    if isinstance(value, str):
        result = value
        for pattern in _SECRET_TEXT:
            result = pattern.sub(lambda m: m.group(1) + "[REDACTED]", result)
        return result
    return copy.deepcopy(value)


def contains_secret_fields(value: Any) -> bool:
    if isinstance(value, Mapping):
        return any(_SECRET_KEY.search(str(k)) or contains_secret_fields(v) for k, v in value.items())
    if isinstance(value, (list, tuple)):
        return any(contains_secret_fields(v) for v in value)
    if isinstance(value, str):
        scrubbed = re.sub(r"(?i)\[REDACTED\]", "", value)
        return any(p.search(scrubbed) for p in _SECRET_TEXT)
    return False


def build_evidence_envelope(*, analysis_type: str, input_refs: list[str], result_payload: Mapping[str, Any], execution_mode: str,
                            producer_version: str = "0.1.0", repository_refs: list[dict[str, Any]] | None = None,
                            scope: Mapping[str, Any] | None = None, toolchain: list[dict[str, str]] | None = None,
                            limitations: list[str] | None = None) -> dict[str, Any]:
    safe_result = redact_secrets(dict(result_payload))
    result_digest = object_digest(safe_result)
    envelope = {
        "schema_version": "0.1.0", "evidence_id": "MAR-EVD-" + result_digest.split(":", 1)[1][:20],
        "producer": "SYSDEV-CAPABILITY-MAR-001", "producer_version": producer_version, "contract_version": "0.1.0",
        "analysis_type": analysis_type, "input_refs": sorted(set(input_refs)),
        "repository_refs": redact_secrets(repository_refs or []), "scope_digest": object_digest(dict(scope or {})),
        "toolchain": redact_secrets(toolchain or []), "execution_mode": execution_mode, "result_digest": result_digest,
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "limitations": sorted(set(limitations or [])),
    }
    if contains_secret_fields(envelope):
        raise ValueError("secret-bearing evidence fields must be redacted before serialization")
    validate_contract("evidence_envelope", envelope)
    return envelope
