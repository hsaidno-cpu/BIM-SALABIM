# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "tools" / "sysdev"
sys.path.insert(0, str(TOOLS))

from repository_context_compiler import (  # noqa: E402
    ContextCompilationError,
    compile_repository_context,
)
from workpackage_compiler import (  # noqa: E402
    WorkpackageCompilationError,
    compile_workpackage,
)


def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=check,
    )


class ContextWorkpackageCompilerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.make_repository(self.root / "repo", object_format=None)
        self.commit_sha = git(self.repo, "rev-parse", "HEAD").stdout.strip()
        self.object_format = git(self.repo, "rev-parse", "--show-object-format").stdout.strip()

    def tearDown(self):
        self.temp.cleanup()

    def make_repository(self, repo: Path, object_format: str | None) -> Path:
        repo.mkdir(parents=True)
        init = ["git", "init", "-q", "-b", "main"]
        if object_format:
            init.extend(["--object-format", object_format])
        init.append(str(repo))
        result = subprocess.run(init, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if result.returncode != 0:
            raise RuntimeError(result.stderr)
        git(repo, "config", "user.name", "SYSDEV Fixture")
        git(repo, "config", "user.email", "sysdev-fixture@example.invalid")
        git(repo, "remote", "add", "origin", "https://github.com/acme/sysdev-fixture.git")
        (repo / "README.md").write_text("# Fixture repository\n", encoding="utf-8")
        (repo / "requirements.txt").write_text("jsonschema>=4.20\n", encoding="utf-8")
        (repo / "src").mkdir()
        (repo / "src" / "core.py").write_text("VALUE = 42\n", encoding="utf-8")
        (repo / "tests").mkdir()
        (repo / "tests" / "test_core.py").write_text("def test_value():\n    assert 42 == 42\n", encoding="utf-8")
        (repo / "src" / "link-to-core").symlink_to("core.py")
        git(repo, "add", ".")
        git(repo, "commit", "-m", "fixture baseline")
        return repo

    def compile_context(self, repo: Path | None = None, **kwargs):
        target = repo or self.repo
        commit = git(target, "rev-parse", "HEAD").stdout.strip()
        return compile_repository_context(
            target,
            commit,
            expected_repository="acme/sysdev-fixture",
            authority_class="CANONICAL",
            data_classification="PUBLIC",
            rights_status="UNKNOWN",
            **kwargs,
        )

    def make_spec(self, context: dict) -> dict:
        source = context["source_record"]
        commit_sha = context["repository_context"]["commit_sha"]
        intent = {
            "contract_version": "0.2.0",
            "intent_id": "INT-SYSDEV-CONTEXT-001",
            "task_mode": "READ_ONLY",
            "stage_id": "stage_1",
            "objective": "Compile exact-source repository context without mutation.",
            "originating_instruction": {
                "originator": "GOV-01_USER_INSTRUCTION",
                "received_at": "2026-12-30T10:00:00Z",
                "instruction_digest": "sha256:" + "1" * 64,
            },
            "target_domains": ["OHPI-SD-04", "OHPI-SD-05"],
            "scope": {
                "included": ["repository source inventory"],
                "excluded": ["repository writes", "external provider calls"],
            },
            "constraints": ["No source mutation", "No external provider calls"],
            "assumptions": [],
            "unknowns": ["Host invocation is not verified"],
            "expected_outcomes": ["Source manifest", "Dependency inventory"],
            "source_refs": [source["source_id"]],
            "acceptance_criteria": [
                {
                    "criterion_id": "AC-INT-01",
                    "statement": "The report is bound to the exact repository commit and tree.",
                    "oracle": "source_revision_exact",
                }
            ],
            "stop_conditions": ["Missing exact commit", "Incomplete source tree"],
            "created_at": "2026-12-30T10:00:00Z",
            "data_classification": "PUBLIC",
            "risk_class": "LOW",
        }
        requirement = {
            "contract_version": "0.1.0",
            "requirement_id": "REQ-SYSDEV-CTX-001",
            "statement": "Every repository entry must retain its exact Git object identity and content digest.",
            "requirement_class": "CONSTRAINT",
            "priority": "P1",
            "domain_ids": ["OHPI-SD-04"],
            "source_ids": [source["source_id"]],
            "owner_role": "SYSDEV",
            "rationale": "Source identity and provenance are prerequisites for reliable engineering analysis.",
            "dependencies": [],
            "invalidation_triggers": ["Source commit changes", "Git object format mismatch"],
            "acceptance_criteria": [
                {
                    "criterion_id": "AC-REQ-01",
                    "statement": "Every blob entry contains path, mode, blob ID, byte length and SHA-256 digest.",
                }
            ],
            "oracle": "manifest_completeness_and_digest",
            "verification_method": "Exact Git tree and object read-back plus deterministic digest comparison.",
            "fixture_refs": ["tests/sysdev/fixtures/context-compiler"],
            "lifecycle_state": "MAPPED",
        }
        work_package = {
            "contract_version": "0.1.0",
            "work_package_id": "WP-SYS-CONTEXT-001",
            "intent_id": intent["intent_id"],
            "objective": "Compile a deterministic repository context for read-only engineering analysis.",
            "stage_id": "stage_1",
            "requirement_ids": [requirement["requirement_id"]],
            "domain_ids": ["OHPI-SD-04", "OHPI-SD-05"],
            "skill_families": ["SRC-01", "ENG-02", "REQ-04"],
            "target": {
                "system": "BIM-SALABIM SYSDEV",
                "repository": source["canonical_locator"],
                "ref": commit_sha,
                "base_sha": commit_sha,
            },
            "scope": {
                "included": ["repository source inventory"],
                "excluded": ["repository writes", "external provider calls"],
                "scope_digest": "sha256:" + "0" * 64,
            },
            "dependencies": [],
            "environment": "EXPLORATION",
            "permission_profile": "READ_ONLY",
            "risk_class": "LOW",
            "deliverables": ["Exact-source manifest", "Dependency inventory", "Context digest"],
            "acceptance_criteria": [
                "Compiler does not mutate the inspected repository.",
            ],
            "stop_conditions": ["Missing exact commit"],
            "recovery_plan": {
                "on_failure": "Preserve the original checkout and all failure evidence.",
                "retry": "Retry only after the source or fixture defect is understood.",
            },
            "evidence_plan": ["Exact commit/tree", "Path/blob manifest", "SHA-256 digests", "Before/after state"],
            "authorization_reference_id": None,
            "status": "DRAFT",
        }
        return {
            "intent": intent,
            "repository_context": context,
            "source_records": [],
            "requirements": [requirement],
            "work_package": work_package,
        }

    def test_context_compiler_records_complete_exact_tree_and_digests(self):
        report = self.compile_context()
        context = report["repository_context"]
        self.assertEqual(context["commit_sha"], self.commit_sha)
        self.assertEqual(context["git_object_format"], self.object_format)
        self.assertEqual(context["entry_count"], 5)
        self.assertEqual(context["gitlink_count"], 0)
        self.assertTrue(context["manifest_digest"].startswith("sha256:"))
        paths = {row["path"] for row in context["files"]}
        self.assertEqual(
            paths,
            {"README.md", "requirements.txt", "src/core.py", "src/link-to-core", "tests/test_core.py"},
        )
        link = next(row for row in context["files"] if row["path"] == "src/link-to-core")
        self.assertEqual(link["mode"], "120000")
        self.assertEqual(link["read_state"], "READABLE")
        self.assertTrue(all(row["content_digest"].startswith("sha256:") for row in context["files"]))
        self.assertEqual(report["source_record"]["pagination_state"], "COMPLETE")
        self.assertEqual(report["source_record"]["access_state"], "READABLE")
        self.assertEqual(report["analysis_boundary"]["repository_mutation"], False)
        self.assertEqual(report["analysis_boundary"]["host_invocation"], "NOT_VERIFIED")
        source_schema = json.loads(
            (ROOT / "tools/sysdev/contracts/source.schema.json").read_text(encoding="utf-8")
        )
        errors = list(
            Draft202012Validator(source_schema, format_checker=FormatChecker()).iter_errors(
                report["source_record"]
            )
        )
        self.assertEqual([], errors, "; ".join(error.message for error in errors))

    def test_context_compiler_is_deterministic_for_same_commit(self):
        first = self.compile_context()
        second = self.compile_context()
        self.assertEqual(
            first["repository_context"]["manifest_digest"],
            second["repository_context"]["manifest_digest"],
        )
        self.assertEqual(
            first["repository_context"]["files"],
            second["repository_context"]["files"],
        )

    def test_context_compiler_rejects_wrong_expected_repository(self):
        with self.assertRaisesRegex(ContextCompilationError, "does not match expected"):
            compile_repository_context(
                self.repo,
                self.commit_sha,
                expected_repository="someone/else",
            )

    def test_context_compiler_rejects_moving_or_nonexact_revision(self):
        with self.assertRaises(ContextCompilationError):
            compile_repository_context(
                self.repo,
                "main",
                expected_repository="acme/sysdev-fixture",
            )

    def test_context_compiler_rejects_dirty_checkout(self):
        (self.repo / "untracked.txt").write_text("dirty\n", encoding="utf-8")
        with self.assertRaisesRegex(ContextCompilationError, "dirty or untracked"):
            self.compile_context()

    def test_context_compiler_enforces_total_blob_byte_limit(self):
        with self.assertRaisesRegex(ContextCompilationError, "exceed configured limit"):
            self.compile_context(max_total_bytes=1)

    def test_context_compiler_supports_sha256_git_object_format(self):
        sha256_repo = self.root / "repo-sha256"
        result = subprocess.run(
            ["git", "init", "-q", "-b", "main", "--object-format=sha256", str(sha256_repo)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if result.returncode != 0:
            self.skipTest("installed Git does not support SHA-256 object format")
        git(sha256_repo, "config", "user.name", "SYSDEV Fixture")
        git(sha256_repo, "config", "user.email", "sysdev-fixture@example.invalid")
        git(sha256_repo, "remote", "add", "origin", "https://github.com/acme/sha256-fixture.git")
        (sha256_repo / "README.md").write_text("sha256 object format\n", encoding="utf-8")
        git(sha256_repo, "add", ".")
        git(sha256_repo, "commit", "-m", "sha256 fixture")
        commit = git(sha256_repo, "rev-parse", "HEAD").stdout.strip()
        report = compile_repository_context(
            sha256_repo,
            commit,
            expected_repository="acme/sha256-fixture",
        )
        self.assertEqual(report["repository_context"]["git_object_format"], "sha256")
        self.assertEqual(len(report["repository_context"]["commit_sha"]), 64)

    def test_workpackage_compiler_uses_existing_typed_contracts(self):
        context = self.compile_context()
        spec = self.make_spec(context)
        report = compile_workpackage(spec)
        self.assertEqual(report["proposal_state"], "PROPOSED")
        self.assertEqual(report["work_package"]["status"], "DRAFT")
        self.assertTrue(report["work_package"]["scope"]["scope_digest"].startswith("sha256:"))
        self.assertIn(
            "The report is bound to the exact repository commit and tree.",
            report["work_package"]["acceptance_criteria"],
        )
        self.assertIn(
            "Every blob entry contains path, mode, blob ID, byte length and SHA-256 digest.",
            report["work_package"]["acceptance_criteria"],
        )
        self.assertFalse(report["hso_action_boundary"]["canonical_action_created"])
        self.assertIsNone(report["hso_action_boundary"]["canonical_action_id"])
        self.assertFalse(report["hso_action_boundary"]["execution_authorized"])
        self.assertFalse(report["hso_action_boundary"]["dispatch_permitted"])
        schema = json.loads(
            (ROOT / "tools/sysdev/contracts/work-package.schema.json").read_text(encoding="utf-8")
        )
        errors = list(
            Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(
                report["work_package"]
            )
        )
        self.assertEqual([], errors, "; ".join(error.message for error in errors))

    def test_workpackage_compiler_proposal_digest_is_deterministic(self):
        spec = self.make_spec(self.compile_context())
        first = compile_workpackage(spec)
        second = compile_workpackage(spec)
        self.assertEqual(first["proposal_digest"], second["proposal_digest"])

    def test_workpackage_compiler_rejects_unknown_source_reference(self):
        spec = self.make_spec(self.compile_context())
        spec["requirements"][0]["source_ids"] = ["SRC-NOT-REGISTERED"]
        with self.assertRaisesRegex(WorkpackageCompilationError, "unknown source IDs"):
            compile_workpackage(spec)

    def test_workpackage_compiler_rejects_target_sha_mismatch(self):
        spec = self.make_spec(self.compile_context())
        spec["work_package"]["target"]["base_sha"] = "a" * len(self.commit_sha)
        with self.assertRaisesRegex(WorkpackageCompilationError, "exact inspected commit"):
            compile_workpackage(spec)

    def test_workpackage_compiler_rejects_scope_widening(self):
        spec = self.make_spec(self.compile_context())
        spec["work_package"]["scope"]["included"].append("unapproved repository writes")
        with self.assertRaisesRegex(WorkpackageCompilationError, "subset of the intent"):
            compile_workpackage(spec)

    def test_workpackage_compiler_rejects_non_read_only_stage_one(self):
        spec = self.make_spec(self.compile_context())
        spec["intent"]["task_mode"] = "BOUNDED_EXECUTION"
        with self.assertRaisesRegex(WorkpackageCompilationError, "only admits READ_ONLY"):
            compile_workpackage(spec)

    def test_workpackage_compiler_rejects_incomplete_source(self):
        spec = self.make_spec(self.compile_context())
        spec["repository_context"]["source_record"]["pagination_state"] = "INCOMPLETE"
        with self.assertRaisesRegex(WorkpackageCompilationError, "not complete"):
            compile_workpackage(spec)

    def test_workpackage_compiler_rejects_verified_requirement_self_claim(self):
        spec = self.make_spec(self.compile_context())
        spec["requirements"][0]["lifecycle_state"] = "VERIFIED"
        with self.assertRaisesRegex(WorkpackageCompilationError, "cannot assert requirements"):
            compile_workpackage(spec)


if __name__ == "__main__":
    unittest.main()
