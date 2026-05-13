from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from .artifact_store import ArtifactStore
from .domain import DomainAdapter
from .models import PipelineReport, WorkflowContext


class WorkflowPipeline:
    def __init__(self, adapter: DomainAdapter, artifact_store: ArtifactStore) -> None:
        self.adapter = adapter
        self.artifact_store = artifact_store

    def run(self, initial_idea: str) -> PipelineReport:
        run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + f"-{uuid4().hex[:8]}"
        context = WorkflowContext(domain=self.adapter.name, initial_idea=initial_idea, run_id=run_id)

        for phase in self.adapter.phases():
            phase_result = self.adapter.run_phase(phase, context)
            context.phase_results.append(phase_result)

        validation_issues = self.adapter.validate(context)
        summary = self.adapter.summarize(context)

        report = PipelineReport(
            domain=self.adapter.name,
            run_id=context.run_id,
            started_at=context.started_at,
            finished_at=datetime.now(timezone.utc).isoformat(),
            phases_executed=[result.phase for result in context.phase_results],
            artifact_count=sum(len(result.artifacts) for result in context.phase_results),
            validation_issues=validation_issues,
            final_summary=summary,
        )

        self.artifact_store.save_context_artifacts(context)
        self.artifact_store.save_report(report)
        return report
