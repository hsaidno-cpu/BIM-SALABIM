# UMMA — Preliminary FLOSS Geometry Provider Evaluation v0.1

- **Status:** ANALYZED / CANDIDATES ONLY / NOT A PRODUCTION ADOPTION DECISION
- **Evaluation date:** 2026-12-21 (Asia/Makassar)
- **Scope:** BIM-SALABIM Archi geometry providers
- **Repository state:** PR #23 remains Draft; no provider is installed, bound, or accepted.

## 1. Decision frame

UMMA must not confuse a modeling mode with a geometry kernel. CAD is an authoring workbench; DPGG is the parametric construction/dependency graph. They sit above geometry-provider adapters. The Native BIM Domain Model remains authoritative for BIM element identity, type, parameters/property sets, relationships, material assignments, units, coordinate system, model revision, provenance and validation records.

“Exact” must always be qualified. Exact predicates, exact constructions, rational arithmetic, analytic/NURBS topology, and preservation of the original decimal lexeme are different properties. A topologically exact B-rep is not automatically an exact-rational computation engine. Twelve preserved fractional digits are a source-data preservation target, not measurement accuracy.

## 2. Candidate matrix

| Candidate | Main role | Documented licence | Precision / maturity reading | UMMA disposition |
|---|---|---|---|---|
| **CGAL EPECK** | Exact 2D/3D linear predicates and constructions; precision adapter/oracle | The 2D and 3D Linear Geometry Kernel package is LGPL; CGAL is dual GPL/LGPL/commercial with package-level differences. | Official EPECK docs explicitly describe exact predicates and exact constructions. It is not a full B-rep CAD solid kernel. Inputs constructed from binary double do not prove original decimal-string preservation; implement and test a direct exact-number ingestion path. | **Preferred high-precision integration spike**, conditional on lexical-input tests, package/dependency license review and adapter build. Not production-selected. |
| **solidcore 1.0.1** | Rust B-rep solid kernel: NURBS, topology, Boolean, fillet, sweep, healing and queries | Apache-2.0 | Rust port derived from NVIDIA SMLib. Documentation's “exact solids” describes analytic/NURBS geometry and topology, with differential checks targeting matching topology and values within 1e-9 relative. It does not prove exact rational predicates/constructions or source-lexeme preservation. Port coverage is under active development. | **Strong B-rep benchmark candidate**, not an exact-arithmetic provider. |
| **truck** | Rust-native B-rep/NURBS, topology, Boolean and tessellation | Apache-2.0 | Official overview documents B-rep topology, NURBS, meshing and Boolean shape operations. The reviewed overview does not establish exact predicate/construction guarantees. | **Required comparison candidate** because ADR-ARCHI-001 already names it; compare on identical fixtures with solidcore and OCCT. |
| **Open CASCADE Technology (OCCT)** | Mature 3D CAD/CAM/CAE B-rep kernel and exchange foundation | LGPL-2.1 with OCCT-specific exception | Broad feature baseline. Build, ABI and distribution obligations require package- and delivery-method-level legal review. Shape healing may change tolerances/topology and must remain explicit and reported. No exact-rational guarantee is inferred. | **Mature B-rep control baseline**, not presumed winner. |
| **Manifold** | Manifold mesh Boolean/solid topology operations | Apache-2.0 | Useful topological robustness and valid manifold outputs, but not evidence of exact rational arithmetic or source decimal preservation. | **Later Mesh/CSG candidate**. |
| **libfive core** | Functional representation / implicit solid modeling | MPL-2.0 for core/stdlib/Python bindings; Studio and Guile components GPL-2.0-or-later | Good F-Rep research candidate. Sampling/surface extraction must report resolution and approximation error. Keep the component licence split visible. | **Later F-Rep candidate**; avoid accidentally bundling GPL application layers. |
| **OpenVDB** | Sparse volumetric hierarchy and level-set processing | Current upstream identifies Apache-2.0 after relicensing from MPL-2.0 | Suitable for sparse volumes, not a source of exact boundary geometry. Pin a release after relicensing; preserve voxel size, transform and extraction-error metadata. | **Later SHVM candidate**. |
| **FreeCAD** | Reference CAD application/workbench and interoperability behavior | LGPL-2.0-or-later for application source; third-party libraries and add-ons need separate review | Full application ecosystem rather than a clean embeddable provider contract. | **Reference/interoperability donor**, not first embedded provider. |
| **SolveSpace** | Parametric CAD workflow reference | GPL-3.0-or-later | Useful constraint-driven CAD reference; linking/embedding introduces GPL distribution strategy questions. | **Reference only**, not linked into the first product slice. |
| **ogeom 0.23.1** | Experimental Rust B-rep kernel derived from OCCT | LGPL-2.1 per crate metadata | Recent and promising, but independent acceptance and maturity evidence are limited; OCCT derivation provenance and obligations need review. | **Watchlist / experimental benchmark**, not first slice. |

