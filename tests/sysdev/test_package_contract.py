# SPDX-License-Identifier: Apache-2.0
"""Contract tests for the canonical BIM-SALABIM Sysdev skill package."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "sysdev"))
from validate_package import validate  # noqa: E402


class SysdevPackageContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.package = ROOT / "plugins" / "bim-salabim-sysdev"

    def test_canonical_package_validator_passes(self) -> None:
        self.assertEqual(validate(), [])

    def test_canonical_manifest_and_codex_identity_match(self) -> None:
        manifest = json.loads((self.package / "plugin.json").read_text(encoding="utf-8"))
        codex = json.loads((self.package / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "bim-salabim-sysdev")
        self.assertEqual(manifest["version"], "0.2.0")
        self.assertEqual(codex["name"], manifest["name"])
        self.assertEqual(codex["version"], manifest["version"])

    def test_canonical_active_inventory_has_twelve_skills(self) -> None:
        files = list((self.package / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(files), 12)

    def test_mrep_is_a_specialist_profile_not_a_master_orchestrator(self) -> None:
        skill = (self.package / "skills" / "merger-readiness-engineering" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("specialist engineering profile", skill.lower())
        self.assertIn("not a master orchestrator", skill.lower())

    def test_mrep_consumes_aedc(self) -> None:
        aedc = (self.package / "skills" / "autonomous-engineering-decision" / "SKILL.md").read_text(encoding="utf-8")
        mrep = (self.package / "skills" / "merger-readiness-engineering" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("MREP supplies merger-specific requirements", aedc)
        self.assertIn("MREP delegates", mrep)

    def test_instruction_bound_approval_avoids_repeated_routine_approval(self) -> None:
        approval = (self.package / "references" / "instruction-bound-approval.md").read_text(encoding="utf-8").lower()
        self.assertIn("no repeated approval", approval)
        self.assertIn("material branching", approval)
        self.assertIn("action id", approval)
        self.assertIn("single-use nonce", approval)

    def test_pc007_precedes_km2(self) -> None:
        skill = (self.package / "skills" / "merger-readiness-engineering" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("do not start km2 until pc-007", skill)

    def test_required_mrep_phases_are_present_in_order(self) -> None:
        skill = (self.package / "skills" / "merger-readiness-engineering" / "SKILL.md").read_text(encoding="utf-8")
        positions = [skill.index(f"MREP-{n}") for n in range(9)]
        self.assertEqual(positions, sorted(positions))

    def test_aedc_policy_contracts_are_valid_json(self) -> None:
        request_schema = ROOT / "tools" / "sysdev" / "contracts" / "decision-request.schema.json"
        result_schema = ROOT / "tools" / "sysdev" / "contracts" / "decision-result.schema.json"
        json.loads(request_schema.read_text(encoding="utf-8"))
        json.loads(result_schema.read_text(encoding="utf-8"))

    def test_legacy_skill_definitions_remain_preserved(self) -> None:
        archive = self.package / "references" / "legacy-skill-sources"
        for name in (
            "SYS-00-sysdev-engineering.md",
            "ARCH-01-architecture-reconciliation.md",
            "REPO-02-repository-engineering.md",
            "CTR-03-contract-engineering.md",
            "XRE-04-cross-repository-engineering.md",
            "MIG-05-migration-engineering.md",
            "VER-06-verification-evidence-engineering.md",
        ):
            self.assertTrue((archive / name).is_file(), name)

    def test_only_one_sysdev_distribution_is_installable(self) -> None:
        archived = ROOT / "plugins" / "bim-salabim-sysdev-orchestrator"
        self.assertFalse((archived / "plugin.json").exists())
        self.assertTrue((archived / "plugin.legacy.json").is_file())
        self.assertTrue((archived / ".app.legacy.json").is_file())

    def test_archi_sibling_is_unchanged(self) -> None:
        self.assertTrue((ROOT / "plugins/bim-salabim-orchestrator/plugin.json").is_file())


if __name__ == "__main__":
    unittest.main()
