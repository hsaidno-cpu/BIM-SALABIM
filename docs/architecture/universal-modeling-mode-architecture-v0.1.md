# Universal Modeling Mode Architecture (UMMA) v0.1.0-draft

**Status:** USER-DIRECTED ARCHITECTURE PROPOSAL / DOCUMENTED; GEOMETRY RUNTIME NOT IMPLEMENTED  
**Date:** 2026-12-21 (Asia/Makassar)  
**Owner:** BIM-SALABIM Archi  
**Related:** Native BIM Domain Model v0.1; EAC-ACA-001 / GOEC; BSA Open-Horizon Architecture

## 1. Purpose and boundary

UMMA lets BSA expose multiple modeling approaches in one product while preserving one semantic BIM core, precision contracts, controlled conversions, resource-aware computation and future provider adoption.

UMMA supplements BIM-IR and the Native BIM Domain Model. It does not replace project/object identity, properties, classifications, relationships, units, coordinate systems, revisions, provenance or domain acceptance. It does not select or install a production geometry kernel and does not claim any runtime capability.

The current P0.3 technology baseline is a preferred benchmark direction, not a production stack adoption. The Native BIM Domain Model's GeometryRepresentation boundary remains provider-neutral.

## 2. Initial mode catalog

| ID | Mode | Architecture class | Primary purpose |
|---|---|---|---|
| M01 | CAD | AUTHORING_WORKBENCH | 2D/3D technical authoring, drafting, constraints and dimensions |
| M02 | Solid | EXPLICIT_GEOMETRY | Solid/topological geometry, B-rep and Boolean operations |
| M03 | Mesh | EXPLICIT_GEOMETRY | Polygonal editing, tessellation, LOD and display |
| M04 | F-Rep | FUNCTIONAL_GEOMETRY | Functional mathematical geometry definitions |
| M05 | DPGG | CONSTRUCTION_GRAPH | Declarative parametric definitions and dependency evaluation |
| M06 | IM/SDF | IMPLICIT_GEOMETRY | Implicit surfaces and signed-distance fields |
| M07 | SHVM | VOLUMETRIC_GEOMETRY | Sparse hierarchical volumetric processing |
| M08 | CSG | CONSTRUCTIVE_GEOMETRY | Primitive and Boolean construction graphs |
| M09 | Hybrid/Adaptive | MULTI_REPRESENTATION | Provider and mode composition per object/operation |

These user-facing choices are not all the same technical category: CAD is a workbench; DPGG is a construction graph; Solid, Mesh, F-Rep, IM/SDF and SHVM are geometry families; CSG is constructive geometry; Hybrid/Adaptive is a resolver/composition mode. Keep these distinctions in UI metadata and contracts.

## 3. Fundamental architecture

1. Semantic BIM Core: stable object identity, semantic properties, units, coordinate systems, model revision and provenance.
2. Geometry Definition Layer: sketch definitions, parametric feature graphs, functional expressions, implicit fields and CSG recipes.
3. Mode Registry and Resolver: mode manifests, provider compatibility, capability matching, precision matching, resource budgets and explicit user overrides.
4. Geometry Provider Layer: replaceable versioned adapters, isolated native workers or compatible WASM components.
5. Representation Layer: B-rep, curves/surfaces, tessellation, functional fields, sparse volumes and exchange mappings.
6. Visualization Layer: SVG/2D drawings, 3D viewport, preview, picking and diff. Rendering is never the authoritative geometry store.

A composite source-definition graph may contain multiple mode/provider nodes. That graph is authoritative for its object/model revision. Derived representations bind to the exact source graph revision, provider/adapter version, coordinate frame, units, tolerance, error bound and digest.

## 4. BIM-IR ownership

The existing Native BIM Domain Model's GeometryRepresentation is the semantic reference and geometry adapter boundary. UMMA metadata is a versioned supplement and does not silently modify the 0.1.0 project-model schema.

Provider topology and cached mesh data do not own BIM identity, element types, material assignments, relationships or model revisions. Any future core schema changes require explicit schema versioning, migration fixtures and rollback/recovery.

## 5. Mode switching

- VIEW_SWITCH changes the displayed derivative only.
- EDIT_SWITCH creates a proposed change set against the authoritative source definition.
- SOURCE_CONVERSION changes the authoritative definition graph and requires impact analysis, conversion/loss report, new revision, validation, snapshot and recovery.

Mapping outcomes are EXACT, MAPPED, APPROXIMATED, UNSUPPORTED or UNKNOWN. No silent loss, tolerance change or precision downgrade is permitted.

