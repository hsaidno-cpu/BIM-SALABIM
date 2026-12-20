# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from hashlib import sha256
import json
from typing import Protocol
from .errors import ExecutionDeniedError, StaleBaselineError
from .models import BimChange, BimIRProposal, ExecutionReceipt


class BimAdapter(Protocol):
    adapter_id: str
    adapter_version: str

    def apply(self, proposal: BimIRProposal, *, idempotency_key: str) -> tuple[str, str | None]:
        """Return adapter status and an output artifact digest."""


def proposal_digest(proposal: BimIRProposal) -> str:
    payload = {
        "proposal_id": proposal.proposal_id,
        "project_id": proposal.project_id,
        "source_plan_id": proposal.source_plan_id,
        "source_plan_digest": proposal.source_plan_digest,
        "target_model_revision": proposal.target_model_revision,
        "changes": [
            {"change_id": c.change_id, "operation": c.operation, "entity_type": c.entity_type,
             "entity_id": c.entity_id, "properties": dict(c.properties), "requirement_ids": list(c.requirement_ids)}
            for c in proposal.changes
        ],
    }
    return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


class ReceiptRegistry(Protocol):
    def get(self, proposal_id: str, idempotency_key: str) -> ExecutionReceipt | None: ...
    def put(self, receipt: ExecutionReceipt) -> None: ...


class InMemoryReceiptRegistry:
    """Test-only idempotency registry. Production requires durable atomic storage/leases."""
    def __init__(self) -> None:
        self._receipts: dict[tuple[str, str], ExecutionReceipt] = {}

    def get(self, proposal_id: str, idempotency_key: str) -> ExecutionReceipt | None:
        return self._receipts.get((proposal_id, idempotency_key))

    def put(self, receipt: ExecutionReceipt) -> None:
        key = (receipt.proposal_id, receipt.idempotency_key)
        existing = self._receipts.get(key)
        if existing and existing.input_digest != receipt.input_digest:
            raise ExecutionDeniedError("Idempotency key was reused for a different proposal digest")
        self._receipts.setdefault(key, receipt)


def execute_proposal(proposal: BimIRProposal, *, adapter: BimAdapter | None,
                     approved_by: str | None, approval_receipt_ref: str | None,
                     approval_scope_digest: str | None,
                     expected_model_revision: str, idempotency_key: str, attempt: int = 1,
                     receipt_registry: ReceiptRegistry | None = None) -> ExecutionReceipt:
    digest = proposal_digest(proposal)
    if proposal.target_model_revision != expected_model_revision:
        raise StaleBaselineError("Proposal targets a different model revision; regenerate from current baseline")
    if proposal.state != "APPROVED_FOR_EXECUTION" or not approved_by or not approval_receipt_ref:
        raise ExecutionDeniedError("Planning-to-BIM requires project-authority approval bound to this proposal")
    if approval_scope_digest != digest:
        raise ExecutionDeniedError("Approval scope digest does not match this exact BIM-IR proposal")
    if not idempotency_key.strip():
        raise ExecutionDeniedError("A stable idempotency key is required")
    if adapter is None:
        return ExecutionReceipt(
            receipt_id=f"{proposal.proposal_id}:{idempotency_key}", proposal_id=proposal.proposal_id,
            status="NOT_DISPATCHED", adapter_id=None, adapter_version=None,
            idempotency_key=idempotency_key, baseline_revision=expected_model_revision,
            input_digest=digest, output_digest=None, attempt=attempt,
            reason="No BIM authoring adapter is registered in this prototype.",
        )
    if receipt_registry is None:
        raise ExecutionDeniedError("An idempotency receipt registry is required before adapter dispatch")
    existing = receipt_registry.get(proposal.proposal_id, idempotency_key)
    if existing:
        if existing.input_digest != digest or existing.baseline_revision != expected_model_revision:
            raise ExecutionDeniedError("Existing idempotency receipt does not match this proposal/baseline")
        return existing
    status, output_digest = adapter.apply(proposal, idempotency_key=idempotency_key)
    receipt = ExecutionReceipt(
        receipt_id=f"{proposal.proposal_id}:{idempotency_key}", proposal_id=proposal.proposal_id,
        status=status, adapter_id=adapter.adapter_id, adapter_version=adapter.adapter_version,
        idempotency_key=idempotency_key, baseline_revision=expected_model_revision,
        input_digest=digest, output_digest=output_digest, attempt=attempt,
    )
    receipt_registry.put(receipt)
    return receipt
