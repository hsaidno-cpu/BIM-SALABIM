# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from typing import Protocol, Sequence
from .models import BriefInterpretation, IntakeArtifact, ProjectBrief


class BriefInterpreter(Protocol):
    interpreter_id: str
    version: str

    def interpret(self, artifacts: Sequence[IntakeArtifact]) -> BriefInterpretation:
        """Convert multimodal inputs into typed candidate data with provenance.

        The production AIIL adapter is intentionally not implemented here.
        """


def interpretation_to_brief(interpretation: BriefInterpretation, *, revision: str,
                             location: str | None = None, jurisdiction: str | None = None,
                             currency: str | None = None, price_region: str | None = None) -> ProjectBrief:
    refs = interpretation.source_refs
    if not refs:
        raise ValueError("Brief interpretation must retain at least one original source reference")
    return ProjectBrief(
        project_id=interpretation.project_id,
        title=interpretation.title,
        project_type=interpretation.project_type,
        brief_text=interpretation.normalized_brief,
        revision=revision,
        source_refs=refs,
        requirements=interpretation.requirements,
        constraints=interpretation.constraints,
        assumptions=interpretation.assumptions,
        missing_inputs=interpretation.missing_inputs,
        location=location,
        jurisdiction=jurisdiction,
        currency=currency,
        price_region=price_region,
    )
