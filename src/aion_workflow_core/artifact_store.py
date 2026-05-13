from __future__ import annotations

import json
from pathlib import Path

from .models import PipelineReport, WorkflowContext


class ArtifactStore:
    def __init__(self, root_dir: str | Path) -> None:
        self.root_dir = Path(root_dir)

    def run_dir(self, run_id: str) -> Path:
        path = self.root_dir / run_id
        path.mkdir(parents=True, exist_ok=True)
        return path

    def save_context_artifacts(self, context: WorkflowContext) -> None:
        base = self.run_dir(context.run_id)
        for phase_result in context.phase_results:
            phase_dir = base / phase_result.phase
            phase_dir.mkdir(parents=True, exist_ok=True)
            for artifact in phase_result.artifacts:
                artifact_path = phase_dir / f"{artifact.name}.md"
                artifact_path.write_text(artifact.content, encoding="utf-8")

    def save_report(self, report: PipelineReport) -> Path:
        base = self.run_dir(report.run_id)
        report_path = base / "report.json"
        report_path.write_text(
            json.dumps(
                {
                    "domain": report.domain,
                    "run_id": report.run_id,
                    "started_at": report.started_at,
                    "finished_at": report.finished_at,
                    "phases_executed": report.phases_executed,
                    "artifact_count": report.artifact_count,
                    "validation_issues": [
                        {
                            "level": issue.level,
                            "message": issue.message,
                            "artifact_name": issue.artifact_name,
                        }
                        for issue in report.validation_issues
                    ],
                    "final_summary": report.final_summary,
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        return report_path
