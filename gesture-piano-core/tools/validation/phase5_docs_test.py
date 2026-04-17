from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
FIRST_RUN = ROOT / "docs" / "first_run_garageband.md"


class Phase5DocsTests(unittest.TestCase):
    def test_first_run_doc_exists(self):
        self.assertTrue(FIRST_RUN.exists())

    def test_first_run_doc_references_bridge_and_validation_commands(self):
        text = FIRST_RUN.read_text(encoding="utf-8")
        self.assertIn("bridge_main.py", text)
        self.assertIn("phase3_validation_test.py", text)
        self.assertIn("phase4_validation_test.py", text)
        self.assertIn("Gesture Piano", text)

    def test_readme_points_to_first_run_doc(self):
        text = README.read_text(encoding="utf-8")
        self.assertIn("first_run_garageband.md", text)


if __name__ == "__main__":
    unittest.main()
