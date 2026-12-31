# SPDX-License-Identifier: Apache-2.0
"""Evidence-backed package/skill identity crosswalk; display names are never keys."""
from __future__ import annotations
from typing import Any
from .canonical import object_digest


class IdentityCrosswalkError(ValueError):
    """Identity rows are malformed or contradictory."""


def reconcile_identities(source_rows: list[dict[str, Any]], target_rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Match only exact (entity_type, namespace, stable_id) tuples."""
    def index(rows: list[dict[str, Any]], side: str) -> dict[tuple[str, str, str], list[dict[str, Any]]]:
        result: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
        for row in rows:
            key_values = (row.get("entity_type"), row.get("namespace"), row.get("stable_id"))
            if not all(isinstance(value, str) and value.strip() for value in key_values):
                raise IdentityCrosswalkError(f"{side} identity row needs entity_type, namespace, stable_id")
            key = tuple(value.strip() for value in key_values)
            result.setdefault(key, []).append(row)
        return result

    source, target = index(source_rows, "source"), index(target_rows, "target")
    mapping = []
    for key in sorted(set(source) | set(target)):
        left, right = source.get(key, []), target.get(key, [])
        if len(left) > 1 or len(right) > 1:
            relation = "AMBIGUOUS"
        elif left and right:
            evidenced = all(row.get("source_ref") and row.get("evidence_refs") for row in left + right)
            relation = "EXACT_MATCH" if evidenced else "UNVERIFIED"
        elif left:
            relation = "REMOVED" if all(row.get("source_ref") and row.get("evidence_refs") for row in left) else "UNVERIFIED"
        else:
            relation = "ADDED" if all(row.get("source_ref") and row.get("evidence_refs") for row in right) else "UNVERIFIED"
        mapping.append({
            "entity_type": key[0], "namespace": key[1], "stable_id": key[2], "relation": relation,
            "source_refs": sorted(str(row.get("source_ref", "UNKNOWN")) for row in left),
            "target_refs": sorted(str(row.get("source_ref", "UNKNOWN")) for row in right),
            "names_for_display_only": {"source": sorted(str(row.get("name", "")) for row in left), "target": sorted(str(row.get("name", "")) for row in right)},
            "evidence_refs": sorted(set(str(ref) for row in left + right for ref in row.get("evidence_refs", []))),
        })
    unresolved = [row for row in mapping if row["relation"] in {"AMBIGUOUS", "UNVERIFIED"}]
    result = {"schema_version": "0.1.0", "result": "PASS" if not unresolved else "PARTIAL",
              "source_count": len(source_rows), "target_count": len(target_rows), "mapping": mapping,
              "unresolved_count": len(unresolved), "identity_key_policy": "EXACT_ENTITY_TYPE_NAMESPACE_STABLE_ID_ONLY",
              "name_similarity_used_as_identity": False}
    result["crosswalk_digest"] = object_digest(result)
    return result
