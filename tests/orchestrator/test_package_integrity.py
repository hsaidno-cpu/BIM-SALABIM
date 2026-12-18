# SPDX-License-Identifier: Apache-2.0
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins" / "bim-salabim-orchestrator"


class PackageIntegrityTests(unittest.TestCase):
    def test_source_mirror_has_all_ten_skill_files(self):
        files = list((PLUGIN / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(files), 10)

    def test_taxonomy_has_sixty_unique_ids_and_expected_group_counts(self):
        taxonomy = (PLUGIN / "references" / "skill-taxonomy.md").read_text(encoding="utf-8")
        ids = re.findall(
            r"(?m)^\s*-\s+((?:BSO|SRC|ENG|CTR|REQ|BIM|FLO|EXE|VER|SYN)-\d{2}[A-Z]?)\b",
            taxonomy,
        )
        self.assertEqual(len(ids), 60)
        self.assertEqual(len(ids), len(set(ids)))
        expected = {"BSO": 5, "SRC": 6, "ENG": 6, "CTR": 6, "REQ": 6,
                    "BIM": 7, "FLO": 6, "EXE": 6, "VER": 6, "SYN": 6}
        for prefix, count in expected.items():
            self.assertEqual(sum(i.startswith(prefix + "-") for i in ids), count)
        for i in range(1, 6):
            self.assertIn(f"BSO-{i:02d}", ids)

    def test_source_manifest_has_twenty_one_original_files(self):
        manifest = json.loads(
            (ROOT / "docs" / "orchestrator" / "migration-manifest.json").read_text(encoding="utf-8")
        )
        files = manifest["files"]
        self.assertEqual(len(files), 21)
        self.assertEqual(len({item["source_path"] for item in files}), 21)
        self.assertEqual(len({item["destination_path"] for item in files}), 21)
        for item in files:
            path = ROOT / item["destination_path"]
            self.assertTrue(path.is_file(), item["destination_path"])
            self.assertEqual(path.stat().st_size, item["source_size_bytes"])

    def test_license_exists_for_repository_and_standalone_plugin(self):
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertTrue((PLUGIN / "LICENSE").is_file())
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (PLUGIN / "LICENSE").read_bytes())


if __name__ == "__main__":
    unittest.main()
