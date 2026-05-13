from __future__ import annotations

from ..models import Artifact, PhaseResult, ValidationIssue, WorkflowContext
from ..validators import validate_required_artifacts


class InterfaceAdapter:
    @property
    def name(self) -> str:
        return "interface"

    def phases(self) -> list[str]:
        return [
            "intake",
            "visual_direction",
            "structure",
            "behavior",
            "validation_contract",
        ]

    def run_phase(self, phase: str, context: WorkflowContext) -> PhaseResult:
        idea = context.initial_idea.strip()

        if phase == "intake":
            artifact = Artifact(
                name="01_brief",
                phase=phase,
                content=(
                    "# Brief\n\n"
                    f"## Initial Idea\n{idea}\n\n"
                    "## Objective\nProduce a complete interface specification package from the initial idea.\n"
                ),
            )
            return PhaseResult(phase=phase, artifacts=[artifact])

        if phase == "visual_direction":
            artifact = Artifact(
                name="02_visual_language",
                phase=phase,
                content=(
                    "# Visual Language\n\n"
                    "- Layout archetype: Editorial card grid with clear hierarchy\n"
                    "- Density: Medium\n"
                    "- Shape language: Soft corners with strong section boundaries\n"
                    "- Tone: Clear, modern, and task-oriented\n"
                ),
            )
            return PhaseResult(phase=phase, artifacts=[artifact])

        if phase == "structure":
            artifact = Artifact(
                name="03_screen_blueprint",
                phase=phase,
                content=(
                    "# Screen Blueprint\n\n"
                    "## Regions\n"
                    "1. Global header\n"
                    "2. Primary action strip\n"
                    "3. Main content panel\n"
                    "4. Supporting side panel\n"
                    "5. Feedback and status area\n"
                ),
            )
            return PhaseResult(phase=phase, artifacts=[artifact])

        if phase == "behavior":
            artifact = Artifact(
                name="04_component_and_state_spec",
                phase=phase,
                content=(
                    "# Component And State Spec\n\n"
                    "## Required States\n"
                    "- loading\n"
                    "- empty\n"
                    "- error\n"
                    "- success\n\n"
                    "## Core Components\n"
                    "- Primary navigation\n"
                    "- Search and filter controls\n"
                    "- Main content cards/table\n"
                    "- Detail preview panel\n"
                ),
            )
            return PhaseResult(phase=phase, artifacts=[artifact])

        artifact = Artifact(
            name="05_acceptance_checklist",
            phase=phase,
            content=(
                "# Acceptance Checklist\n\n"
                "- [ ] Brief exists and captures intent\n"
                "- [ ] Visual language is explicit\n"
                "- [ ] Layout regions are defined\n"
                "- [ ] Components and states are covered\n"
                "- [ ] Accessibility expectations are stated\n"
            ),
        )
        return PhaseResult(phase=phase, artifacts=[artifact])

    def validate(self, context: WorkflowContext) -> list[ValidationIssue]:
        required = [
            "01_brief",
            "02_visual_language",
            "03_screen_blueprint",
            "04_component_and_state_spec",
            "05_acceptance_checklist",
        ]
        return validate_required_artifacts(context, required)

    def summarize(self, context: WorkflowContext) -> str:
        artifact_total = sum(len(p.artifacts) for p in context.phase_results)
        return (
            "Interface package generated from one-shot input. "
            f"Created {artifact_total} artifacts for final human review."
        )
