# SPDX-License-Identifier: Apache-2.0
"""Read-only Stage-I runner tests on disposable Git repositories."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "tools" / "sysdev" / "readonly_vertical_slice.py"


class ReadOnlyVerticalSliceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        subprocess.run(["git", "-C", str(self.repo), "config", "user.name", "SYSDEV Test"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "config", "user.email", "sysdev-test@example.invalid"], check=True)
        (self.repo / "README.md").write_text("# Fixture repository\n", encoding="utf-8")
        (self.repo / "package.json").write_text(json.dumps({"name":"fixture-repo","version":"1.0.0","dependencies":{"example-lib":"^1.0.0"}}), encoding="utf-8")
        package = self.repo / "plugins" / "bim-salabim-sysdev"
        (package / "skills" / "bim-master-orchestrator").mkdir(parents=True)
        (package / "references" / "open-horizon-intelligence").mkdir(parents=True)
        (package / "plugin.json").write_text(json.dumps({"name":"bim-salabim-sysdev","version":"0.2.0"}), encoding="utf-8")
        (package / "skills" / "bim-master-orchestrator" / "SKILL.md").write_text("---\nname: bim-master-orchestrator\n---\n# BSO-00\n", encoding="utf-8")
        domains = [
            {"id":f"OHPI-SD-{number:02d}","skill_families":["BSO-00"],"oracle":f"oracle_{number:02d}","scope":["fixture"],"activation_triggers":["fixture"],"outputs":["fixture"],"acceptance_criteria":["fixture"]}
            for number in range(1,13)
        ]
        domain_map = {
            "version":"0.2.0","routing_owner":"BSO-00","capability_registry_owner":"HSAR","domains":domains,
            "sequencing_baseline":{"stages":[
                {"id":"stage_1","primary_domains":["OHPI-SD-01","OHPI-SD-03","OHPI-SD-04","OHPI-SD-05","OHPI-SD-07"],"guardrail_domains":["OHPI-SD-02","OHPI-SD-09"]},
                {"id":"stage_2","primary_domains":["OHPI-SD-06","OHPI-SD-08","OHPI-SD-11"],"guardrail_domains":["OHPI-SD-02","OHPI-SD-09"],"conditional_domains":["OHPI-SD-10"]},
                {"id":"stage_3","primary_domains":["OHPI-SD-12"],"guardrail_domains":["OHPI-SD-02","OHPI-SD-09"]}
            ]}
        }
        (package / "references" / "open-horizon-intelligence" / "domain-map.json").write_text(json.dumps(domain_map), encoding="utf-8")
        (package / "references" / "open-horizon-intelligence" / "stage-sequencing.md").write_text("# Stage I\n", encoding="utf-8")
        (package / "references" / "open-horizon-intelligence" / "acceptance-matrix.md").write_text("# Acceptance\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.repo), "add", "."], check=True)
        subprocess.run(["git", "-C", str(self.repo), "commit", "-qm", "fixture baseline"], check=True)
        self.head = subprocess.check_output(["git", "-C", str(self.repo), "rev-parse", "HEAD"], text=True).strip()
        self.report = self.root / "report.json"

    def tearDown(self):
        self.temp.cleanup()

    def command(self, output):
        return [
            sys.executable, "-B", str(RUNNER), "--repo", str(self.repo),
            "--repository-id", "fixture/repo",
            "--instruction", "Analyze the test repository read-only and prepare a traceable plan.",
            "--requirement", "Identify exact source revision and repository structure.",
            "--requirement", "Route Stage-I domains and prove no repository mutation.",
            "--output", str(output)
        ]

    def test_route_exact_source_and_unchanged_state(self):
        result = subprocess.run(self.command(self.report), capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(self.report.read_text(encoding="utf-8"))
        self.assertEqual(report["route"]["router"], "BSO-00")
        self.assertEqual(set(report["route"]["primary_domains"]), {"OHPI-SD-01","OHPI-SD-03","OHPI-SD-04","OHPI-SD-05","OHPI-SD-07"})
        self.assertEqual(set(report["route"]["guardrail_domains"]), {"OHPI-SD-02","OHPI-SD-09"})
        self.assertEqual(report["source"]["commit_sha"], self.head)
        self.assertTrue(report["execution"]["repository_unchanged"])
        self.assertIn("git_admin_manifest_digest", report["execution"]["state_before"])
        self.assertEqual(report["execution"]["state_before"], report["execution"]["state_after"])
        self.assertEqual(report["route"]["host_invocation"], "NOT_VERIFIED")

    def test_output_inside_target_is_rejected(self):
        target = self.repo / "forbidden-report.json"
        result = subprocess.run(self.command(target), capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(target.exists())

    def test_dirty_checkout_fails_closed_and_is_preserved(self):
        marker = self.repo / "untracked.txt"
        marker.write_text("preserve", encoding="utf-8")
        result = subprocess.run(self.command(self.report), capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertTrue(marker.exists())
        self.assertEqual(marker.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main()
