from __future__ import annotations

from typing import Protocol

from .models import PhaseResult, ValidationIssue, WorkflowContext


class DomainAdapter(Protocol):
    """Contract every domain pack must satisfy."""

    @property
    def name(self) -> str:
        ...

    def phases(self) -> list[str]:
        ...

    def run_phase(self, phase: str, context: WorkflowContext) -> PhaseResult:
        ...

    def validate(self, context: WorkflowContext) -> list[ValidationIssue]:
        ...

    def summarize(self, context: WorkflowContext) -> str:
        ...
