import unittest
from pathlib import Path


class WorkflowTriggerTest(unittest.TestCase):
    def test_workflow_supports_dispatch_without_internal_schedule(self):
        workflow = Path(__file__).parent / ".github" / "workflows" / "auto-charge.yml"
        content = workflow.read_text(encoding="utf-8")

        self.assertIn("workflow_dispatch:", content)
        self.assertNotIn("schedule:", content)
        self.assertNotIn("cron:", content)


if __name__ == "__main__":
    unittest.main()
