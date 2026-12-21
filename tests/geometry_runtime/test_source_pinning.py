# SPDX-License-Identifier: Apache-2.0
"""Focused tests for immutable provider source identity."""
import unittest

from bsa_umma import resolve
from test_registry_resolver import build_registry, make_provider, make_request


class ImmutableSourcePinTests(unittest.TestCase):
    def test_mutable_tag_is_not_an_immutable_source_revision(self):
        provider = make_provider()
        provider["source"]["revision"] = "latest"
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("SOURCE_REVISION_NOT_IMMUTABLE_COMMIT", result.decisions[0].reasons)

    def test_source_digest_must_be_complete_sha256(self):
        provider = make_provider()
        provider["source"]["digest"] = "sha256:abc123"
        result = resolve(build_registry(providers=[provider]), make_request())
        self.assertIn("SOURCE_DIGEST_NOT_SHA256", result.decisions[0].reasons)


if __name__ == "__main__":
    unittest.main()
