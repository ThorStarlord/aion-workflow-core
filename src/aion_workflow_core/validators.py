from __future__ import annotations

from .models import ValidationIssue, WorkflowContext


def collect_artifact_names(context: WorkflowContext) -> set[str]:
    names: set[str] = set()
    for phase_result in context.phase_results:
        for artifact in phase_result.artifacts:
            names.add(artifact.name)
    return names


def validate_required_artifacts(
    context: WorkflowContext, required_artifacts: list[str]
) -> list[ValidationIssue]:
    present = collect_artifact_names(context)
    issues: list[ValidationIssue] = []
    for required in required_artifacts:
        if required not in present:
            issues.append(
                ValidationIssue(
                    level="error",
                    message=f"Missing required artifact: {required}",
                    artifact_name=required,
                )
            )
    return issues
