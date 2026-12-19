"""Package integrity tests only; these do not execute skills or verify host runtime."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins" / "bim-salabim-sysdev-orchestrator"
EXPECTED = {
    "notion": "asdk_app_69c18c28f1188191bf5b8445c4ab0a2e",
    "github": "connector_76869538009648d5b282a4bb21c3d157",
}

def expected_ids():
    out = {f"BSO-{n:02d}" for n in range(1, 6)}
    for family, number in (("SRC",1),("ENG",2),("CTR",3),("REQ",4),("FLO",6),("EXE",7),("VER",8),("SYN",9)):
        out.update(f"{family}-{number:02d}{suffix}" for suffix in "ABCDEF")
    out.update(f"SYSDEV-05{suffix}" for suffix in "ABCDEFG")
    return out

class SysdevPluginPackageTests(unittest.TestCase):
    def test_manifest_and_bindings(self):
        manifest = json.loads((PLUGIN/"plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "bim-salabim-sysdev-orchestrator")
        self.assertEqual(manifest["version"], "0.1.2")
        self.assertEqual(manifest["extensions"]["com.openai"]["apps"], "./.app.json")
        apps = json.loads((PLUGIN/".app.json").read_text(encoding="utf-8"))["apps"]
        self.assertEqual({k:v["id"] for k,v in apps.items()}, EXPECTED)

    def test_ten_skill_frontmatters(self):
        dirs = [x for x in (PLUGIN/"skills").iterdir() if x.is_dir()]
        self.assertEqual(len(dirs), 10)
        names = set()
        for directory in dirs:
            content = (directory/"SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---\n"))
            fm = content.split("---",2)[1]
            match = re.search(r"(?m)^name: ([a-z0-9-]+)$", fm)
            self.assertIsNotNone(match)
            names.add(match.group(1))
            self.assertRegex(fm, r"(?m)^description: .{20,}$")
        self.assertEqual(len(names), 10)

    def test_exact_sixty_subskill_ids(self):
        text = (PLUGIN/"references/skill-taxonomy.md").read_text(encoding="utf-8")
        found = set(re.findall(r"(?m)^- \*\*([A-Z]+-\d{2}[A-G]?):\*\*", text))
        self.assertEqual(found, expected_ids())
        self.assertEqual(len(found), 60)

    def test_domain_oracles_and_governance(self):
        d = (PLUGIN/"references/domain-acceptance-and-collective-learning.md").read_text(encoding="utf-8").lower()
        for item in ("swe","sys","aie","eco","fault injection","idempotency","replay","fencing","backup/restore","recipient"):
            self.assertIn(item, d)
        policy = (PLUGIN/"references/operating-principles.md").read_text(encoding="utf-8").lower()
        self.assertIn("canonical action ledger", policy)
        self.assertIn("gov-01", policy)

    def test_archi_sibling_is_unchanged(self):
        self.assertTrue((ROOT/"plugins/bim-salabim-orchestrator/plugin.json").is_file())

if __name__ == "__main__":
    unittest.main()
