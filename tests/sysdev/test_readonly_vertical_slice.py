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
        (self.repo / "requirements-dev.txt").write_text("example-python-lib==1.2.3\\n", encoding="utf-8")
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
        self.tree = subprocess.check_output(["git", "-C", str(self.repo), "rev-parse", f"{self.head}^{{tree}}"], text=True).strip()
        self.report = self.root / "report.json"

    def tearDown(self):
        self.temp.cleanup()

    def command(self, output, repo=None):
        return [
            sys.executable, "-B", str(RUNNER), "--repo", str(repo or self.repo),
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
        self.assertEqual(report["source"]["tree_sha"], self.tree)
        self.assertTrue(report["execution"]["repository_unchanged"])
        self.assertIn("git_admin_manifest_digest", report["execution"]["state_before"])
        self.assertEqual(report["execution"]["state_before"], report["execution"]["state_after"])
        self.assertEqual(report["route"]["host_invocation"], "NOT_VERIFIED")
        self.assertEqual(report["analysis"]["analysis_boundary"]["level"], "STRUCTURAL_INVENTORY_ONLY")
        self.assertTrue(all(row["source_evidence_ids"] for row in report["requirements"]))
        self.assertTrue(any(row["manifest_path"] == "requirements-dev.txt" for row in report["analysis"]["dependency_inventory"]))

    def test_report_validator_rejects_unresolved_source_evidence(self):
        result = subprocess.run(self.command(self.report), capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        validator = ROOT / "tools" / "sysdev" / "validate_contracts.py"
        valid = subprocess.run([sys.executable, "-B", str(validator), "--report", str(self.report)], capture_output=True, text=True)
        self.assertEqual(valid.returncode, 0, valid.stdout + valid.stderr)
        report = json.loads(self.report.read_text(encoding="utf-8"))
        report["requirements"][0]["source_evidence_ids"] = ["EVD-UNKNOWN"]
        self.report.write_text(json.dumps(report), encoding="utf-8")
        invalid = subprocess.run([sys.executable, "-B", str(validator), "--report", str(self.report)], capture_output=True, text=True)
        self.assertNotEqual(invalid.returncode, 0)
        self.assertIn("unresolved source evidence IDs", invalid.stdout + invalid.stderr)

    def test_output_inside_target_is_rejected(self):
        target = self.repo / "forbidden-report.json"
        result = subprocess.run(self.command(target), capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(target.exists())

    def test_output_inside_git_metadata_is_rejected(self):
        target = self.repo / ".git" / "forbidden-report.json"
        result = subprocess.run(self.command(target), capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(target.exists())

    def test_subdirectory_input_cannot_write_to_parent_worktree(self):
        nested = self.repo / "nested"
        nested.mkdir()
        target = self.repo / "parent-report.json"
        result = subprocess.run(self.command(target, repo=nested), capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(target.exists())

    def test_existing_hardlink_output_is_never_overwritten(self):
        outside_alias = self.root / "outside-alias.txt"
        tracked = self.repo / "README.md"
        original = tracked.read_text(encoding="utf-8")
        outside_alias.hardlink_to(tracked)
        result = subprocess.run(self.command(outside_alias), capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(tracked.read_text(encoding="utf-8"), original)

    def test_configured_clean_filter_is_refused_before_git_status(self):
        marker = self.root / "filter-executed.txt"
        attributes = self.repo / ".gitattributes"
        attributes.write_text("README.md filter=sideeffect\\n", encoding="utf-8")
        subprocess.run(["git","-C",str(self.repo),"add",".gitattributes"],check=True)
        subprocess.run(["git","-C",str(self.repo),"commit","-qm","add filter attribute fixture"],check=True)
        command = "sh -c 'touch " + str(marker) + "; cat'"
        subprocess.run(["git","-C",str(self.repo),"config","--local","filter.sideeffect.clean",command],check=True)
        result = subprocess.run(self.command(self.report),capture_output=True,text=True)
        self.assertEqual(result.returncode,2,result.stderr)
        self.assertIn("filters",result.stderr)
        self.assertFalse(marker.exists())

    def test_linked_worktree_filter_is_refused_before_git_status(self):
        marker = self.root / "linked-worktree-filter-executed.txt"
        attributes = self.repo / ".gitattributes"
        attributes.write_text("README.md filter=sideeffect\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.repo), "add", ".gitattributes"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "commit", "-qm", "add linked-worktree filter attribute"], check=True)

        subprocess.run(["git", "-C", str(self.repo), "config", "--local", "extensions.worktreeConfig", "true"], check=True)
        linked = self.root / "linked-worktree"
        subprocess.run(["git", "-C", str(self.repo), "worktree", "add", "-b", "linked-filter-test", str(linked), "HEAD"], check=True)

        filter_command = "sh -c 'touch " + str(marker) + "; cat'"
        subprocess.run(["git", "-C", str(linked), "config", "--worktree", "filter.sideeffect.clean", filter_command], check=True)
        configured = subprocess.run(
            ["git", "-C", str(linked), "config", "--show-origin", "--show-scope", "--get-regexp", r"^filter\..*\.(clean|process|smudge)$"],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("worktree", configured.stdout)
        (linked / "README.md").touch()

        result = subprocess.run(self.command(self.root / "linked-worktree-report.json", repo=linked), capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("active repository/worktree scopes", result.stderr)
        self.assertFalse(marker.exists(), "linked-worktree clean filter executed during read-only inspection")

    def test_unknown_skill_family_fails_closed(self):
        domain_path = self.repo / "plugins" / "bim-salabim-sysdev" / "references" / "open-horizon-intelligence" / "domain-map.json"
        domain_map = json.loads(domain_path.read_text(encoding="utf-8"))
        domain_map["domains"][0]["skill_families"] = ["NONEXISTENT-SKILL"]
        domain_path.write_text(json.dumps(domain_map),encoding="utf-8")
        subprocess.run(["git","-C",str(self.repo),"add","."],check=True)
        subprocess.run(["git","-C",str(self.repo),"commit","-qm","inject unknown family"],check=True)
        result=subprocess.run(self.command(self.report),capture_output=True,text=True)
        self.assertEqual(result.returncode,2,result.stderr)
        self.assertIn("unknown or unavailable",result.stderr)

    def test_dirty_checkout_fails_closed_and_is_preserved(self):
        marker = self.repo / "untracked.txt"
        marker.write_text("preserve", encoding="utf-8")
        result = subprocess.run(self.command(self.report), capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertTrue(marker.exists())
        self.assertEqual(marker.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main()
