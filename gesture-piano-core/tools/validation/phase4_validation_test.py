import subprocess
import sys
import unittest
from pathlib import Path


THIS_FILE = Path(__file__).resolve()
UI_DIR = THIS_FILE.parents[1] / "ui_window"


class Phase4ValidationTests(unittest.TestCase):
    def _run_test_file(self, filename: str) -> None:
        result = subprocess.run(
            [sys.executable, str(UI_DIR / filename)],
            cwd=str(UI_DIR),
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            self.fail(f"{filename} failed\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}")

    def test_status_window_suite_passes(self):
        self._run_test_file("status_window_test.py")

    def test_tuning_panel_suite_passes(self):
        self._run_test_file("tuning_panel_test.py")


if __name__ == "__main__":
    unittest.main()
