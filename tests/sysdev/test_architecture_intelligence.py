# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "sysdev"))
from architecture_intelligence import analyze_architecture  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def load_fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class ArchitectureIntelligenceTests(unittest.TestCase):
    def test_archi_aec_topology_passes_and_traces_revision_impact(self):
        model = load_fixture("archi-architecture.synthetic.json")
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["source_revision"], model["source_revision"])
        self.assertEqual(report["impact_analysis"]["affected_node_ids"],
                         ["exchange-adapter", "geometry-kernel", "model-validation"])
        self.assertFalse(report["state_changed"])

    def test_sysdev_swe_topology_passes_same_contract(self):
        report = analyze_architecture(load_fixture("sysdev-architecture.synthetic.json"))
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["complexity_vector"]["domain_count"], 1)

    def test_complexity_is_a_vector_not_an_unvalidated_composite_score(self):
        report = analyze_architecture(load_fixture("archi-architecture.synthetic.json"))
        self.assertIn("complexity_vector", report)
        self.assertNotIn("complexity_score", report)
        self.assertNotIn("overall_score", report)
        self.assertIn("No composite complexity score", report["claim_boundary"])

    def test_duplicate_canonical_capability_owners_block(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["nodes"][1]["capabilities"].append("spatial-intent")
        model["nodes"][1]["canonical_capabilities"].append("spatial-intent")
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("MULTIPLE_CANONICAL_CAPABILITY_OWNERS",
                      [item["code"] for item in report["findings"]])

    def test_canonical_capability_must_be_provided(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["nodes"][0]["canonical_capabilities"].append("unprovided-capability")
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("CANONICAL_CAPABILITY_NOT_PROVIDED",
                      [item["code"] for item in report["findings"]])

    def test_dangling_relationship_is_a_blocker(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["edges"][0]["target_node_id"] = "missing-node"
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("UNRESOLVED_EDGE_ENDPOINT",
                      [item["code"] for item in report["findings"]])

    def test_every_domain_requires_its_own_acceptance_oracle(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["acceptance_oracles"][0]["domain"] = "SWE"
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("DOMAIN_ACCEPTANCE_ORACLE_MISSING",
                      [item["code"] for item in report["findings"]])

    def test_cross_domain_relationship_requires_external_contract_boundary(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["nodes"].append({
            "node_id":"sysdev-transfer-adapter",
            "product_ref":"BIM-SALABIM SYSDEV",
            "domain":"SWE",
            "node_type":"INTERFACE",
            "owner_ref":"SYSDEV-interoperability-owner",
            "capabilities":["cross-domain-transfer"],
            "canonical_capabilities":["cross-domain-transfer"],
            "evidence_refs":["fixture://sysdev/transfer-adapter"]
        })
        model["acceptance_oracles"].append({
            "domain":"SWE",
            "oracle_ref":"fixture://sysdev/swe-oracle",
            "evidence_ref":"fixture://sysdev/swe-contract"
        })
        model["edges"].append({
            "edge_id":"CROSS-DOMAIN-EDGE",
            "source_node_id":"sysdev-transfer-adapter",
            "target_node_id":"bim-semantic-model",
            "relation":"DEPENDS_ON",
            "boundary":"INTERNAL"
        })
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("CROSS_DOMAIN_BOUNDARY_NOT_EXTERNAL",
                      [item["code"] for item in report["findings"]])

    def test_cross_domain_external_contract_is_accepted_as_a_boundary(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["nodes"].append({
            "node_id":"sysdev-transfer-adapter",
            "product_ref":"BIM-SALABIM SYSDEV",
            "domain":"SWE",
            "node_type":"INTERFACE",
            "owner_ref":"SYSDEV-interoperability-owner",
            "capabilities":["cross-domain-transfer"],
            "canonical_capabilities":["cross-domain-transfer"],
            "evidence_refs":["fixture://sysdev/transfer-adapter"]
        })
        model["acceptance_oracles"].append({
            "domain":"SWE",
            "oracle_ref":"fixture://sysdev/swe-oracle",
            "evidence_ref":"fixture://sysdev/swe-contract"
        })
        model["edges"].append({
            "edge_id":"CROSS-DOMAIN-EDGE",
            "source_node_id":"sysdev-transfer-adapter",
            "target_node_id":"bim-semantic-model",
            "relation":"DEPENDS_ON",
            "boundary":"EXTERNAL",
            "contract_ref":"fixture://cross-synch/contract-v0.1"
        })
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["complexity_vector"]["cross_domain_edge_count"], 1)

    def test_external_edge_without_contract_is_rejected_by_schema(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["edges"][0]["boundary"] = "EXTERNAL"
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertTrue(any("contract_ref" in error for error in report["schema_errors"]))

    def test_dependency_cycle_requires_review_and_excludes_acyclic_dependants(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["nodes"].append({
            "node_id":"site-context",
            "product_ref":"BIM-SALABIM Archi",
            "domain":"AEC",
            "node_type":"DATA_MODEL",
            "owner_ref":"ARCHI-domain-owner",
            "capabilities":["site-context"],
            "canonical_capabilities":["site-context"],
            "evidence_refs":["fixture://archi/site-context"]
        })
        model["edges"].extend([
            {
                "edge_id":"AEC-CYCLE-001",
                "source_node_id":"design-intent",
                "target_node_id":"exchange-adapter",
                "relation":"DEPENDS_ON",
                "boundary":"INTERNAL"
            },
            {
                "edge_id":"AEC-DEPENDANT-OF-CYCLE",
                "source_node_id":"design-intent",
                "target_node_id":"site-context",
                "relation":"DEPENDS_ON",
                "boundary":"INTERNAL"
            }
        ])
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "REVIEW")
        self.assertIn("DEPENDENCY_CYCLE", [item["code"] for item in report["findings"]])
        self.assertEqual(report["complexity_vector"]["dependency_cycle_node_count"], 3)

    def test_recursive_impact_is_bounded_by_depth_budget(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["assessment"]["max_impact_depth"] = 1
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "REVIEW")
        self.assertTrue(report["impact_analysis"]["truncated"])
        self.assertIn("IMPACT_TRAVERSAL_TRUNCATED",
                      [item["code"] for item in report["findings"]])

    def test_unknown_changed_node_blocks_impact_claim(self):
        model = load_fixture("archi-architecture.synthetic.json")
        model["assessment"]["changed_node_ids"] = ["not-in-model"]
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "BLOCKED")
        self.assertIn("UNKNOWN_CHANGED_NODE", [item["code"] for item in report["findings"]])

    def test_assessor_does_not_mutate_input(self):
        model = load_fixture("sysdev-architecture.synthetic.json")
        before = copy.deepcopy(model)
        analyze_architecture(model)
        self.assertEqual(model, before)


if __name__ == "__main__":
    unittest.main()


    def test_archi_repository_snapshot_passes_at_pinned_revision(self):
        model = load_fixture("archi-repository-snapshot.json")
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["source_kind"], "REPOSITORY_SNAPSHOT")
        self.assertEqual(report["source_revision"],
                         "417e0e26e9f35daabf9c9b7b9e8356099904aa4d1e3f3e0f86e396dad321621e")
        self.assertFalse(report["state_changed"])

    def test_sysdev_repository_snapshot_passes_at_pinned_revision(self):
        model = load_fixture("sysdev-repository-snapshot.json")
        report = analyze_architecture(model)
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["source_kind"], "REPOSITORY_SNAPSHOT")
        self.assertEqual(report["source_revision"],
                         "417e0e26e9f35daabf9c9b7b9e8356099904aa4d1e3f3e0f86e396dad321621e")
        self.assertFalse(report["state_changed"])


    def test_sysdev_repository_snapshot_includes_new_executable_evidence_capabilities(self):
        model = load_fixture("sysdev-repository-snapshot.json")
        node_ids = {node["node_id"] for node in model["nodes"]}
        self.assertTrue({
            "architecture-intelligence-assessor",
            "source-evidence-verifier",
            "ci-validation-receipt-builder",
            "architecture-lifecycle-record",
        }.issubset(node_ids))
        self.assertEqual(model["source_revision"],
                         "417e0e26e9f35daabf9c9b7b9e8356099904aa4d1e3f3e0f86e396dad321621e")
        self.assertEqual(len(model["nodes"]), 10)
        self.assertEqual(len(model["edges"]), 10)
