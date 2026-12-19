# SPDX-License-Identifier: Apache-2.0
"""Validate BIM-SALABIM Sysdev plugin and the MREP specialist profile."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "plugins" / "bim-salabim-sysdev"
SKILLS = {
    "sysdev-engineering",
    "architecture-reconciliation",
    "repository-engineering",
    "contract-engineering",
    "cross-repository-engineering",
    "migration-engineering",
    "verification-evidence-engineering",
    "merger-readiness-engineering",
    "autonomous-engineering-decision",
}
REQUIRED_REFERENCES = {
    "skill-taxonomy.md",
    "product-boundary.md",
    "instruction-bound-approval.md",
    "mrep-acceptance-matrix.md",
    "aedc-decision-policy.md",
}


def validate() -> list[str]:
    errors: list[str] = []
    manifest_path = PACKAGE / "plugin.json"
    taxonomy_path = PACKAGE / "references" / "skill-taxonomy.md"
    mrep_path = PACKAGE / "skills" / "merger-readiness-engineering" / "SKILL.md"
    aedc_path = PACKAGE / "skills" / "autonomous-engineering-decision" / "SKILL.md"
    decision_engine = ROOT / "tools" / "sysdev" / "decision_engine.py"
    request_schema = ROOT / "tools" / "sysdev" / "contracts" / "decision-request.schema.json"
    result_schema = ROOT / "tools" / "sysdev" / "contracts" / "decision-result.schema.json"

    for path in (manifest_path, taxonomy_path, mrep_path, aedc_path, decision_engine, request_schema, result_schema):
        if not path.is_file():
            errors.append(f"required file missing: {path.relative_to(ROOT)}")
    if errors:
        return errors

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        codex_manifest = json.loads((PACKAGE / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        app_manifest = json.loads((PACKAGE / ".app.json").read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [f"invalid package JSON: {exc}"]

    if manifest.get("name") != "bim-salabim-sysdev":
        errors.append("plugin.json name must be bim-salabim-sysdev")
    if codex_manifest.get("name") != manifest.get("name"):
        errors.append("Codex and root plugin identities differ")
    if manifest.get("skills") != "./skills" or codex_manifest.get("skills") != "./skills":
        errors.append("both manifests must expose ./skills")
    if not {"notion", "github"}.issubset(set(app_manifest.get("apps", {}))):
        errors.append(".app.json must reference the existing Notion and GitHub connectors")

    skill_files = sorted((PACKAGE / "skills").glob("*/SKILL.md"))
    actual_skills = {p.parent.name for p in skill_files}
    if actual_skills != SKILLS:
        errors.append(f"skill set mismatch: expected {sorted(SKILLS)}, found {sorted(actual_skills)}")

    for path in skill_files:
        content = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\s*\nname:\s*([a-z0-9-]+)\s*\n", content)
        if not match:
            errors.append(f"missing/invalid skill frontmatter: {path.relative_to(ROOT)}")
        elif match.group(1) != path.parent.name:
            errors.append(f"skill name/path mismatch: {path.relative_to(ROOT)}")

    missing_refs = REQUIRED_REFERENCES - {
        p.name for p in (PACKAGE / "references").glob("*") if p.is_file()
    }
    if missing_refs:
        errors.append(f"missing references: {sorted(missing_refs)}")

    mrep = mrep_path.read_text(encoding="utf-8")
    for required in (
        "MREP-0", "MREP-1", "MREP-2", "MREP-3", "MREP-4",
        "MREP-5", "MREP-6", "MREP-7", "MREP-8",
        "PC-007", "KM2", "GOV-01", "Action ID", "exact head SHA",
        "Architecture Compatibility Report", "Capability Ownership Matrix",
        "Canonical Contract Specifications", "Rollback",
        "Independent acceptance", "not a master orchestrator",
    ):
        if required.lower() not in mrep.lower():
            errors.append(f"MREP profile missing required contract phrase: {required}")

    approval = (PACKAGE / "references" / "instruction-bound-approval.md").read_text(encoding="utf-8")
    for required in ("No repeated approval", "Material branching", "Base SHA", "exact expected head SHA", "single-use nonce"):
        if required.lower() not in approval.lower():
            errors.append(f"Instruction-Bound Approval reference missing: {required}")

    docs = ROOT / "docs" / "sysdev"
    if not (docs / "mrep-profile-spec.md").is_file():
        errors.append("docs/sysdev/mrep-profile-spec.md is missing")
    if not (docs / "aedc-spec.md").is_file():
        errors.append("docs/sysdev/aedc-spec.md is missing")

    aedc = aedc_path.read_text(encoding="utf-8")
    for component in ("AEDC-01A", "AEDC-01B", "AEDC-01C", "AEDC-01D", "AEDC-01E", "AEDC-01F", "AEDC-01G", "AEDC-01H"):
        if component not in aedc:
            errors.append(f"AEDC component missing: {component}")
    if "MREP supplies merger-specific requirements and gates but delegates decision-making and execution planning to AEDC" not in aedc:
        errors.append("MREP must delegate decision governance to AEDC")
    try:
        json.loads(request_schema.read_text(encoding="utf-8"))
        json.loads(result_schema.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"AEDC JSON Schema is invalid: {exc}")

    if not (ROOT / "LICENSE").is_file() or not (PACKAGE / "LICENSE").is_file():
        errors.append("root and package-local LICENSE files are required")
    return errors


if __name__ == "__main__":
    issues = validate()
    if issues:
        for issue in issues:
            print("FAIL:", issue)
        raise SystemExit(1)
    print("PASS: Sysdev package identity, 9 skills, AEDC decision contracts, MREP phases, governance, and evidence contract.")
