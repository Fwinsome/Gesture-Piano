import subprocess
import sys
import unittest
from pathlib import Path


THIS_FILE = Path(__file__).resolve()
BRIDGE_DIR = THIS_FILE.parents[1] / "mac_bridge"


class Phase3ValidationTests(unittest.TestCase):
    def _run_test_file(self, filename: str) -> None:
        result = subprocess.run(
            [sys.executable, str(BRIDGE_DIR / filename)],
            cwd=str(BRIDGE_DIR),
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            self.fail(
                f"{filename} failed\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
            )

    def test_protocol_parser_suite_passes(self):
        self._run_test_file("protocol_parser_test.py")

    def test_midi_output_suite_passes(self):
        self._run_test_file("midi_output_test.py")

    def test_runtime_cleanup_suite_passes(self):
        self._run_test_file("bridge_runtime_test.py")


if __name__ == "__main__":
    unittest.main()
