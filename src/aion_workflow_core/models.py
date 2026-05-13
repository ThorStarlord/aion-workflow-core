from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass(slots=True)
class Artifact:
    name: str
    content: str
    phase: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ValidationIssue:
    level: str
    message: str
    artifact_name: str | None = None


@dataclass(slots=True)
class PhaseResult:
    phase: str
    artifacts: list[Artifact] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


@dataclass(slots=True)
class WorkflowContext:
    domain: str
    initial_idea: str
    run_id: str
    started_at: str = field(default_factory=utc_now_iso)
    phase_results: list[PhaseResult] = field(default_factory=list)


@dataclass(slots=True)
class PipelineReport:
    domain: str
    run_id: str
    started_at: str
    finished_at: str
    phases_executed: list[str]
    artifact_count: int
    validation_issues: list[ValidationIssue]
    final_summary: str
