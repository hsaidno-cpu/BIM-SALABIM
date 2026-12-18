# SPDX-License-Identifier: Apache-2.0
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator

SCHEMAS = Path(__file__).resolve().parents[2] / "docs" / "contracts" / "project-planning"

class SchemaTests(unittest.TestCase):
    def test_all_contracts_are_valid_draft_2020_12_schemas(self):
        for path in sorted(SCHEMAS.glob("*.schema.json")):
            with self.subTest(path=path.name):
                Draft202012Validator.check_schema(json.loads(path.read_text(encoding="utf-8")))

if __name__ == "__main__":
    unittest.main()