## 6. Universal Geometry Provider Contract

Provider adapter operations, where implemented:

- describe_capabilities
- validate_request
- create_definition
- apply_change_set
- evaluate_geometry
- derive_representation
- query_geometry
- validate_geometry
- import_exchange
- export_exchange
- health_check

A provider manifest declares stable ID, provider/API/adapter versions, supported modes and operations, source release/digest, root/component/transitive licenses, platform/ABI/runtime, units and coordinates, predicate/construction precision, tolerance, approximation error, resource profile, determinism, errors/recovery, fixtures and maturity.

An upstream library's feature list does not prove a BSA adapter supports the same operation. Only tested adapter behavior may be advertised.

## 7. Precision contract

BSA distinguishes source precision, lexical/value preservation, storage precision, predicate precision, construction precision, geometric tolerance, approximation error and rendering precision.

- Preserve original decimal lexemes and scale. Do not silently coerce high precision values into binary floating-point storage.
- Choose Decimal, fixed-point, arbitrary integer, rational, interval, filtered-exact or exact arithmetic per operation.
- Exact predicates do not imply exact constructions.
- Use operation-specific tolerances.
- Require explicit error bounds for tessellation, sampled fields, mesh conversion, voxelization and simplification.
- Target preserving at least 12 fractional decimal digits when source and storage permit. This is not a measurement accuracy claim.
- Use local coordinate frames/origin rebasing where renderer precision requires it.
- Reject a provider that cannot meet the requested precision profile; never silently downgrade.

Precision profiles: P0 PRESENTATION, P1 ENGINEERING, P2 ROBUST and P3 EXACT. P3 applies only to operations with proven exact predicate and construction support.

## 8. Resource-aware execution

Use lazy evaluation, dependency invalidation, incremental DPGG evaluation, revision-keyed caching, local coordinate rendering, LOD, culling, instancing, adaptive extraction, sparse storage and bounded concurrency. Resource adaptation must not mutate engineering tolerances or output fidelity. A preview/approximation must be visibly distinguished from a validated/exact result.

## 9. Future mode and provider adoption

DISCOVERED → ANALYZED → MANIFESTED → ADAPTER_IMPLEMENTED → COMPATIBILITY_TESTED → PRECISION_AND_PERFORMANCE_TESTED → INDEPENDENTLY_VERIFIED → HOST_VERIFIED → REGISTERED.

Required evidence: unique identity, versioned manifest, source/release/digest, license review, supported/unsupported operations, units/coordinates, precision/error contract, runtime/security boundary, positive and negative fixtures, hardware benchmarks, exchange-loss tests, independent recipient-domain review and host invocation evidence.

Future providers integrate through versioned adapter contracts. A new mode must not require a Semantic BIM Core redesign. Incompatible API changes require version bump and migration plan.

## 10. Initial candidate research only

CGAL, Open CASCADE Technology, libfive and OpenVDB may be evaluated for suitable workloads. None is selected, installed, licensed for redistribution, adapted, benchmarked or accepted as a production provider by this document. License and component coverage must be reviewed before reuse.

## 11. Verification suite

- mode/provider manifest schema and compatibility;
- identity and source-definition lineage;
- decimal preservation, unit dimensions and coordinate transforms;
- predicate vs construction exactness;
- repeated transforms and error accumulation;
- topology and degeneracy;
- conversion mapping and error bounds;
- incremental invalidation and cache freshness;
- determinism within declared scope;
- timeout, cancellation, crash and recovery;
- CPU/RAM/GPU and P95 latency across hardware profiles;
- IFC mapping and round-trip loss.

Tests bind the exact provider/adapter, manifest digest, model revision, fixtures, environment, oracle and raw evidence. PLANNED, IMPLEMENTED, TESTED, VERIFIED, HOST_VERIFIED and ACCEPTED remain distinct.

## 12. Proposed roadmap

- G0: freeze UMMA, provider contract, manifests and precision contract.
- G1: mode registry and contract conformance tests.
- G2: evaluate P0.3 candidates; choose a minimal initial provider set from evidence.
- G3: reversible vertical slice for CAD/DPGG plus one explicit geometry provider.
- G4: evaluate Mesh/CSG and F-Rep/IM/SDF/SHVM separately.
- G5: Hybrid/Adaptive resolver after multiple providers have independent evidence.
- G6: capability registration via existing HSAR integration contracts.

This does not change current P0/P1 gate status or authorize provider installation, production model writes, merge, release or deployment.

**Disposition:** architecture and contracts are being documented. Runtime, performance and independent acceptance remain unverified.
