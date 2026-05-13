import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from aion_workflow_core.artifact_store import ArtifactStore
from aion_workflow_core.domains import AuteurAdapter, InterfaceAdapter
from aion_workflow_core.pipeline import WorkflowPipeline


class PipelineTests(unittest.TestCase):
    def test_interface_pipeline_produces_expected_artifacts(self) -> None:
        with TemporaryDirectory() as temp_dir:
            pipeline = WorkflowPipeline(
                adapter=InterfaceAdapter(),
                artifact_store=ArtifactStore(temp_dir),
            )
            report = pipeline.run("Design a portfolio management dashboard")

            self.assertEqual(report.domain, "interface")
            self.assertEqual(report.artifact_count, 5)
            self.assertEqual(len(report.validation_issues), 0)

            report_path = Path(temp_dir) / report.run_id / "report.json"
            self.assertTrue(report_path.exists())

    def test_auteur_pipeline_produces_expected_artifacts(self) -> None:
        with TemporaryDirectory() as temp_dir:
            pipeline = WorkflowPipeline(
                adapter=AuteurAdapter(),
                artifact_store=ArtifactStore(temp_dir),
            )
            report = pipeline.run("A city where memories are traded as currency")

            self.assertEqual(report.domain, "auteur")
            self.assertEqual(report.artifact_count, 5)
            self.assertEqual(len(report.validation_issues), 0)


if __name__ == "__main__":
    unittest.main()
