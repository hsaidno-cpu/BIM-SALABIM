# SPDX-License-Identifier: Apache-2.0
"""Validate the mirrored plugin package and its declared taxonomy."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins" / "bim-salabim-orchestrator"
EXPECTED_COUNTS = {
    "BSO": 5, "SRC": 6, "ENG": 6, "CTR": 6, "REQ": 6,
    "BIM": 7, "FLO": 6, "EXE": 6, "VER": 6, "SYN": 6,
}


def validate() -> list[str]:
    errors: list[str] = []
    manifest_path = PLUGIN / "plugin.json"
    taxonomy_path = PLUGIN / "references" / "skill-taxonomy.md"
    if not manifest_path.is_file():
        errors.append("plugin.json is missing")
    if not taxonomy_path.is_file():
        errors.append("references/skill-taxonomy.md is missing")
    if errors:
        return errors

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"plugin.json is invalid JSON: {exc}"]
    if manifest.get("name") != "bim-salabim-orchestrator":
        errors.append("plugin name does not match the source package identity")

    skill_files = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    if len(skill_files) != 10:
        errors.append(f"expected 10 SKILL.md files, found {len(skill_files)}")

    taxonomy = taxonomy_path.read_text(encoding="utf-8")
    ids = re.findall(
        r"(?m)^\s*-\s+((?:BSO|SRC|ENG|CTR|REQ|BIM|FLO|EXE|VER|SYN)-\d{2}[A-Z]?)\b",
        taxonomy,
    )
    if len(ids) != 60:
        errors.append(f"expected 60 taxonomy IDs, found {len(ids)}")
    if len(ids) != len(set(ids)):
        errors.append("taxonomy contains duplicate subskill IDs")
    for prefix, expected in EXPECTED_COUNTS.items():
        actual = sum(1 for item in ids if item.startswith(prefix + "-"))
        if actual != expected:
            errors.append(f"{prefix} taxonomy count: expected {expected}, found {actual}")
    if not all(f"BSO-{n:02d}" in ids for n in range(1, 6)):
        errors.append("BSO-01–BSO-05 are not fully represented in the taxonomy")
    if not (ROOT / "LICENSE").is_file() or not (PLUGIN / "LICENSE").is_file():
        errors.append("root and plugin-local LICENSE files are required")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print("FAIL:", problem)
        raise SystemExit(1)
    print("PASS: 10 skills, 60 unique taxonomy IDs, plugin manifest and Apache-2.0 files.")
