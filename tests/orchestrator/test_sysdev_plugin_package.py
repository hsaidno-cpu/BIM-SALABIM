# SPDX-License-Identifier: Apache-2.0
"""Package identity migration checks; no host runtime is inferred."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CANONICAL = ROOT / "plugins" / "bim-salabim-sysdev"
LEGACY = ROOT / "plugins" / "bim-salabim-sysdev-orchestrator"


class SysdevPluginPackageMigrationTests(unittest.TestCase):
    def test_only_canonical_distribution_has_active_manifest(self):
        manifest = json.loads((CANONICAL / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "bim-salabim-sysdev")
        self.assertEqual(manifest["version"], "0.2.0")
        self.assertFalse((LEGACY / "plugin.json").exists())
        self.assertTrue((LEGACY / "plugin.legacy.json").is_file())

    def test_canonical_package_has_twelve_skill_frontmatters(self):
        dirs = [p for p in (CANONICAL / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]
        self.assertEqual(len(dirs), 12)
        names = set()
        for directory in dirs:
            content = (directory / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---\n"))
            fm = content.split("---", 2)[1]
            match = re.search(r"(?m)^name: ([a-z0-9-]+)$", fm)
            self.assertIsNotNone(match)
            names.add(match.group(1))
            self.assertRegex(fm, r"(?m)^description: .{20,}$")
        self.assertEqual(len(names), 12)

    def test_canonical_taxonomy_has_seventy_seven_unique_subskill_ids(self):
        taxonomy = (CANONICAL / "references" / "skill-taxonomy.md").read_text(encoding="utf-8")
        found = re.findall(r"(?m)^- \*\*([A-Z]+-\d{2}[A-I]?):\*\*", taxonomy)
        self.assertEqual(len(found), 77)
        self.assertEqual(len(found), len(set(found)))

    def test_legacy_manifest_and_app_bindings_are_preserved(self):
        self.assertTrue((LEGACY / "plugin.legacy.json").is_file())
        self.assertTrue((LEGACY / ".app.legacy.json").is_file())
        self.assertTrue((LEGACY / "references" / "skill-taxonomy.md").is_file())
        self.assertTrue((LEGACY / "skills" / "bim-master-orchestrator" / "SKILL.md").is_file())

    def test_archive_is_explicit_and_points_to_canonical_package(self):
        readme = (LEGACY / "README.md").read_text(encoding="utf-8").lower()
        self.assertIn("archived", readme)
        self.assertIn("non-loadable", readme)
        self.assertIn("bim-salabim-sysdev", readme)


if __name__ == "__main__":
    unittest.main()
