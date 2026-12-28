# SPDX-License-Identifier: Apache-2.0
import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from collective_intelligence.transfer_validator import validate_cross_domain_transfer

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def load_fixture(filename):
    return json.loads((FIXTURES / filename).read_text(encoding="utf-8"))


class CrossDomainTransferValidationTests(unittest.TestCase):
    def setUp(self):
        self.experience = load_fixture("engineering-experience.archi.json")
        self.transfer = load_fixture("cross-domain-transfer.archi-to-sysdev.proposed.json")

    def errors_for(self, transfer=None, experience=None):
        return validate_cross_domain_transfer(
            transfer if transfer is not None else self.transfer,
            experience if experience is not None else self.experience,
        )

    def test_valid_archi_to_sysdev_proposal_passes_without_promoting_state(self):
        self.assertEqual(self.errors_for(), [])
        self.assertEqual(self.transfer["status"], "TRANSFER_PROPOSED")

    def test_same_domain_transfer_is_rejected_even_when_product_names_differ(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["recipient"]["domain"] = "AEC"
        errors = self.errors_for(transfer=candidate)
        self.assertTrue(any("domains must differ" in error for error in errors))

    def test_transfer_source_must_match_experience_identity_and_revision(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["source"]["source_revision"] = "f" * 64
        errors = self.errors_for(transfer=candidate)
        self.assertTrue(any("source_revision does not match" in error for error in errors))

    def test_source_evidence_must_be_checked(self):
        source = copy.deepcopy(self.experience)
        source["evidence"][0]["verification_status"] = "UNVERIFIED"
        errors = self.errors_for(experience=source)
        self.assertTrue(any("requires at least one CHECKED" in error for error in errors))

    def test_recipient_domain_must_be_declared_by_source_pattern(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["recipient"]["domain"] = "ECO"
        errors = self.errors_for(transfer=candidate)
        self.assertTrue(any("not declared" in error for error in errors))

    def test_source_rights_must_allow_testing_before_promotion(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["status"] = "CROSS_DOMAIN_TESTING"
        candidate["test_plan"]["fixture_refs"] = [
            "https://example.invalid/recipient-fixture.json"
        ]
        source = copy.deepcopy(self.experience)
        source["access"]["cross_domain_allowed"] = False
        errors = self.errors_for(transfer=candidate, experience=source)
        self.assertTrue(any("does not permit cross-domain transfer" in error for error in errors))

    def test_testing_requires_recipient_owner_and_fixture(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["status"] = "CROSS_DOMAIN_TESTING"
        candidate["recipient"].pop("owner_ref")
        candidate["test_plan"]["fixture_refs"] = []
        errors = self.errors_for(transfer=candidate)
        self.assertTrue(any("recipient.owner_ref is required" in error for error in errors))
        self.assertTrue(any("requires at least one fixture_ref" in error for error in errors))

    def test_verified_transfer_requires_checked_test_report(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["status"] = "CROSS_DOMAIN_VERIFIED"
        candidate["test_plan"]["fixture_refs"] = [
            "https://example.invalid/sysdev-recipient-fixture.json"
        ]
        candidate["validation"].update({
            "result": "PASS",
            "reviewer": "independent-reviewer-ref",
            "verified_at": "2026-12-28T15:00:00+08:00",
            "evidence": [{
                "evidence_id": "CI-COMMIT-ONLY",
                "kind": "commit",
                "locator": "https://github.com/hsaidno-cpu/BIM-SALABIM/commit/5f01e06ae4035eb7ae2d1dd61a28c59c397d4d0e23d2f8a1ad3bca21d4dd7a75",
                "digest": {"algorithm":"sha256","value":"b" * 64},
                "verification_status": "CHECKED"
            }]
        })
        errors = self.errors_for(transfer=candidate)
        self.assertTrue(any("requires CHECKED or INDEPENDENTLY_VERIFIED test-report" in error for error in errors))

    def test_verified_transfer_passes_with_recipient_test_evidence(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["status"] = "CROSS_DOMAIN_VERIFIED"
        candidate["test_plan"]["fixture_refs"] = [
            "https://example.invalid/sysdev-recipient-fixture.json"
        ]
        candidate["validation"].update({
            "result": "PASS",
            "reviewer": "independent-reviewer-ref",
            "verified_at": "2026-12-28T15:00:00+08:00",
            "evidence": [{
                "evidence_id": "SYSDEV-TEST-REPORT",
                "kind": "test-report",
                "locator": "https://example.invalid/sysdev-test-report.json",
                "digest": {"algorithm":"sha256","value":"c" * 64},
                "verification_status": "CHECKED"
            }]
        })
        self.assertEqual(self.errors_for(transfer=candidate), [])

    def test_shared_standard_requires_independent_review_and_decision_owner(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["status"] = "SHARED_STANDARD"
        candidate["test_plan"]["fixture_refs"] = [
            "https://example.invalid/recipient-fixture.json"
        ]
        candidate["validation"].update({
            "result": "PASS",
            "reviewer": "independent-reviewer-ref",
            "verified_at": "2026-12-28T15:00:00+08:00",
            "evidence": [{
                "evidence_id": "SYSDEV-TEST-REPORT",
                "kind": "test-report",
                "locator": "https://example.invalid/sysdev-test-report.json",
                "digest": {"algorithm":"sha256","value":"d" * 64},
                "verification_status": "CHECKED"
            }]
        })
        errors = self.errors_for(transfer=candidate)
        self.assertTrue(any("INDEPENDENTLY_VERIFIED review evidence" in error for error in errors))
        self.assertTrue(any("decision rationale" in error for error in errors))
        self.assertTrue(any("decision owner" in error for error in errors))

    def test_shared_standard_passes_only_with_independent_review_and_decision_owner(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["status"] = "SHARED_STANDARD"
        candidate["test_plan"]["fixture_refs"] = [
            "https://example.invalid/recipient-fixture.json"
        ]
        candidate["validation"].update({
            "result": "PASS",
            "reviewer": "independent-reviewer-ref",
            "verified_at": "2026-12-28T15:00:00+08:00",
            "evidence": [
                {
                    "evidence_id": "SYSDEV-TEST-REPORT",
                    "kind": "test-report",
                    "locator": "https://example.invalid/sysdev-test-report.json",
                    "digest": {"algorithm":"sha256","value":"e" * 64},
                    "verification_status": "CHECKED"
                },
                {
                    "evidence_id": "INDEPENDENT-REVIEW",
                    "kind": "review",
                    "locator": "https://example.invalid/independent-review.json",
                    "digest": {"algorithm":"sha256","value":"f" * 64},
                    "verification_status": "INDEPENDENTLY_VERIFIED"
                }
            ]
        })
        candidate["decision"] = {
            "rationale": "Recipient-domain owner approved promotion after independent review.",
            "decision_owner_ref": "recipient-domain-acceptance-authority"
        }
        self.assertEqual(self.errors_for(transfer=candidate), [])

    def test_conditional_transfer_requires_explicit_conditions(self):
        candidate = copy.deepcopy(self.transfer)
        candidate["status"] = "TRANSFER_CONDITIONAL"
        candidate["test_plan"]["fixture_refs"] = [
            "https://example.invalid/recipient-fixture.json"
        ]
        errors = self.errors_for(transfer=candidate)
        self.assertTrue(any("explicit condition" in error for error in errors))

    def test_cli_emits_machine_readable_pass_report(self):
        command = [
            sys.executable,
            str(ROOT / "tools" / "collective_intelligence" / "transfer_validator.py"),
            "--transfer",
            str(FIXTURES / "cross-domain-transfer.archi-to-sysdev.proposed.json"),
            "--experience",
            str(FIXTURES / "engineering-experience.archi.json"),
        ]
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = json.loads(result.stdout)
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["status_observed"], "TRANSFER_PROPOSED")


if __name__ == "__main__":
    unittest.main()
