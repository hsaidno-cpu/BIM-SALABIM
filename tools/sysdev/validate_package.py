# SPDX-License-Identifier: Apache-2.0
"""Validate the single canonical BIM-SALABIM Sysdev distribution."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "plugins" / "bim-salabim-sysdev"
LEGACY_PACKAGE = ROOT / "plugins" / "bim-salabim-sysdev-orchestrator"

ACTIVE_SKILLS = {
    "bim-master-orchestrator",
    "source-intelligence-aut01",
    "engineering-foundation-aut02",
    "integration-contract-aut03",
    "requirement-task-intelligence",
    "software-systems-development",
    "floss-reuse-intelligence",
    "bounded-engineering-execution",
    "verification-evidence-assurance",
    "knowledge-reconciliation",
    "autonomous-engineering-decision",
    "merger-readiness-engineering",
}
REQUIRED_REFERENCES = {
    "skill-taxonomy.md",
    "product-boundary.md",
    "instruction-bound-approval.md",
    "mrep-acceptance-matrix.md",
    "aedc-decision-policy.md",
    "package-identity-and-migration.md",
    "domain-acceptance-and-collective-learning.md",
    "operating-principles.md",
    "project-baseline-and-authority.md",
    "floss-reuse-policy.md",
    "automation-contract-and-gates.md",
}
EXPECTED_IDS: set[str] = {f"BSO-{n:02d}" for n in range(1, 6)}
for family, number, suffixes in (
    ("SRC", 1, "ABCDEF"),
    ("ENG", 2, "ABCDEF"),
    ("CTR", 3, "ABCDEF"),
    ("REQ", 4, "ABCDEF"),
    ("SYSDEV", 5, "ABCDEFG"),
    ("FLO", 6, "ABCDEF"),
    ("EXE", 7, "ABCDEF"),
    ("VER", 8, "ABCDEF"),
    ("SYN", 9, "ABCDEF"),
    ("AEDC", 1, "ABCDEFGH"),
    ("MREP", 7, "ABCDEFGHI"),
):
    EXPECTED_IDS.update(
        f"{family}-{number:02d}{suffix}" for suffix in suffixes
    )


def validate() -> list[str]:
    errors: list[str] = []
    manifest_path = PACKAGE / "plugin.json"
    codex_path = PACKAGE / ".codex-plugin" / "plugin.json"
    taxonomy_path = PACKAGE / "references" / "skill-taxonomy.md"
    mrep_path = PACKAGE / "skills" / "merger-readiness-engineering" / "SKILL.md"
    aedc_path = PACKAGE / "skills" / "autonomous-engineering-decision" / "SKILL.md"
    decision_engine = ROOT / "tools" / "sysdev" / "decision_engine.py"
    request_schema = ROOT / "tools" / "sysdev" / "contracts" / "decision-request.schema.json"
    result_schema = ROOT / "tools" / "sysdev" / "contracts" / "decision-result.schema.json"

    required_files = (
        manifest_path, codex_path, PACKAGE / ".app.json", taxonomy_path,
        mrep_path, aedc_path, decision_engine, request_schema, result_schema,
    )
    for path in required_files:
        if not path.is_file():
            errors.append(f"required file missing: {path.relative_to(ROOT)}")
    if errors:
        return errors

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        codex_manifest = json.loads(codex_path.read_text(encoding="utf-8"))
        app_manifest = json.loads((PACKAGE / ".app.json").read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [f"invalid package JSON: {exc}"]

    for label, item in (("root", manifest), ("Codex", codex_manifest)):
        if item.get("name") != "bim-salabim-sysdev":
            errors.append(f"{label} manifest identity must be bim-salabim-sysdev")
        if item.get("version") != "0.2.0":
            errors.append(f"{label} manifest version must be 0.2.0")
        if item.get("skills") != "./skills":
            errors.append(f"{label} manifest must expose ./skills")

    if manifest.get("extensions", {}).get("com.openai", {}).get("apps") != "./.app.json":
        errors.append("root manifest must reference the canonical .app.json")
    root_prompt = manifest.get("extensions", {}).get("com.openai", {}).get("interface", {}).get("defaultPrompt")
    if not isinstance(root_prompt, list) or not 1 <= len(root_prompt) <= 3:
        errors.append("root defaultPrompt must be an array of one to three prompts")
    if codex_manifest.get("extensions", {}).get("com.openai", {}).get("apps") != "./.app.json":
        errors.append("Codex manifest must reference the same .app.json")
    if manifest.get("extensions", {}).get("com.openai", {}).get("interface", {}).get("displayName") != "BIM-SALABIM Sysdev":
        errors.append("canonical display name mismatch")
    if codex_manifest.get("extensions", {}).get("com.openai", {}).get("interface", {}).get("displayName") != "BIM-SALABIM Sysdev":
        errors.append("Codex display name mismatch")

    if not {"notion", "github"}.issubset(set(app_manifest.get("apps", {}))):
        errors.append(".app.json must preserve the existing Notion and GitHub connectors")

    skill_files = sorted((PACKAGE / "skills").glob("*/SKILL.md"))
    actual_skills = {path.parent.name for path in skill_files}
    if actual_skills != ACTIVE_SKILLS:
        errors.append(
            f"active skill set mismatch: expected {sorted(ACTIVE_SKILLS)}, "
            f"found {sorted(actual_skills)}"
        )
    if len(skill_files) != 12:
        errors.append(f"expected exactly 12 active skills, found {len(skill_files)}")

    for path in skill_files:
        content = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\s*\nname:\s*([a-z0-9-]+)\s*\n", content)
        if not match:
            errors.append(f"missing/invalid skill frontmatter: {path.relative_to(ROOT)}")
        elif match.group(1) != path.parent.name:
            errors.append(f"skill name/path mismatch: {path.relative_to(ROOT)}")

    taxonomy = taxonomy_path.read_text(encoding="utf-8")
    found_ids = set(re.findall(r"(?m)^- \*\*([A-Z]+-\d{2}[A-I]?):\*\*", taxonomy))
    if found_ids != EXPECTED_IDS:
        errors.append(
            f"taxonomy ID mismatch: expected {len(EXPECTED_IDS)} IDs, "
            f"found {len(found_ids)}; missing={sorted(EXPECTED_IDS-found_ids)}, "
            f"unexpected={sorted(found_ids-EXPECTED_IDS)}"
        )
    if len(found_ids) != 77:
        errors.append(f"expected 77 unique subskill IDs, found {len(found_ids)}")

    missing_refs = REQUIRED_REFERENCES - {
        path.name for path in (PACKAGE / "references").iterdir() if path.is_file()
    }
    if missing_refs:
        errors.append(f"missing canonical references: {sorted(missing_refs)}")

    legacy_sources = PACKAGE / "references" / "legacy-skill-sources"
    for file_name, _ in (
        ("SYS-00-sysdev-engineering.md", "SYS-00"),
        ("ARCH-01-architecture-reconciliation.md", "ARCH-01"),
        ("REPO-02-repository-engineering.md", "REPO-02"),
        ("CTR-03-contract-engineering.md", "CTR-03"),
        ("XRE-04-cross-repository-engineering.md", "XRE-04"),
        ("MIG-05-migration-engineering.md", "MIG-05"),
        ("VER-06-verification-evidence-engineering.md", "VER-06"),
    ):
        if not (legacy_sources / file_name).is_file():
            errors.append(f"legacy source preservation missing: {file_name}")

    if (LEGACY_PACKAGE / "plugin.json").exists():
        errors.append("legacy orchestrator directory still has a loadable plugin.json")
    for path in (LEGACY_PACKAGE / "plugin.legacy.json", LEGACY_PACKAGE / ".app.legacy.json"):
        if not path.is_file():
            errors.append(f"legacy package source snapshot missing: {path.relative_to(ROOT)}")

    mrep = mrep_path.read_text(encoding="utf-8")
    for required in (
        "MREP-0", "MREP-1", "MREP-2", "MREP-3", "MREP-4",
        "MREP-5", "MREP-6", "MREP-7", "MREP-8", "PC-007", "KM2",
        "GOV-01", "Action ID", "exact head SHA", "Architecture Compatibility Report",
        "Capability Ownership Matrix", "Canonical Contract Specifications",
        "Rollback", "Independent acceptance", "not a master orchestrator",
    ):
        if required.lower() not in mrep.lower():
            errors.append(f"MREP profile missing required contract phrase: {required}")

    approval = (PACKAGE / "references" / "instruction-bound-approval.md").read_text(encoding="utf-8")
    for required in ("No repeated approval", "Material branching", "Base SHA", "exact expected head SHA", "single-use nonce"):
        if required.lower() not in approval.lower():
            errors.append(f"Instruction-Bound Approval reference missing: {required}")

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

    docs = ROOT / "docs" / "sysdev"
    for name in ("mrep-profile-spec.md", "aedc-spec.md"):
        if not (docs / name).is_file():
            errors.append(f"docs/sysdev/{name} is missing")
    if not (ROOT / "docs" / "adr" / "ADR-SYSDEV-001-CANONICAL-PACKAGE-IDENTITY.md").is_file():
        errors.append("canonical SYSDEV package identity ADR is missing")
    if not (ROOT / "LICENSE").is_file() or not (PACKAGE / "LICENSE").is_file():
        errors.append("root and canonical package LICENSE files are required")

    return errors


if __name__ == "__main__":
    issues = validate()
    if issues:
        for issue in issues:
            print("FAIL:", issue)
        raise SystemExit(1)
    print("PASS: one canonical SYSDEV package, 12 active skills / 77 subskills, AEDC/MREP boundaries, legacy lineage and evidence contracts.")
