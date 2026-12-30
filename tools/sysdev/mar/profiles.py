# SPDX-License-Identifier: Apache-2.0
"""Profile-specific migration prerequisites loaded from versioned descriptors."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Mapping

PROFILE_PATH = Path(__file__).resolve().parent / "migration-profiles.json"


class ProfileValidationError(ValueError):
    """A migration input does not satisfy its selected profile."""


def load_profiles() -> dict[str, Any]:
    data = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    profiles = data.get("profiles")
    if not isinstance(profiles, list) or not profiles:
        raise ProfileValidationError("migration profile registry is missing or empty")
    result = {}
    for profile in profiles:
        profile_id = profile.get("profile_id")
        if not isinstance(profile_id, str) or profile_id in result:
            raise ProfileValidationError("migration profile IDs must be unique nonempty strings")
        result[profile_id] = profile
    return result


def validate_profile_inputs(profile_id: str, profile_inputs: Mapping[str, Any] | None) -> list[str]:
    profiles = load_profiles()
    if profile_id not in profiles:
        raise ProfileValidationError(f"unsupported migration profile: {profile_id}")
    values = dict(profile_inputs or {})
    required = profiles[profile_id].get("required_inputs", [])
    return [key for key in required if key not in values or values[key] in (None, "", [])]


def get_profile(profile_id: str) -> dict[str, Any]:
    profiles = load_profiles()
    if profile_id not in profiles:
        raise ProfileValidationError(f"unsupported migration profile: {profile_id}")
    return profiles[profile_id]
