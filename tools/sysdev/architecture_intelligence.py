# SPDX-License-Identifier: Apache-2.0
"""Read-only, evidence-bound structural assessment of architecture graphs.

This is a domain-neutral reconciliation aid. It measures declared topology,
ownership, interfaces and bounded change impact. It does not infer domain truth,
modify architecture records, score an architecture, execute transformations,
or replace the owning domain's acceptance oracle.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict, deque
from pathlib import Path
from collections import Counter
from typing import Any, Mapping

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "docs" / "contracts" / "architecture-intelligence" / "architecture-model.schema.json"
DEPENDENCY_RELATIONS = {"DEPENDS_ON"}


def _schema_errors(model: Any) -> list[str]:
    if not isinstance(model, Mapping):
        return ["architecture model must be a JSON object"]
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    errors = []
    for error in sorted(
        validator.iter_errors(model),
        key=lambda item: (tuple(str(part) for part in item.absolute_path), item.message),
    ):
        path = ".".join(str(part) for part in error.absolute_path) or "$"
        errors.append(f"schema at {path}: {error.message}")
    return errors


def _finding(code: str, severity: str, subject_ref: str, detail: str) -> dict[str, str]:
    return {"code": code, "severity": severity, "subject_ref": subject_ref, "detail": detail}


def _cycle_nodes(node_ids: set[str], edges: list[Mapping[str, Any]]) -> list[str]:
    """Return nodes left in a directed DEPENDS_ON cycle using Kahn's algorithm."""
    adjacency: dict[str, list[str]] = defaultdict(list)
    for edge in edges:
        if edge["relation"] == "DEPENDS_ON":
            source, target = edge["source_node_id"], edge["target_node_id"]
            if source in node_ids and target in node_ids:
                adjacency[source].append(target)

    # Kahn's residual set also contains acyclic nodes downstream of a cycle.
    # Test reachability back to each start node so the reported count includes
    # only nodes that actually participate in a directed dependency cycle.
    cyclic: set[str] = set()
    for start in sorted(node_ids):
        queue = deque(adjacency[start])
        visited: set[str] = set()
        while queue:
            current = queue.popleft()
            if current == start:
                cyclic.add(start)
                break
            if current in visited:
                continue
            visited.add(current)
            queue.extend(adjacency[current])
    return sorted(cyclic)


def _impact_analysis(changed: list[str], max_depth: int, node_ids: set[str],
                     edges: list[Mapping[str, Any]]) -> tuple[dict[str, Any], list[dict[str, str]]]:
    """Trace dependants; edge source is consumer and edge target is dependency."""
    findings: list[dict[str, str]] = []
    for node_id in sorted(set(changed).difference(node_ids)):
        findings.append(_finding("UNKNOWN_CHANGED_NODE", "BLOCKER", node_id,
                                 "Changed-node scope references an unknown architecture node."))
    dependants: dict[str, list[str]] = defaultdict(list)
    for edge in edges:
        if edge["relation"] == "DEPENDS_ON":
            source, target = edge["source_node_id"], edge["target_node_id"]
            if source in node_ids and target in node_ids:
                dependants[target].append(source)

    depths = {node_id: 0 for node_id in changed if node_id in node_ids}
    queue = deque(sorted(depths))
    frontier: set[str] = set()
    while queue:
        current = queue.popleft()
        depth = depths[current]
        children = sorted(set(dependants[current]))
        if depth >= max_depth:
            frontier.update(child for child in children if child not in depths)
            continue
        for child in children:
            if child not in depths:
                depths[child] = depth + 1
                queue.append(child)

    truncated = bool(frontier)
    if truncated:
        findings.append(_finding(
            "IMPACT_TRAVERSAL_TRUNCATED", "REVIEW", "assessment.max_impact_depth",
            f"Impact traversal reached the configured depth budget ({max_depth}); frontier nodes remain unexpanded.",
        ))
    return ({
        "changed_node_ids": sorted(set(changed)),
        "affected_node_ids": sorted(node_id for node_id, depth in depths.items() if depth > 0),
        "depth_by_node": {node_id: depths[node_id] for node_id in sorted(depths)},
        "max_impact_depth": max_depth,
        "truncated": truncated,
        "unexpanded_frontier_node_ids": sorted(frontier),
    }, findings)


