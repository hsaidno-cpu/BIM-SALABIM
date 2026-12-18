# SPDX-License-Identifier: Apache-2.0
"""Typed domain contracts for the BIM-SALABIM planning-intelligence prototype.

This package is a reference implementation, not the selected production stack.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum
from typing import Any, Mapping, Sequence


class EvidenceState(str, Enum):
    USER_PROVIDED = "USER_PROVIDED"
    OBSERVED = "OBSERVED"
    SOURCE_VERIFIED = "SOURCE_VERIFIED"
    INFERRED = "INFERRED"
    ASSUMPTION = "ASSUMPTION"
    UNKNOWN = "UNKNOWN"
    CONTRADICTED = "CONTRADICTED"


class PlanStatus(str, Enum):
    DRAFT = "DRAFT"
    NEEDS_CLARIFICATION = "NEEDS_CLARIFICATION"
    READY_FOR_REVIEW = "READY_FOR_REVIEW"
    APPROVED_FOR_EXECUTION = "APPROVED_FOR_EXECUTION"
    STALE = "STALE"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True)
class SourceRef:
    locator: str
    source_type: str = "USER_BRIEF"
    evidence_state: EvidenceState = EvidenceState.USER_PROVIDED
    sha256: str | None = None
    observed_at: str | None = None
    permission_state: str = "NOT_ASSESSED"

    def __post_init__(self) -> None:
        if not self.locator.strip():
            raise ValueError("SourceRef.locator must be non-empty")
        if self.sha256 and (len(self.sha256) != 64 or any(c not in "0123456789abcdef" for c in self.sha256.lower())):
            raise ValueError("SourceRef.sha256 must be a 64-character hexadecimal digest")


@dataclass(frozen=True)
class Requirement:
    requirement_id: str
    description: str
    category: str
    source_refs: tuple[SourceRef, ...]
    priority: str = "UNRANKED"
    state: EvidenceState = EvidenceState.USER_PROVIDED

    def __post_init__(self) -> None:
        if not self.requirement_id or not self.description.strip():
            raise ValueError("Requirement requires an ID and description")
        if not self.source_refs:
            raise ValueError(f"Requirement {self.requirement_id} must retain at least one source reference")


@dataclass(frozen=True)
class ProjectConstraint:
    constraint_id: str
    category: str
    description: str
    strength: str  # HARD | SOFT | CONTRACTUAL | REGULATORY | UNKNOWN
    value: str | None = None
    unit: str | None = None
    source_refs: tuple[SourceRef, ...] = ()
    state: EvidenceState = EvidenceState.UNKNOWN


@dataclass(frozen=True)
class Assumption:
    assumption_id: str
    statement: str
    impact: str
    confidence: str  # LOW | MEDIUM | HIGH; not a probability unless calibrated
    validation_required: bool = True
    source_refs: tuple[SourceRef, ...] = ()


@dataclass(frozen=True)
class ProjectBrief:
    project_id: str
    title: str
    project_type: str
    brief_text: str
    revision: str
    source_refs: tuple[SourceRef, ...]
    requirements: tuple[Requirement, ...] = ()
    constraints: tuple[ProjectConstraint, ...] = ()
    assumptions: tuple[Assumption, ...] = ()
    missing_inputs: tuple[str, ...] = ()
    location: str | None = None
    jurisdiction: str | None = None
    currency: str | None = None
    price_region: str | None = None

    def __post_init__(self) -> None:
        for name in ("project_id", "title", "project_type", "brief_text", "revision"):
            if not getattr(self, name) or not str(getattr(self, name)).strip():
                raise ValueError(f"ProjectBrief.{name} must be non-empty")
        if not self.source_refs:
            raise ValueError("ProjectBrief must retain the source(s) of the raw brief")


@dataclass(frozen=True)
class DurationRange:
    minimum_days: Decimal
    likely_days: Decimal
    maximum_days: Decimal
    basis: str
    confidence: str = "UNASSESSED"
    source_refs: tuple[SourceRef, ...] = ()

    def __post_init__(self) -> None:
        if min(self.minimum_days, self.likely_days, self.maximum_days) < 0:
            raise ValueError("Duration estimates cannot be negative")
        if not self.minimum_days <= self.likely_days <= self.maximum_days:
            raise ValueError("Duration range must satisfy minimum <= likely <= maximum")
        if not self.basis.strip():
            raise ValueError("Duration estimate requires a basis; estimates are not self-justifying")


@dataclass(frozen=True)
class ResourceNeed:
    resource_type: str
    quantity: Decimal
    unit: str
    source_refs: tuple[SourceRef, ...] = ()

    def __post_init__(self) -> None:
        if self.quantity < 0:
            raise ValueError("ResourceNeed.quantity cannot be negative")
        if not self.resource_type or not self.unit:
            raise ValueError("ResourceNeed requires resource_type and unit")


@dataclass(frozen=True)
class PlanningTask:
    task_id: str
    wbs_code: str
    title: str
    stage_id: str
    discipline: str
    scope_state: str = "UNCONFIRMED"  # IN_SCOPE | OUT_OF_SCOPE | UNCONFIRMED
    status: str = "PLANNED"
    predecessors: tuple[str, ...] = ()
    duration: DurationRange | None = None
    resource_needs: tuple[ResourceNeed, ...] = ()
    inputs: tuple[str, ...] = ()
    outputs: tuple[str, ...] = ()
    acceptance_criteria: tuple[str, ...] = ()
    requirement_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for name in ("task_id", "wbs_code", "title", "stage_id"):
            if not getattr(self, name).strip():
                raise ValueError(f"PlanningTask.{name} must be non-empty")
        if self.scope_state not in {"IN_SCOPE", "OUT_OF_SCOPE", "UNCONFIRMED"}:
            raise ValueError(f"Unsupported scope_state: {self.scope_state}")


@dataclass(frozen=True)
class Milestone:
    milestone_id: str
    title: str
    stage_id: str
    exit_criteria: tuple[str, ...]
    evidence_required: tuple[str, ...]


@dataclass(frozen=True)
class PlanningPlan:
    plan_id: str
    project_id: str
    baseline_revision: str
    template_id: str
    template_version: str
    status: PlanStatus
    tasks: tuple[PlanningTask, ...]
    milestones: tuple[Milestone, ...]
    unresolved_items: tuple[str, ...] = ()
    notes: tuple[str, ...] = ()


@dataclass(frozen=True)
class ResourceCapacity:
    resource_type: str
    capacity: Decimal
    unit: str
    source_refs: tuple[SourceRef, ...] = ()

    def __post_init__(self) -> None:
        if self.capacity < 0:
            raise ValueError("ResourceCapacity.capacity cannot be negative")
        if not self.resource_type or not self.unit:
            raise ValueError("ResourceCapacity requires resource_type and unit")


@dataclass(frozen=True)
class CostLine:
    item_id: str
    description: str
    quantity: Decimal
    unit: str
    unit_rate: Decimal | None
    currency: str
    region: str | None
    price_date: str | None
    price_source: SourceRef | None

    def __post_init__(self) -> None:
        if self.quantity < 0:
            raise ValueError("CostLine.quantity cannot be negative")
        if self.unit_rate is not None and self.unit_rate < 0:
            raise ValueError("CostLine.unit_rate cannot be negative")
        if not self.currency:
            raise ValueError("CostLine.currency is required")


@dataclass(frozen=True)
class ScheduleEntry:
    task_id: str
    earliest_start: Decimal
    likely_finish: Decimal
    minimum_finish: Decimal
    maximum_finish: Decimal
    likely_duration: Decimal
    critical: bool


@dataclass(frozen=True)
class ScheduleResult:
    status: str
    entries: tuple[ScheduleEntry, ...]
    likely_project_duration_days: Decimal
    minimum_project_duration_days: Decimal
    maximum_project_duration_days: Decimal
    critical_path: tuple[str, ...]


@dataclass(frozen=True)
class ResourceAssessment:
    status: str
    peak_demand: Mapping[str, Decimal]
    missing_capacity: tuple[str, ...]
    overloads: tuple[str, ...]


@dataclass(frozen=True)
class CostEstimate:
    status: str
    currency: str
    priced_subtotal: Decimal
    unpriced_item_ids: tuple[str, ...]
    priced_line_count: int
    total_line_count: int
    price_region: str | None
    price_dates: tuple[str, ...]


@dataclass(frozen=True)
class BimChange:
    change_id: str
    operation: str
    entity_type: str
    entity_id: str | None
    properties: Mapping[str, Any]
    requirement_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.change_id or not self.entity_type:
            raise ValueError("BimChange requires change_id and entity_type")
        if self.operation not in {"CREATE", "UPDATE", "DELETE", "RELATE", "UNRELATE"}:
            raise ValueError(f"Unsupported BIM change operation: {self.operation}")
        if self.operation in {"UPDATE", "DELETE", "RELATE", "UNRELATE"} and not self.entity_id:
            raise ValueError(f"{self.operation} requires an entity_id")


@dataclass(frozen=True)
class BimIRProposal:
    proposal_id: str
    project_id: str
    source_plan_id: str
    source_plan_digest: str
    target_model_revision: str
    state: str
    changes: tuple[BimChange, ...]
    unresolved_questions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not all((self.proposal_id, self.project_id, self.source_plan_id, self.target_model_revision)):
            raise ValueError("BimIRProposal identity and target revision must be non-empty")
        if len(self.source_plan_digest) != 64 or any(c not in "0123456789abcdef" for c in self.source_plan_digest.lower()):
            raise ValueError("BimIRProposal.source_plan_digest must be a SHA-256 digest")
        if self.state not in {"DRAFT", "NEEDS_REVIEW", "APPROVED_FOR_EXECUTION", "GENERATED", "VALIDATION_FAILED", "VERIFIED", "ACCEPTED"}:
            raise ValueError(f"Unsupported BIM-IR proposal state: {self.state}")
        if not self.changes:
            raise ValueError("BimIRProposal must contain at least one typed change")


@dataclass(frozen=True)
class ExecutionReceipt:
    receipt_id: str
    proposal_id: str
    status: str
    adapter_id: str | None
    adapter_version: str | None
    idempotency_key: str
    baseline_revision: str
    input_digest: str
    output_digest: str | None
    attempt: int
    reason: str | None = None


@dataclass(frozen=True)
class IntakeArtifact:
    artifact_id: str
    modality: str  # TEXT | IMAGE | DRAWING | PDF | AUDIO | IFC | OTHER
    locator: str
    sha256: str | None
    permission_state: str
    captured_at: str


@dataclass(frozen=True)
class BriefInterpretation:
    project_id: str
    title: str
    project_type: str
    normalized_brief: str
    requirements: tuple[Requirement, ...]
    constraints: tuple[ProjectConstraint, ...]
    assumptions: tuple[Assumption, ...]
    missing_inputs: tuple[str, ...]
    source_refs: tuple[SourceRef, ...]
    interpreter_id: str
    interpreter_version: str
