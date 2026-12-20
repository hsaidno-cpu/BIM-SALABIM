# SPDX-License-Identifier: Apache-2.0
"""Executable contract tests for OHPI-SYSDEV plugin integration."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "plugins" / "bim-salabim-sysdev"
OHPI = PACKAGE / "references" / "open-horizon-intelligence"
DOMAINS = {f"OHPI-SD-{i:02d}" for i in range(1, 13)}
SKILLS = {
    "bim-master-orchestrator", "source-intelligence-aut01", "engineering-foundation-aut02",
    "integration-contract-aut03", "requirement-task-intelligence", "software-systems-development",
    "floss-reuse-intelligence", "bounded-engineering-execution",
    "verification-evidence-assurance", "knowledge-reconciliation",
    "autonomous-engineering-decision", "merger-readiness-engineering",
}


class OHPIPluginContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.map = json.loads((OHPI / "domain-map.json").read_text(encoding="utf-8"))
        cls.schema = json.loads((OHPI / "domain-contract.schema.json").read_text(encoding="utf-8"))
        cls.domain_by_id = {d["id"]: d for d in cls.map["domains"]}
        cls.matrix = (OHPI / "acceptance-matrix.md").read_text(encoding="utf-8")

    def test_twelve_unique_domains_have_complete_profiles(self):
        self.assertEqual(set(self.domain_by_id), DOMAINS)
        self.assertEqual(len(self.map["domains"]), 12)
        for d in self.domain_by_id.values():
            for field in ("source_domain","stage","stage_role","scope","skill_families","activation_triggers","outputs","acceptance_criteria","oracle"):
                self.assertTrue(d.get(field), (d["id"],field))

    def test_adopted_three_stage_sequence_is_exact(self):
        s = self.map["sequencing_baseline"]["stages"]
        self.assertEqual([x["id"] for x in s], ["stage_1","stage_2","stage_3"])
        self.assertEqual(set(s[0]["primary_domains"]), {"OHPI-SD-01","OHPI-SD-03","OHPI-SD-04","OHPI-SD-05","OHPI-SD-07"})
        self.assertEqual(set(s[0]["guardrail_domains"]), {"OHPI-SD-02","OHPI-SD-09"})
        self.assertEqual(set(s[1]["primary_domains"]), {"OHPI-SD-06","OHPI-SD-08","OHPI-SD-11"})
        self.assertIn("OHPI-SD-10",s[1]["conditional_domains"])
        self.assertEqual(set(s[2]["primary_domains"]), {"OHPI-SD-12"})

    def test_stage_one_is_read_only(self):
        s = self.map["sequencing_baseline"]["stages"][0]
        forbidden = " ".join(s["prohibited_activities"]).lower()
        for term in ("write","branch","commit","pull request","deploy","permission"):
            self.assertIn(term,forbidden)
        self.assertIn("identical pre/post repository state",s["acceptance_gate"])

    def test_lineage_and_failure_preservation_start_at_stage_one(self):
        self.assertEqual(self.domain_by_id["OHPI-SD-12"]["preservation_from_stage"],"stage_1")
        invariant = " ".join(self.map["sequencing_baseline"]["cross_stage_invariants"]).lower()
        for term in ("unknowns","failures","recovery knowledge"):
            self.assertIn(term,invariant)

    def test_no_second_router_registry_or_skill_inventory(self):
        self.assertEqual(self.map["routing_owner"],"BSO-00")
        self.assertEqual(self.map["domain_selection_policy"]["selector"],"BSO-00")
        self.assertEqual(self.map["capability_registry_owner"],"HSAR")
        self.assertFalse(self.map["active_skill_count_change"])
        self.assertEqual(self.map["canonical_package"]["version"],"0.2.0")
        dirs = {p.name for p in (PACKAGE/"skills").iterdir() if (p/"SKILL.md").is_file()}
        self.assertEqual(dirs,SKILLS)
        self.assertEqual(len(dirs),12)

    def test_domain_mappings_only_use_existing_families(self):
        valid = {"BSO-00","SRC-01","ENG-02","CTR-03","REQ-04","SYSDEV-05","FLO-06","EXE-07","VER-08","SYN-09","AEDC-01","MREP-07"}
        for d in self.map["domains"]:
            self.assertTrue(set(d["skill_families"]).issubset(valid),d["id"])

    def test_four_status_axes_and_three_environments(self):
        self.assertEqual(set(self.map["capability_state_axes"]),{"development_maturity","evidence_confidence","authorization_scope","deployment_state"})
        self.assertEqual(set(self.map["environments"]),{"EXPLORATION","VALIDATION","PRODUCTION"})

    def test_all_eight_oh_phases_map_to_existing_km_ms(self):
        self.assertEqual(len(self.map["roadmap_overlay"]),8)
        for row in self.map["roadmap_overlay"]:
            for identifier in row["roadmap"]:
                self.assertRegex(identifier,r"^(KM|MS)-\d{2}$")

    def test_existing_skills_have_domain_specific_guidance(self):
        needed = {
          "bim-master-orchestrator":["OHPI-SYSDEV domain routing","Stage I","Stage II","Stage III"],
          "source-intelligence-aut01":["SD-04","SD-05","SD-12"],
          "engineering-foundation-aut02":["SD-01","SD-06","SD-08","SD-11"],
          "integration-contract-aut03":["SD-02","SD-03","SD-12"],
          "requirement-task-intelligence":["SD-01","SD-07","SD-10"],
          "software-systems-development":["SD-01","SD-02","SD-12"],
          "floss-reuse-intelligence":["SD-05","SD-10","SD-12"],
          "bounded-engineering-execution":["Stage-I","SD-12","isolated"],
          "verification-evidence-assurance":["SD-02","SD-09","SD-12"],
          "knowledge-reconciliation":["SD-06","SD-12","Stage-I"],
          "autonomous-engineering-decision":["Stage I","Stage II","Stage III"],
        }
        for name,fragments in needed.items():
            text = (PACKAGE/"skills"/name/"SKILL.md").read_text(encoding="utf-8").lower()
            for fragment in fragments:
                self.assertIn(fragment.lower(),text,(name,fragment))

    def test_entrypoints_include_ohpi_sequence(self):
        root = json.loads((PACKAGE/"plugin.json").read_text(encoding="utf-8"))
        codex = json.loads((PACKAGE/".codex-plugin"/"plugin.json").read_text(encoding="utf-8"))
        agent = (PACKAGE/"agents"/"openai.yaml").read_text(encoding="utf-8")
        self.assertTrue(any("ohpi-sysdev" in p.lower() for p in root["extensions"]["com.openai"]["interface"]["defaultPrompt"]))
        self.assertTrue(any("ohpi-sysdev" in p.lower() for p in codex["interface"]["defaultPrompt"]))
        self.assertIn("OHPI-SYSDEV",agent)

    def test_machine_schema_and_t01_to_t28_definitions_are_present(self):
        self.assertEqual(self.map["$schema"],"./domain-contract.schema.json")
        self.assertEqual(self.schema["$schema"],"https://json-schema.org/draft/2020-12/schema")
        ids = set(re.findall(r"(?m)^\| (OHPI-SD-T\d{2}) \|",self.matrix))
        self.assertEqual(ids,{f"OHPI-SD-T{i:02d}" for i in range(1,29)})
        self.assertIn("T01–T28 remain NOT_RUN",self.matrix)


if __name__ == "__main__":
    unittest.main()