def analyze_architecture(model: Mapping[str, Any]) -> dict[str, Any]:
    """Return deterministic structural findings and bounded change-impact data."""
    schema_errors = _schema_errors(model)
    if schema_errors:
        return {
            "result": "BLOCKED",
            "model_id": model.get("model_id") if isinstance(model, Mapping) else None,
            "source_revision": model.get("source_revision") if isinstance(model, Mapping) else None,
            "scope": "STRUCTURAL_GRAPH_ONLY",
            "schema_errors": schema_errors,
            "findings": [],
            "state_changed": False,
            "claim_boundary": "Schema failure blocks assessment. No architecture state was mutated and no domain acceptance is implied.",
        }

    nodes, edges = model["nodes"], model["edges"]
    node_id_list = [node["node_id"] for node in nodes]
    duplicate_ids = sorted(node_id for node_id, count in Counter(node_id_list).items() if count > 1)
    findings: list[dict[str, str]] = []
    for node_id in duplicate_ids:
        findings.append(_finding("DUPLICATE_NODE_ID", "BLOCKER", node_id,
                                 "Node identity is not unique within this architecture model."))
    nodes_by_id: dict[str, Mapping[str, Any]] = {}
    for node in nodes:
        nodes_by_id.setdefault(node["node_id"], node)
    known_ids = set(nodes_by_id)

    canonical_owners: dict[str, list[str]] = defaultdict(list)
    incident: set[str] = set()
    valid_edges: list[Mapping[str, Any]] = []
    cross_domain_edges = 0
    external_boundaries = 0

    for node in nodes:
        provided = set(node["capabilities"])
        for capability in node["canonical_capabilities"]:
            if capability not in provided:
                findings.append(_finding(
                    "CANONICAL_CAPABILITY_NOT_PROVIDED", "BLOCKER", node["node_id"],
                    f"Canonical capability '{capability}' is absent from the node's provided capabilities.",
                ))
            canonical_owners[capability].append(node["node_id"])

    for edge in edges:
        source, target = edge["source_node_id"], edge["target_node_id"]
        missing = sorted({node_id for node_id in (source, target) if node_id not in known_ids})
        if missing:
            findings.append(_finding("UNRESOLVED_EDGE_ENDPOINT", "BLOCKER", edge["edge_id"],
                                     "Unresolved endpoint(s): " + ", ".join(missing) + "."))
            continue
        valid_edges.append(edge)
        incident.update((source, target))
        cross_domain = nodes_by_id[source]["domain"] != nodes_by_id[target]["domain"]
        if cross_domain:
            cross_domain_edges += 1
            if edge["boundary"] != "EXTERNAL":
                findings.append(_finding(
                    "CROSS_DOMAIN_BOUNDARY_NOT_EXTERNAL", "BLOCKER", edge["edge_id"],
                    "A cross-domain relationship must be EXTERNAL and bind an explicit contract reference.",
                ))
        if edge["boundary"] == "EXTERNAL":
            external_boundaries += 1
            if not edge.get("contract_ref"):
                findings.append(_finding("EXTERNAL_EDGE_WITHOUT_CONTRACT", "BLOCKER", edge["edge_id"],
                                         "An external boundary requires a versioned interface or contract reference."))

    for capability, owners in sorted(canonical_owners.items()):
        unique = sorted(set(owners))
        if len(unique) > 1:
            findings.append(_finding(
                "MULTIPLE_CANONICAL_CAPABILITY_OWNERS", "BLOCKER", capability,
                "More than one node claims canonical ownership: " + ", ".join(unique) + ".",
            ))

    domains = {node["domain"] for node in nodes}
    oracle_domains: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for oracle in model["acceptance_oracles"]:
        oracle_domains[oracle["domain"]].append(oracle)
    for domain in sorted(domains):
        oracles = oracle_domains.get(domain, [])
        if not oracles:
            findings.append(_finding("DOMAIN_ACCEPTANCE_ORACLE_MISSING", "BLOCKER", domain,
                                     "Every represented domain must identify its own acceptance oracle."))
        elif len(oracles) > 1:
            findings.append(_finding("MULTIPLE_DOMAIN_ACCEPTANCE_ORACLES", "REVIEW", domain,
                                     "Multiple oracle references exist; clarify canonical acceptance ownership."))

    for node_id in sorted(known_ids.difference(incident)):
        findings.append(_finding("ISOLATED_NODE", "OBSERVATION", node_id,
                                 "Node has no declared relationships; confirm whether isolation is intentional."))

    cycles = _cycle_nodes(known_ids, valid_edges)
    if cycles:
        findings.append(_finding("DEPENDENCY_CYCLE", "REVIEW", ",".join(cycles),
                                 "A directed DEPENDS_ON cycle exists. It is surfaced for domain review, not automatically invalidated."))

    impact, impact_findings = _impact_analysis(
        model["assessment"]["changed_node_ids"],
        model["assessment"]["max_impact_depth"],
        known_ids,
        valid_edges,
    )
    findings.extend(impact_findings)
    findings.sort(key=lambda item: (item["severity"], item["code"], item["subject_ref"], item["detail"]))

    all_capabilities = [capability for node in nodes for capability in node["capabilities"]]
    degree: dict[str, int] = defaultdict(int)
    for edge in valid_edges:
        degree[edge["source_node_id"]] += 1
        degree[edge["target_node_id"]] += 1
    blockers = [item for item in findings if item["severity"] == "BLOCKER"]
    reviews = [item for item in findings if item["severity"] == "REVIEW"]
    result = "BLOCKED" if blockers else ("REVIEW" if reviews else "PASS")

    return {
        "result": result,
        "model_id": model["model_id"],
        "product_ref": model["product_ref"],
        "source_kind": model["source_kind"],
        "source_revision": model["source_revision"],
        "scope": "STRUCTURAL_GRAPH_ONLY",
        "complexity_vector": {
            "node_count": len(nodes),
            "edge_count": len(edges),
            "domain_count": len(domains),
            "cross_domain_edge_count": cross_domain_edges,
            "external_boundary_count": external_boundaries,
            "dependency_edge_count": sum(1 for edge in valid_edges if edge["relation"] in DEPENDENCY_RELATIONS),
            "unique_capability_count": len(set(all_capabilities)),
            "canonical_capability_count": len(canonical_owners),
            "multi_capability_node_count": sum(1 for node in nodes if len(node["capabilities"]) > 1),
            "isolated_node_count": len(known_ids.difference(incident)),
            "dependency_cycle_node_count": len(cycles),
            "maximum_node_degree": max(degree.values(), default=0),
        },
        "impact_analysis": impact,
        "findings": findings,
        "state_changed": False,
        "claim_boundary": (
            "Assesses only the declared graph, ownership metadata, contract boundaries and bounded DEPENDS_ON impact. "
            "It does not prove runtime behavior, domain semantics, resilience, professional compliance, "
            "domain acceptance or capability implementation. No composite complexity score is calculated."
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run a read-only, evidence-bound architecture graph assessment.")
    parser.add_argument("--model", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        model = json.loads(args.model.read_text(encoding="utf-8"))
        report = analyze_architecture(model)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        report = {
            "result": "BLOCKED",
            "schema_errors": [f"input or assessment error: {exc}"],
            "findings": [],
            "state_changed": False,
            "claim_boundary": "Input failure prevents assessment; no architecture state was changed.",
        }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
