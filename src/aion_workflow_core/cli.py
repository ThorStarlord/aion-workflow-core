from __future__ import annotations

import argparse
from pathlib import Path

from .artifact_store import ArtifactStore
from .domains import AuteurAdapter, InterfaceAdapter
from .pipeline import WorkflowPipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run AION workflow pipelines.")
    parser.add_argument("--domain", choices=["interface", "auteur"], required=True)
    parser.add_argument("--idea", help="Initial idea string.")
    parser.add_argument("--idea-file", help="Path to a text file containing the initial idea.")
    parser.add_argument(
        "--output-root",
        default=".aion_runs",
        help="Directory where run artifacts and report are written.",
    )
    return parser


def load_idea(idea: str | None, idea_file: str | None) -> str:
    if idea and idea_file:
        raise ValueError("Use either --idea or --idea-file, not both.")
    if idea:
        return idea
    if idea_file:
        return Path(idea_file).read_text(encoding="utf-8").strip()
    raise ValueError("You must provide --idea or --idea-file.")


def make_adapter(domain: str):
    if domain == "interface":
        return InterfaceAdapter()
    if domain == "auteur":
        return AuteurAdapter()
    raise ValueError(f"Unsupported domain: {domain}")


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    idea = load_idea(args.idea, args.idea_file)
    adapter = make_adapter(args.domain)
    store = ArtifactStore(args.output_root)
    pipeline = WorkflowPipeline(adapter=adapter, artifact_store=store)

    report = pipeline.run(initial_idea=idea)
    issue_count = len(report.validation_issues)
    print(f"Run ID: {report.run_id}")
    print(f"Domain: {report.domain}")
    print(f"Artifacts: {report.artifact_count}")
    print(f"Validation issues: {issue_count}")
    print(f"Summary: {report.final_summary}")


if __name__ == "__main__":
    main()
