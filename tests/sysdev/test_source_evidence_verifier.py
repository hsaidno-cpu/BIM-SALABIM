# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import copy
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
import sys
sys.path.insert(0, str(ROOT / "tools" / "sysdev"))
from verify_architecture_evidence import verify_architecture_evidence


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
        text=True,
    )
    return result.stdout.strip()


def make_repository(root: Path) -> tuple[str, str, int]:
    repo = root / "repo"
    repo.mkdir()
    git(repo, "init", "--quiet", "--object-format=sha256")
    git(repo, "remote", "add", "origin", "https://github.com/acme/architecture-demo.git")
    git(repo, "config", "user.name", "Evidence Test")
    git(repo, "config", "user.email", "evidence-test@example.invalid")
    source = repo / "docs" / "architecture" / "model.md"
    source.parent.mkdir(parents=True)
    payload = b"# Native model\nExact source content.\n"
    source.write_bytes(payload)
    git(repo, "add", "docs/architecture/model.md")
    git(repo, "commit", "-m", "fixture source")
    revision = git(repo, "rev-parse", "HEAD")
    blob = git(repo, "rev-parse", f"{revision}:docs/architecture/model.md")
    return revision, blob, len(payload)


def make_model(revision: str, blob: str, size: int) -> dict:
    evidence = {
        "evidence_id": "ARCHI-SOURCE-001",
        "evidence_kind": "ARCHITECTURE",
        "locator": (
            "https://github.com/acme/architecture-demo/blob/"
            f"{revision}/docs/architecture/model.md"
        ),
        "source_revision": revision,
        "git_blob_sha": blob,
        "byte_length": size,
    }
    return {
        "schema_version": "0.1.0",
        "model_id": "REPO-ARCHI-TEST",
        "source_kind": "REPOSITORY_SNAPSHOT",
        "source_revision": revision,
        "product_ref": "Architecture demo",
        "nodes": [{
            "node_id": "native-model",
            "product_ref": "Architecture demo",
            "domain": "AEC",
            "node_type": "DATA_MODEL",
            "owner_ref": "AEC-owner",
            "capabilities": ["native-model-contract"],
            "canonical_capabilities": ["native-model-contract"],
            "evidence_refs": [evidence],
        }],
        "edges": [],
        "acceptance_oracles": [{
            "domain": "AEC",
            "oracle_ref": "AEC acceptance oracle",
            "evidence_ref": evidence,
        }],
        "assessment": {"changed_node_ids": [], "max_impact_depth": 2},
    }


class SourceEvidenceVerifierTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.revision, self.blob, self.size = make_repository(self.root)
        self.repo = self.root / "repo"
        self.model = make_model(self.revision, self.blob, self.size)

    def verify(self, model=None, repository="acme/architecture-demo"):
        return verify_architecture_evidence(
            model if model is not None else self.model,
            self.repo,
            repository,
        )

    def test_exact_git_blob_and_size_are_verified(self):
        report = self.verify()
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["source_evidence_count"], 1)
        self.assertEqual(report["verified_source_count"], 1)
        self.assertEqual(report["git_object_format"], "sha256")
        self.assertFalse(report["state_changed"])

    def test_git_blob_digest_mismatch_fails_closed(self):
        candidate = copy.deepcopy(self.model)
        candidate["nodes"][0]["evidence_refs"][0]["git_blob_sha"] = "f" * 64
        candidate["acceptance_oracles"][0]["evidence_ref"]["git_blob_sha"] = "f" * 64
        report = self.verify(candidate)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("Git blob SHA", " ".join(report["errors"]))

    def test_byte_length_mismatch_fails_closed(self):
        candidate = copy.deepcopy(self.model)
        for evidence in (
            candidate["nodes"][0]["evidence_refs"][0],
            candidate["acceptance_oracles"][0]["evidence_ref"],
        ):
            evidence["byte_length"] += 1
        report = self.verify(candidate)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("byte_length", " ".join(report["errors"]))

    def test_evidence_commit_must_match_model_commit(self):
        candidate = copy.deepcopy(self.model)
        candidate["nodes"][0]["evidence_refs"][0]["source_revision"] = "a" * 64
        candidate["acceptance_oracles"][0]["evidence_ref"]["source_revision"] = "a" * 64
        report = self.verify(candidate)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("source_revision", " ".join(report["errors"]))

    def test_wrong_origin_repository_fails_closed(self):
        report = self.verify(repository="other/repository")
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("origin repository", " ".join(report["errors"]))

    def test_locator_path_escape_is_rejected(self):
        candidate = copy.deepcopy(self.model)
        for evidence in (
            candidate["nodes"][0]["evidence_refs"][0],
            candidate["acceptance_oracles"][0]["evidence_ref"],
        ):
            evidence["locator"] = (
                "https://github.com/acme/architecture-demo/blob/"
                f"{self.revision}/../outside.md"
            )
        report = self.verify(candidate)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("safe repository-relative path", " ".join(report["errors"]))

    def test_synthetic_fixture_cannot_be_source_verified(self):
        candidate = copy.deepcopy(self.model)
        candidate["source_kind"] = "SYNTHETIC"
        report = self.verify(candidate)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("REPOSITORY_SNAPSHOT", " ".join(report["errors"]))

    def test_source_verification_does_not_mutate_the_model(self):
        before = copy.deepcopy(self.model)
        self.verify()
        self.assertEqual(self.model, before)


if __name__ == "__main__":
    unittest.main()
