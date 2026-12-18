# WT-01 domain workflow and AIIL boundaries

**Authority status:** WT-01 is documented as a user-provided north-star workflow; field validation and MVP selection are pending. AIIL v0.3.0 is an architecture proposal, not approved or implemented.

## WT-01: Integrated Building Project Lifecycle

| Stage | Focus | Expected artifacts | Important controls |
|---|---|---|---|
| S00 | Brief, brainstorming and discovery | Project brief, requirements, option log, design questions | Every requirement has source/owner/status; assumptions visible |
| S01 | Research, site and design basis | Site/context package, design-basis register, applicability matrix draft | Coordinate basis, units, source date, jurisdiction and reliability explicit |
| S02 | Sketching and concept exploration | Sketches, diagrams, moodboards, massing and concept options | Revision identity and requirement traceability |
| S03 | Space planning and simple modeling | Grids, levels, zones, rooms, basic walls/slabs/openings, conceptual model | Units, coordinates, levels, object identity and geometry checks |
| S04 | Detailed architectural modeling | Assemblies, envelope, openings, roofs, stairs, façade, materials and schedules | Consistent properties/classification; views tied to model revision |
| S05 | Structural/civil engineering | Structural/site/civil representations, foundations, framing, grading, drainage and reports | Assumptions, calculations, scope limits and responsible professional review |
| S06 | MEP systems | HVAC, ventilation, electrical, lighting, water, sanitary, fire and low-voltage systems | Connectivity, system membership, units, sizing inputs and clearance evidence |
| S07 | Interior/exterior development | Interior/exterior models, finishes, furniture, landscape and schedules | Materials/specifications, room/zone, revision and scope consistency |
| S08 | Federated coordination | Combined discipline model, clashes, clearances and issue packages | Issue location, affected elements, severity, owner and resolution evidence |
| S09 | Construction documentation | Plans, elevations, sections, details, sheets, annotations and schedules | Model/drawing revision and generation state identified |
| S10 | Quantity takeoff, BOQ and cost | Quantity schedules, BOQ/RAB, unit-price analysis and cost summary | Trace to model/manual quantity, formula, unit, source revision, region and price date |
| S11 | Standards/specification/QA | Applicability matrix, check reports, specifications and deviations | Source/edition/clause, applicability, method, result, limitations and reviewer disposition |
| S12 | Package generation and delivery | Review, permit, tender, procurement, construction and handover packages | Manifest of files, versions, source revisions, validation, exclusions and approvals |
| S13 | Revision, as-built and handover | Change-impact report, updated packages, as-built set and asset register | Changes stale dependent outputs until regenerated and rechecked |

Lifecycle-wide rules:
- Standards and project constraints are checked from project setup, not only at S11.
- Do not invent missing structural, MEP, civil, interior, exterior or other discipline sources.
- Models, views, drawings, schedules, quantities and deliveries bind to project/model revision.
- Preserve object identity, classification, units, coordinate basis and provenance across handoffs within declared support boundaries.
- Separate deterministic validation from professional judgment/statutory approval.
- A preview or visual approximation is not a final engineering output without appropriate validity/tolerance evidence.
- Any material change marks dependent artifacts stale until regenerated and rechecked.

## AIIL architecture boundaries

AIIL aims for simple user input, structured interpretation, inspectable results and controlled execution. Its key design constraints are:

1. AI interprets, explains and proposes. Deterministic geometry engines, BIM authoring components, engineering solvers and standards validators compute/validate their respective outputs.
2. No direct AI writes to authoritative model/project files. AI output first becomes a validated intermediate representation and proposed change set.
3. BIM-SALABIM owns project identity, lifecycle, revisions and project approvals. DCE is the proposed owner of distributed job dispatch, worker lifecycle and execution receipts. An AI agent framework can coordinate reasoning/tool steps but cannot become another project authority or compute scheduler.
4. Model/provider/runtime/framework choices remain replaceable behind versioned adapters.
5. Low-resource-first: lightweight preprocessing/offline capability may run on-device; heavier vision/reasoning/geometry/engineering can use authorized workers or hosted inference.
6. Human approval remains explicit for project modifications, external submissions, release, procurement and high-impact engineering decisions.
7. Preserve original inputs, extracted evidence, model/provider/version, prompt/task-template version, structured output, tool calls, approvals, execution receipts and validation reports.
8. No false precision: photo/visual estimates are not measured dimensions; inferred material, structure, site level or code requirement remains an assumption until confirmed.

## Interaction modes

- Sketch-to-BIM: detect geometry/symbols/labels/dimensions and uncertainty; output an annotated interpretation and editable proposal.
- Drawing-to-model: inspect sheets, scale, dimensions, layers and cross-sheet references; produce a traceable import/conversion plan.
- Photo-to-context: describe visible context and candidate materials/objects; never invent measured dimensions.
- Voice-to-project: transcribe and extract commands; retain transcript and clarification state.
- Ask-my-model: answer from project/IFC facts with element/source reference and model revision.
- Prompt-to-revision: compare user intent with current model; produce a minimal proposed change set, affected-object list, preview and rollback point.
- Design exploration: produce bounded alternatives with assumptions and comparable trade-offs.
- Explain-and-teach: explain validation and engineering results with evidence references.

## BIM-IR and capability routing

The proposed BIM Intermediate Representation (BIM-IR) is the model/provider-independent bridge between intent and deterministic authoring. It should include input references, extracted regions, standards/IDS references, assumptions, alternatives, unresolved questions, decision history, proposed change set and affected object IDs. States may include `DRAFT`, `NEEDS_CLARIFICATION`, `READY_FOR_PREVIEW`, `APPROVED_FOR_EXECUTION`, `GENERATED`, `VALIDATION_FAILED`, `VERIFIED`, `ACCEPTED`. A model cannot promote its own output to VERIFIED or ACCEPTED.

The proposed plug-and-play intelligence ecosystem follows: **connect → describe capability → test → approve → route**. The router should select by task capability, evidence, policy, data boundaries, resource limits, compatibility and fallback, not vendor popularity. Distinguish model/provider, inference runtime, agent framework, tool/MCP connector, engineering engine, and BIM application plugin as different entity types.

## Professional authority boundary

The orchestrator may prepare explanations, assumptions, comparisons, checks and review packages. It must not claim structural safety, MEP sizing validity, code compliance, quantity certification, cost truth, statutory approval or professional sign-off without the relevant deterministic evidence and qualified human review.
