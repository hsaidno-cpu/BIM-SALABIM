# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import unittest

from bsa_umma import (
    BimObjectState, GeometryRepresentationRecord, parameter_lexeme_digest,
    propose_edit_switch, validate_representation_lineage, view_switch,
)

ELEMENT = "11111111-1111-4111-8111-111111111111"
REVISION = "22222222-2222-4222-8222-222222222222"
CURVE = "33333333-3333-4333-8333-333333333333"
MESH = "44444444-4444-4444-8444-444444444444"


def make_object():
    return BimObjectState(
        ELEMENT, REVISION, "dpgg://project-01/revision-07/wall-01",
        {"length_m": "5.250000000000000001", "height_m": "3.000000000000", "thickness_m": "0.150000000000"},
        "sha256:" + "a" * 64, "LOCAL_PROJECT_CS_01",
    )


def make_rep(rep_id, kind, obj, *, error=None):
    return GeometryRepresentationRecord(
        rep_id, obj.element_id, obj.model_revision_id, obj.source_definition_ref,
        obj.parameter_digest, obj.units_signature, obj.coordinate_system_id, kind,
        "provider.test.geometry", "0.1.0", "sha256:" + "b" * 64,
        "0.000000001", error,
    )


class IdentityLineageTests(unittest.TestCase):
    def test_parameter_digest_preserves_lexical_scale_and_digits(self):
        self.assertNotEqual(
            parameter_lexeme_digest({"length": "5.250000000000000001"}),
            parameter_lexeme_digest({"length": "5.25"}),
        )

    def test_curve_and_mesh_views_share_one_bim_identity_and_revision(self):
        obj = make_object()
        curve = make_rep(CURVE, "CURVE", obj)
        mesh = make_rep(MESH, "TESSELLATION", obj, error="0.0005")
        validate_representation_lineage(obj, [curve, mesh])
        for rep_id in (CURVE, MESH):
            selected = view_switch(obj, [curve, mesh], rep_id)
            self.assertEqual(selected.element_id, ELEMENT)
            self.assertIs(selected.object_state, obj)
            self.assertEqual(selected.object_state.parameter_digest, obj.parameter_digest)
            self.assertEqual(selected.object_state.parameters["length_m"], "5.250000000000000001")

    def test_element_identity_mismatch_is_rejected(self):
        obj = make_object()
        item = make_rep(CURVE, "CURVE", obj)
        object.__setattr__(item, "element_id", "99999999-9999-4999-8999-999999999999")
        with self.assertRaisesRegex(ValueError, "BIM element identity"):
            validate_representation_lineage(obj, [item])

    def test_parameter_lexeme_digest_mismatch_is_rejected(self):
        obj = make_object()
        item = make_rep(CURVE, "CURVE", obj)
        object.__setattr__(item, "parameter_digest", parameter_lexeme_digest({"length_m": "5.25"}))
        with self.assertRaisesRegex(ValueError, "exact source parameter lexemes"):
            validate_representation_lineage(obj, [item])

    def test_revision_units_and_coordinate_system_are_invariants(self):
        obj = make_object()
        for field, value, expected in (
            ("model_revision_id", "99999999-9999-4999-8999-999999999999", "model revision"),
            ("units_signature", "sha256:" + "d" * 64, "unit contract"),
            ("coordinate_system_id", "OTHER_CS", "coordinate system"),
        ):
            item = make_rep(CURVE, "CURVE", obj)
            object.__setattr__(item, field, value)
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, expected):
                validate_representation_lineage(obj, [item])

    def test_tessellation_without_error_bound_is_rejected(self):
        obj = make_object()
        with self.assertRaisesRegex(ValueError, "error bound"):
            validate_representation_lineage(obj, [make_rep(MESH, "TESSELLATION", obj)])

    def test_edit_switch_returns_proposal_without_source_mutation(self):
        obj = make_object()
        original = obj.parameter_digest
        patch = propose_edit_switch(obj, {"length_m": "6.000000000000000001"})
        self.assertEqual(obj.parameters["length_m"], "5.250000000000000001")
        self.assertEqual(obj.parameter_digest, original)
        self.assertEqual(patch.expected_parameter_digest, original)
        self.assertEqual(patch.proposed_parameters["length_m"], "6.000000000000000001")

    def test_invalid_and_non_finite_decimal_lexemes_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "valid decimal lexeme"):
            BimObjectState(ELEMENT, REVISION, "dpgg://a", {"length": "not-a-number"}, "sha256:" + "e" * 64, "cs")
        with self.assertRaisesRegex(ValueError, "finite"):
            BimObjectState(ELEMENT, REVISION, "dpgg://a", {"length": "NaN"}, "sha256:" + "e" * 64, "cs")


if __name__ == "__main__":
    unittest.main()
