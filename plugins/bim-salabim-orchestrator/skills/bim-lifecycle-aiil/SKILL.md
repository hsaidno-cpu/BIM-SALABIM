---
name: bim-lifecycle-aiil
description: Use when designing or analyzing BIM-SALABIM domain workflows, WT-01 building lifecycle stages, multimodal user interaction, AIIL architecture, BIM-IR, capability routing, model-to-engine boundaries, or engineering/professional review limits.
---

# BIM Lifecycle & AIIL Intelligence

## Objective

Translate user-facing building lifecycle needs into coherent, traceable workflow and capability requirements without pretending that proposed BIM application capabilities already exist.

## Subskills

- `BIM-05A` WT-01 lifecycle mapping.
- `BIM-05B` multimodal evidence intake.
- `BIM-05C` intent/requirement compiler.
- `BIM-05D` BIM-IR reasoning.
- `BIM-05E` model/capability routing.
- `BIM-05F` preview/approval/validation boundary.
- `BIM-05G` professional engineering boundary.

## Procedure

1. Identify the project phase and stage(s) in WT-01 (S00–S13). Capture the upstream/downstream stages and artifacts affected by the requested change.
2. Determine the source package actually supplied. Mark missing discipline, drawing, survey, dimension, model, standard, quantity, pricing or revision sources as missing; never fabricate them.
3. Convert text, sketch, drawing, photograph, PDF or voice input into evidence observations. Preserve original reference, extraction method, region/sheet, scale assumptions, confidence, uncertain areas and follow-up questions.
4. Detect contradictions and unresolved decisions. Use `NEEDS_CLARIFICATION` rather than silently choose a dimension, material, code rule, structural member, system size or site datum.
5. Compile typed project intent. Separate confirmed user requirements, source facts, inferences, assumptions, alternatives and open questions.
6. Where applicable, structure a BIM-IR proposal containing source references, extracted regions, standards/IDS references, project/model revision, assumptions, alternatives, decision history, unresolved questions, affected object IDs and proposed minimal change set.
7. Route each capability by task and evidence: perception, language reasoning, speech, BIM authoring, geometry kernel, IFC conversion/validation, structural solver, MEP calculation, quantity engine or standards rule engine are distinct capability classes. Do not treat an LLM as the geometry or engineering authority.
8. Require a preview/diff and explicit approval before changes to authoritative project/model files. Ensure undo/rollback and dependency invalidation are defined.
9. Validate deterministic outputs with the relevant engine and test oracle. Escalate high-impact structural, MEP, life-safety, statutory or professional decisions to qualified human review.
10. Bind all models, views, drawings, schedules, quantities, packages and handovers to a traceable project/model revision.

## Critical architecture boundaries

- AI interprets, explains, extracts and proposes; deterministic engines calculate/construct/check within their tested boundaries.
- AI must not write directly to authoritative model/project files. Use a typed BIM-IR and validated proposed change set first.
- BIM-SALABIM is the proposed project identity/lifecycle/revision/approval authority. DCE is the proposed distributed-job dispatch/worker/execution-receipt authority. An agent framework may coordinate reasoning steps but may not create a second project authority or compute scheduler.
- Keep model/provider/runtime selection replaceable behind versioned adapters.
- Low-resource-first; do not require large multimodal models to run on an entry-level client.
- Keep false precision visible: photos are not measurements; visually inferred objects/materials are candidates, not facts.
- `VERIFIED` and `ACCEPTED` cannot be set by the model/executor itself.

## WT-01 stage map

Use `references/wt01-and-aiil-domain-map.md` for the complete S00–S13 map, expected artifacts and checks. The sequence covers briefing/discovery, site/design basis, concept sketching, simple modeling, detailed architecture, structural/civil, MEP, interior/exterior, federation/coordination, drawings, quantity/BOQ/cost, standards/QA, delivery packages and revision/as-built/handover.

## Output

Return stage mapping, source/evidence matrix, user intent, confirmed vs assumed data, BIM-IR/change-set outline, capability boundary, deterministic checks, affected outputs/staleness, professional-review needs, acceptance oracle, and explicit maturity (`PROPOSED`, `NOT_IMPLEMENTED`, `NOT_TESTED`, etc.).
