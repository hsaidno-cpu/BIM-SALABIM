# SPDX-License-Identifier: Apache-2.0
import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "docs" / "contracts" / "bim-domain" / "bim-project-model.schema.json"
FIXTURE_PATH = Path(__file__).resolve().parent / "fixtures" / "minimal_project.valid.json"
FORMAT_CHECKER = FormatChecker()


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def collect_entities(model):
    return {
        "PROJECT": [model["project"]],
        "MODEL_REVISION": [model["model_revision"]],
        "SPATIAL": model["spatial_entities"],
        "ELEMENT_TYPE": model["element_types"],
        "MATERIAL": model["materials"],
        "PROPERTY_SET": model["property_sets"],
        "ELEMENT": model["elements"],
        "GEOMETRY": model["geometry_representations"],
        "SOURCE": model["source_references"],
        "RELATIONSHIP": model["relationships"],
        "VALIDATION": model.get("validation_records", []),
    }


def validate_semantics(model):
    """Validate cross-record invariants that JSON Schema cannot express."""
    entity_groups = collect_entities(model)
    by_id = {}
    group_by_id = {}

    for group_name, records in entity_groups.items():
        for record in records:
            record_id = record.get("id") or record.get("project_id") or record.get("revision_id")
            if record_id in by_id:
                raise ValueError(f"Duplicate domain ID: {record_id}")
            by_id[record_id] = record
            group_by_id[record_id] = group_name

    spatial_by_id = {item["id"]: item for item in model["spatial_entities"]}
    type_ids = {item["id"] for item in model["element_types"]}
    material_ids = {item["id"] for item in model["materials"]}
    property_set_ids = {item["id"] for item in model["property_sets"]}
    geometry_ids = {item["id"] for item in model["geometry_representations"]}
    source_ids = {item["id"] for item in model["source_references"]}

    for item in model["spatial_entities"]:
        parent = item["parent_ref"]
        if parent is not None and parent not in spatial_by_id:
            raise ValueError(f"Unknown spatial parent: {parent}")
        if item["entity_kind"] == "SITE" and parent is not None:
            raise ValueError("SITE cannot have a spatial parent")
        expected_parent_kind = {
            "BUILDING": "SITE",
            "STOREY": "BUILDING",
            "SPACE": "STOREY",
        }.get(item["entity_kind"])
        if expected_parent_kind and parent is not None:
            actual_parent_kind = spatial_by_id[parent]["entity_kind"]
            if actual_parent_kind != expected_parent_kind:
                raise ValueError(
                    f"{item['entity_kind']} parent must be {expected_parent_kind}, "
                    f"not {actual_parent_kind}"
                )
        for ref in item.get("property_set_refs", []):
            if ref not in property_set_ids:
                raise ValueError(f"Unknown spatial property set: {ref}")
        for ref in item.get("source_reference_refs", []):
            if ref not in source_ids:
                raise ValueError(f"Unknown spatial source reference: {ref}")

    for item in model["elements"]:
        if item["type_ref"] is not None and item["type_ref"] not in type_ids:
            raise ValueError(f"Unknown element type: {item['type_ref']}")
        if item["spatial_container_ref"] is not None and item["spatial_container_ref"] not in spatial_by_id:
            raise ValueError(f"Unknown spatial container: {item['spatial_container_ref']}")
        if item["geometry_ref"] is not None and item["geometry_ref"] not in geometry_ids:
            raise ValueError(f"Unknown geometry representation: {item['geometry_ref']}")
        for ref in item["material_refs"]:
            if ref not in material_ids:
                raise ValueError(f"Unknown material: {ref}")
        for ref in item["property_set_refs"]:
            if ref not in property_set_ids:
                raise ValueError(f"Unknown element property set: {ref}")
        for ref in item["source_reference_refs"]:
            if ref not in source_ids:
                raise ValueError(f"Unknown element source reference: {ref}")

    unit_dimensions = {
        "length": "LENGTH",
        "area": "AREA",
        "volume": "VOLUME",
        "angle": "ANGLE",
        "mass": "MASS",
    }
    for field, expected_dimension in unit_dimensions.items():
        if model["units"][field]["dimension"] != expected_dimension:
            raise ValueError(f"Unit dimension mismatch for {field}")

    matrix = model["coordinate_system"]["transform_to_world"]
    if not all(abs(a - b) <= 1e-12 for a, b in zip(matrix[12:16], [0, 0, 0, 1])):
        raise ValueError("Coordinate transform must have an affine final row [0, 0, 0, 1]")

    # Relationship endpoints are typed. Do not accept dangling or arbitrary graph edges.
    endpoint_groups = {
        "SPATIAL_CONTAINS": ({"SPATIAL"}, {"SPATIAL", "ELEMENT"}),
        "AGGREGATES": ({"SPATIAL", "ELEMENT"}, {"SPATIAL", "ELEMENT"}),
        "DEFINES_TYPE": ({"ELEMENT"}, {"ELEMENT_TYPE"}),
        "ASSIGNED_MATERIAL": ({"ELEMENT", "ELEMENT_TYPE"}, {"MATERIAL"}),
        "HAS_PROPERTY_SET": ({"SPATIAL", "ELEMENT", "ELEMENT_TYPE", "MATERIAL"}, {"PROPERTY_SET"}),
        "BOUNDS_SPACE": ({"ELEMENT"}, {"SPATIAL"}),
        "HOSTED_BY": ({"ELEMENT"}, {"ELEMENT"}),
        "CONNECTS_TO": ({"ELEMENT"}, {"ELEMENT"}),
        "VOIDS": ({"ELEMENT"}, {"ELEMENT"}),
        "FILLS": ({"ELEMENT"}, {"ELEMENT"}),
        "REFERENCES": ({"SPATIAL", "ELEMENT", "ELEMENT_TYPE", "MATERIAL", "PROPERTY_SET", "GEOMETRY", "SOURCE"}, {"SPATIAL", "ELEMENT", "ELEMENT_TYPE", "MATERIAL", "PROPERTY_SET", "GEOMETRY", "SOURCE"}),
    }
    for relation in model["relationships"]:
        source = relation["source_ref"]
        target = relation["target_ref"]
        if source not in group_by_id or target not in group_by_id:
            raise ValueError(f"Dangling relationship endpoint: {source} -> {target}")
        source_allowed, target_allowed = endpoint_groups[relation["relationship_type"]]
        if group_by_id[source] not in source_allowed or group_by_id[target] not in target_allowed:
            raise ValueError(
                f"Invalid endpoints for {relation['relationship_type']}: "
                f"{group_by_id[source]} -> {group_by_id[target]}"
            )


class NativeBimDomainModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = load_json(SCHEMA_PATH)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FORMAT_CHECKER)

    def setUp(self):
        self.fixture = load_json(FIXTURE_PATH)

    def test_schema_is_valid_draft_2020_12(self):
        Draft202012Validator.check_schema(self.schema)

    def test_minimal_native_project_is_valid(self):
        self.validator.validate(self.fixture)
        validate_semantics(self.fixture)

    def test_missing_unit_contract_is_rejected(self):
        bad = copy.deepcopy(self.fixture)
        del bad["units"]["length"]
        with self.assertRaises(ValidationError):
            self.validator.validate(bad)

    def test_untyped_relationship_is_rejected(self):
        bad = copy.deepcopy(self.fixture)
        bad["relationships"][0]["relationship_type"] = "ARBITRARY_EDGE"
        with self.assertRaises(ValidationError):
            self.validator.validate(bad)

    def test_duplicate_identity_is_rejected_by_semantic_validation(self):
        bad = copy.deepcopy(self.fixture)
        bad["elements"][0]["id"] = bad["element_types"][0]["id"]
        with self.assertRaisesRegex(ValueError, "Duplicate domain ID"):
            validate_semantics(bad)

    def test_dangling_element_geometry_reference_is_rejected(self):
        bad = copy.deepcopy(self.fixture)
        bad["elements"][0]["geometry_ref"] = "550e8400-e29b-41d4-a716-446655449999"
        with self.assertRaisesRegex(ValueError, "Unknown geometry representation"):
            validate_semantics(bad)

    def test_relationship_endpoint_type_is_enforced(self):
        bad = copy.deepcopy(self.fixture)
        bad["relationships"][1]["target_ref"] = bad["materials"][0]["id"]
        with self.assertRaisesRegex(ValueError, "Invalid endpoints for DEFINES_TYPE"):
            validate_semantics(bad)

    def test_affine_coordinate_transform_is_required(self):
        bad = copy.deepcopy(self.fixture)
        bad["coordinate_system"]["transform_to_world"][15] = 0
        with self.assertRaisesRegex(ValueError, "affine final row"):
            validate_semantics(bad)


if __name__ == "__main__":
    unittest.main()
