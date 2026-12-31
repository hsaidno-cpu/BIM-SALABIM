# SPDX-License-Identifier: Apache-2.0
"""Integration test against the existing SYSDEV exact-source compiler.

This test intentionally imports the canonical parent implementation rather
than a MAR-owned Git scanner. It is skipped only in the standalone local
harness where the base repository is not materialized.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYSDEV_TOOLS = ROOT / "tools" / "sysdev"
if str(SYSDEV_TOOLS) not in sys.path:
    sys.path.insert(0, str(SYSDEV_TOOLS))

try:
    import repository_context_compiler as canonical_compiler
    import readonly_vertical_slice as readonly_runner
except ImportError:  # the standalone patch-validation harness has only MAR files
    canonical_compiler = None
    readonly_runner = None

try:
    import mar.forensics as forensics
except ImportError:
    forensics = None


@unittest.skipUnless(canonical_compiler and readonly_runner and forensics,
                     "requires the canonical SYSDEV repository_context_compiler and read-only runner")
class ExistingCompilerIntegrationTests(unittest.TestCase):
    def setUp(self):
        forensics.compile_repository_context = canonical_compiler.compile_repository_context
        forensics.ContextCompilationError = canonical_compiler.ContextCompilationError
        forensics.readonly_state_snapshot = readonly_runner.snapshot
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name) / "fixture"
        self.repo.mkdir()
        subprocess.run(["git", "init", "--quiet", str(self.repo)], check=True)
        subprocess.run(["git", "-C", str(self.repo), "config", "user.name", "MAR Fixture"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "config", "user.email", "mar-fixture@example.invalid"], check=True)
        (self.repo / "README.md").write_text("# Exact SHA fixture\n", encoding="utf-8")
        (self.repo / "src").mkdir()
        (self.repo / "src" / "sample.py").write_text("VALUE = 42\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.repo), "add", "."], check=True)
        subprocess.run(["git", "-C", str(self.repo), "commit", "--quiet", "-m", "fixture baseline"], check=True)
        self.head = subprocess.check_output(["git", "-C", str(self.repo), "rev-parse", "HEAD"], text=True).strip()

    def test_mar_reuses_sysdev_compiler_and_proves_no_repository_or_git_metadata_change(self):
        refs_before = subprocess.check_output(["git", "-C", str(self.repo), "for-each-ref", "--format=%(refname) %(objectname)"], text=True)
        result = forensics.inspect_repository(self.repo, self.head, authority_class="SNAPSHOT",
                                              data_classification="PUBLIC", rights_status="UNKNOWN")
        refs_after = subprocess.check_output(["git", "-C", str(self.repo), "for-each-ref", "--format=%(refname) %(objectname)"], text=True)
        self.assertEqual(result["source"]["commit_sha"], self.head)
        self.assertEqual(result["source"]["git_object_format"], "sha1")
        self.assertEqual(result["source"]["enumeration_state"], "COMPLETE")
        self.assertTrue(result["execution"]["repository_unchanged"])
        self.assertFalse(result["execution"]["external_side_effects"])
        self.assertEqual(refs_before, refs_after)
        self.assertEqual({row["path"] for row in result["source"]["files"]}, {"README.md", "src/sample.py"})
