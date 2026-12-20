# BIM-SALABIM Native BIM Domain Model v0.1

- **Status:** GOV-01 MODEL DIRECTION ACCEPTED / CONTRACT IMPLEMENTATION IN PROGRESS
- **Date:** 2026-12-20 (Asia/Makassar)
- **Owner:** BIM-SALABIM Archi
- **Machine-readable contract:** [bim-project-model.schema.json](../contracts/bim-domain/bim-project-model.schema.json)
- **Acceptance boundary:** Architecture direction accepted; schema/test execution and migration/IFC verification remain separate evidence gates.

## 1. Purpose

Define BIM-SALABIM's native semantic model for building projects. The native model is not a copy of IFC and is not owned by a geometry kernel. IFC is an exchange/mapping format. BIM-SALABIM owns its internal object identity, relationships, properties, revisions, provenance and validation state.

## 2. Logical model

```text
PROJECT
  ├── SITE
  ├── MODEL REVISION
  └── BUILDING
       └── STOREY
            └── SPACE

ELEMENT TYPES ── define ──> ELEMENT INSTANCES
MATERIALS ── assigned to ──> ELEMENT INSTANCES
PROPERTY SETS ── attached to ──> SPATIAL ENTITIES / ELEMENTS
GEOMETRY REPRESENTATIONS ── represent ──> ELEMENTS / SPACES
RELATIONSHIPS ── typed links among identified entities
SOURCE REFERENCES ── provenance for user, imported and derived information
VALIDATION RECORDS ── checks bound to an exact model revision
```

Core entity families:

| Family | Entities | Meaning |
|---|---|---|
| Project identity | Project, ModelRevision | Project boundary, current revision and immutable revision lineage |
| Spatial structure | Site, Building, Storey, Space | Spatial containment and context |
| BIM instances | Element | Placed object such as Wall, Door, Window, Slab, Roof, Stair, Column, Beam or Equipment |
| Reusable definitions | ElementType, Material | Type-level and material-level semantics |
| Data | PropertySet, Property, Classification | Typed properties and classification references |
| Relationships | Relationship | Explicit typed and directed semantic edges |
| Shape | GeometryRepresentation | Parametric, curve/surface, B-rep or tessellated representation |
| Provenance | SourceReference | User-provided, imported, derived or externally referenced source |
| Assurance | ValidationRecord | Result and evidence for a specific rule/test and model revision |

## 3. Identity and lineage invariants

1. Every project-owned entity has an immutable internal ID. UUIDv4 is the default because uniqueness must not depend on server access or a trustworthy device clock. UUIDv7 may be used when time-ordered IDs are explicitly justified; creation time remains a separate field.
2. An entity's name, dimensions, location or geometry may change without changing its identity.
3. External IDs are separate from internal primary keys. IFC GlobalId is stored as an external identifier with its source system and lineage.
4. Model revisions are immutable snapshots or immutable change-set references. A new revision points to its parent revision. Evidence binds to an exact revision and digest.
5. Deleting or replacing an element is an explicit lifecycle/change event. It must not silently erase identity or provenance.
6. Unknown and unsupported properties are preserved with source metadata and an explicit mapping status.

## 4. Spatial and relationship semantics

The conventional spatial chain is Project → Site → Building → Storey → Space, but it must be represented with explicit typed relationships rather than implicit database nesting. Not every element belongs to exactly one Space. Some elements are storey-contained, site-level, shared, hosted, aggregated or connected.

Each relationship records:

- stable relationship ID;
- relationship type;
- source entity ID and target entity ID;
- optional typed attributes and provenance;
- validity/compatibility rules for allowed source/target classes and cardinality.

The schema validates shape and enumerated relationship types. Referential integrity, duplicate IDs, allowed endpoint classes and cardinality require semantic tests in the domain layer; JSON Schema alone cannot prove these cross-record invariants.

Initial relationship vocabulary includes `SPATIAL_CONTAINS`, `AGGREGATES`, `DEFINES_TYPE`, `ASSIGNED_MATERIAL`, `HAS_PROPERTY_SET`, `BOUNDS_SPACE`, `HOSTED_BY`, `CONNECTS_TO`, `VOIDS`, `FILLS` and `REFERENCES`. This vocabulary is versioned and extensible through an explicit schema revision, not arbitrary untyped edges.

## 5. Units and coordinates

- SI is the canonical internal basis for physical quantities.
- Source units and display units are retained; conversion is deterministic and explicit.
- Dimensional mismatch, missing units or ambiguous values fail validation.
- Project coordinates have an explicit coordinate-system ID, units, axis order, origin, rotation and optional transform to a declared CRS/geodetic datum.
- Tolerance and precision are explicit metadata. No implicit global origin, axis order or unit is assumed.

## 6. Geometry ownership and performance

Geometry is a replaceable representation owned through a geometry adapter. Geometry-kernel topology and cached tessellation do not own BIM identity, types, properties, material assignments, relationships or model revision.

The low-resource strategy is progressive:

1. keep semantic objects and parametric definitions small;
2. support CPU-first 2D authoring without GPU acceleration;
3. calculate bounding boxes and lightweight previews without constructing full B-rep models;
4. generate tessellation on demand and cache it within explicit memory budgets;
5. load exact B-rep operations through an optional adapter only when a workflow requires them;
6. retain original source definitions, kernel/version references and derivation lineage when geometry is regenerated.

A geometry operation must return explicit success, failure, unsupported or approximation status. It must not silently convert an exact result into a coarse mesh while claiming exactness.

## 7. IFC exchange and loss reporting

IFC is an external mapping contract. Every mapped object/property/relationship must carry one disposition:

- `EXACT`: semantically and geometrically preserved within declared tolerance;
- `MAPPED`: mapped into an equivalent native representation with a documented mapping;
- `APPROXIMATED`: meaning or geometry has been approximated and the approximation is declared;
- `UNSUPPORTED`: cannot be represented or converted under the declared profile.

Import/export must preserve unsupported source fragments or references where feasible, and always emit a loss/unsupported report. IFC GlobalId does not replace the native ID.

## 8. Serialization and migrations

- Every persisted project declares schema version and project revision.
- Migrations are deterministic and versioned.
- Migrations run on a copy or recoverable transaction, preserve stable IDs and provenance, and have rollback or documented forward-recovery.
- An invalid or unsupported newer schema must fail closed; it must not be overwritten as an empty/newer project.
- Corrupt/partial data must be diagnosed and retained for recovery.

## 9. Machine-readable contract and validation

The JSON Schema defines the initial project-model envelope, entity shapes and required provenance/unit/coordinate fields. It does not replace database constraints or domain-level referential-integrity checks.

Run the contract tests:

```bash
python -m pip install -r tools/project_planning/requirements-test.txt
python -m unittest discover -s tests/bim_domain -p 'test_*.py' -v
```

Technical closure requires:
- schema meta-validation;
- positive and negative contract fixtures;
- duplicate-ID and dangling-reference semantic tests;
- relationship endpoint/type/cardinality validation;
- unit dimensionality and coordinate-basis tests;
- deterministic serialization tests;
- schema migration, rollback/forward-recovery tests;
- IFC mapping and loss-report tests against pinned fixtures.

**Current disposition:** model direction accepted. The existence of this schema and its unit tests does not establish a production BIM engine, geometry kernel, desktop/web app, IFC authoring integration or runtime acceptance.
