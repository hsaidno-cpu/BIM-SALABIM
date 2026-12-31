# SPDX-License-Identifier: Apache-2.0
"""Versioned MAR contract validation; uses the existing SYSDEV jsonschema dependency."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from jsonschema import Draft202012Validator, FormatChecker

SCHEMA_DIR = Path(__file__).resolve().parent / "schemas"
CONTRACTS = {
    "evidence_envelope": "evidence-envelope.schema.json",
    "failure_finding": "failure-finding.schema.json",
    "preflight_check": "preflight-check.schema.json",
    "migration_plan": "migration-plan.schema.json",
    "benchmark_fixture": "benchmark-fixture.schema.json",
}


class ContractValidationError(ValueError):
    """A MAR artifact violates its versioned contract."""


def load_schema(name: str) -> dict[str, Any]:
    if name not in CONTRACTS:
        raise ContractValidationError(f"unknown MAR contract: {name}")
    try:
        schema = json.loads((SCHEMA_DIR / CONTRACTS[name]).read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        return schema
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise ContractValidationError(f"cannot load MAR schema {name}: {exc}") from exc


def validate_contract(name: str, instance: Any) -> None:
    validator = Draft202012Validator(load_schema(name), format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(instance), key=lambda e: (tuple(map(str, e.absolute_path)), e.message))
    if errors:
        error = errors[0]
        pointer = "/".join(map(str, error.absolute_path)) or "$"
        raise ContractValidationError(f"{name} violation at {pointer}: {error.message}")
