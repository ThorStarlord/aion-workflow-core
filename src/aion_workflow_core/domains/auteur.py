from __future__ import annotations

from ..models import Artifact, PhaseResult, ValidationIssue, WorkflowContext
from ..validators import validate_required_artifacts


class AuteurAdapter:
    @property
    def name(self) -> str:
        return "auteur"

    def phases(self) -> list[str]:
        return ["intake", "story_model", "outline", "draft_contract", "validation_contract"]

    def run_phase(self, phase: str, context: WorkflowContext) -> PhaseResult:
        idea = context.initial_idea.strip()

        if phase == "intake":
            return PhaseResult(
                phase=phase,
                artifacts=[
                    Artifact(
                        name="01_story_brief",
                        phase=phase,
                        content=f"# Story Brief\n\n## Initial Idea\n{idea}\n",
                    )
                ],
            )

        if phase == "story_model":
            return PhaseResult(
                phase=phase,
                artifacts=[
                    Artifact(
                        name="02_story_blueprint",
                        phase=phase,
                        content=(
                            "# Story Blueprint\n\n"
                            "- Protagonist intent\n"
                            "- Core conflict\n"
                            "- Thematic tension\n"
                            "- World assumptions\n"
                        ),
                    )
                ],
            )

        if phase == "outline":
            return PhaseResult(
                phase=phase,
                artifacts=[
                    Artifact(
                        name="03_chapter_outline",
                        phase=phase,
                        content=(
                            "# Chapter Outline\n\n"
                            "1. Setup\n"
                            "2. Escalation\n"
                            "3. Reversal\n"
                            "4. Consequence\n"
                        ),
                    )
                ],
            )

        if phase == "draft_contract":
            return PhaseResult(
                phase=phase,
                artifacts=[
                    Artifact(
                        name="04_draft_contract",
                        phase=phase,
                        content=(
                            "# Draft Contract\n\n"
                            "- Voice target\n"
                            "- Tension target\n"
                            "- Continuity constraints\n"
                            "- Scene obligations\n"
                        ),
                    )
                ],
            )

        return PhaseResult(
            phase=phase,
            artifacts=[
                Artifact(
                    name="05_narrative_acceptance_checklist",
                    phase=phase,
                    content=(
                        "# Narrative Acceptance Checklist\n\n"
                        "- [ ] Conflict progression is explicit\n"
                        "- [ ] Character intent is visible\n"
                        "- [ ] Thematic line is preserved\n"
                        "- [ ] Continuity constraints are captured\n"
                    ),
                )
            ],
        )

    def validate(self, context: WorkflowContext) -> list[ValidationIssue]:
        return validate_required_artifacts(
            context,
            [
                "01_story_brief",
                "02_story_blueprint",
                "03_chapter_outline",
                "04_draft_contract",
                "05_narrative_acceptance_checklist",
            ],
        )

    def summarize(self, context: WorkflowContext) -> str:
        artifact_total = sum(len(p.artifacts) for p in context.phase_results)
        return f"Auteur package generated. Created {artifact_total} artifacts for final human review."
