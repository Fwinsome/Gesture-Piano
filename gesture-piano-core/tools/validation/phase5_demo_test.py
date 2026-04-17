from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
RUNBOOK = ROOT / "docs" / "demo_runbook.md"
VALIDATION_DOC = ROOT.parent / ".planning" / "phases" / "05-first-run-demo-finish" / "05-VALIDATION.md"


class Phase5DemoTests(unittest.TestCase):
    def test_demo_runbook_exists(self):
        self.assertTrue(RUNBOOK.exists())

    def test_runbook_references_demo_preflight_commands(self):
        text = RUNBOOK.read_text(encoding="utf-8")
        self.assertIn("phase3_validation_test.py", text)
        self.assertIn("phase4_validation_test.py", text)
        self.assertIn("phase5_docs_test.py", text)
        self.assertIn("phase5_demo_test.py", text)

    def test_validation_doc_exists(self):
        self.assertTrue(VALIDATION_DOC.exists())

    def test_readme_points_to_demo_runbook(self):
        text = README.read_text(encoding="utf-8")
        self.assertIn("demo_runbook.md", text)


if __name__ == "__main__":
    unittest.main()