## 3. Proposed provider roles

1. **Native BIM core:** owns the BIM element identity and semantics. Representation IDs never become BIM element IDs.
2. **CAD workbench:** owns interaction, sketch and edit intent, not project identity.
3. **DPGG:** owns the declarative parametric feature graph, dependency DAG, source parameter lexemes, invalidation and recomputation lineage.
4. **Precision spike:** CGAL EPECK is the preferred candidate for exact predicates/constructions on declared linear-geometry operations, conditional on exact input parsing tests.
5. **B-rep benchmark:** compare solidcore, truck and OCCT independently. Do not advertise any as exact-arithmetic provider without operation-level tests.
6. **Display representation:** tessellation/mesh is a derived view with explicit deflection, LOD and error bound. It must not overwrite the authoritative source definition.

## 4. First vertical-slice recommendation

Use one rectangular BIM wall/panel without openings:

- immutable element_id and model_revision_id;
- DPGG source definition holding original decimal parameter lexemes for length, height, thickness, origin and orientation;
- CAD sketch/dimension constraints referencing stable DPGG node IDs;
- CGAL EPECK as a narrowly scoped high-precision provider for linear predicates/constructions;
- at least two derived representations bound to the same source-definition revision;
- reversible VIEW_SWITCH and non-mutating EDIT_SWITCH fixtures;
- exclude SOURCE_CONVERSION until conversion report, model revision, snapshot and rollback are demonstrated.

The spike must test decimal ingestion independently from kernel arithmetic. The value 0.100000000000000001 must not first be converted to IEEE-754 double and then described as lexically preserved. Test exact rational input and outputs requiring approximation separately. Unsupported outputs fail closed.

CGAL EPECK is not a full B-rep solid kernel. If the slice must generate a closed B-rep, run a paired experiment: EPECK as precision oracle plus one B-rep kernel. Do not mislabel EPECK as a full CAD engine.

## 5. Provider adoption gates

- Pin upstream repository, release, commit SHA, package list and transitive dependencies.
- Generate SBOM; review SPDX texts, notices and package-level license obligations.
- Demonstrate exact decimal lexeme ingestion, predicates and construction output classes on a locked fixture corpus.
- Test degeneracy, near-coincident geometry, scales, coordinate magnitudes, transforms and unit conversion.
- Declare operation-specific tolerances and approximation/error bounds.
- Measure peak RAM, CPU, storage, build size, determinism and GPU requirements on identical hardware and fixtures.
- Preserve element identity, parameter digest, source-graph revision, units and coordinates through all representation changes.
- Require positive/negative fixtures, independent review and host invocation evidence before promotion.

## 6. Decision

CGAL EPECK is nominated **only as the first high-precision integration spike candidate**. solidcore, truck and OCCT remain equal-condition B-rep benchmark candidates. Manifold, libfive and OpenVDB are reserved for later Mesh/CSG, F-Rep and SHVM evaluations. No provider manifest is bound; all runtime execution remains disabled.

The vertical slice is not yet implemented: no native provider has been built or invoked, and no physical-hardware precision/performance benchmark has been run.

PR #23 remains Draft and unmerged. This evaluation does not modify main or alter production acceptance status.

## Sources

- CGAL EPECK reference: https://doc.cgal.org/6.2/Kernel_23/classCGAL_1_1Exact_predicates_exact_constructions_kernel.html
- CGAL package overview: https://doc.cgal.org/6.2/Manual/packages.html
- CGAL license model: https://doc.cgal.org/6.2/Manual/license.html
- solidcore API and precision notes: https://docs.rs/solidcore/latest/solidcore/
- solidcore source and licence: https://github.com/tangency-labs/solidcore
- truck source and licence: https://github.com/ricosjp/truck
- OCCT source and licence files: https://github.com/Open-Cascade-SAS/OCCT
- Manifold source: https://github.com/elalish/manifold
- libfive source and component licences: https://github.com/libfive/libfive
- OpenVDB source and current licence: https://github.com/AcademySoftwareFoundation/openvdb
- FreeCAD licence: https://github.com/FreeCAD/FreeCAD/blob/main/src/Doc/LICENSE.html
- SolveSpace source and licence: https://github.com/solvespace/solvespace
- ogeom crate metadata: https://docs.rs/crate/ogeom-recon/latest
