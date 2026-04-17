import re
import subprocess
import sys
import unittest
from pathlib import Path


THIS_FILE = Path(__file__).resolve()
CORE_ROOT = THIS_FILE.parents[2]
PROJECT_ROOT = THIS_FILE.parents[3]
LOGIC_REFERENCE_DIR = CORE_ROOT / "tools" / "logic_reference"

sys.path.insert(0, str(LOGIC_REFERENCE_DIR))

from logic_reference import GesturePianoConfig, ZONE_COUNT as PY_ZONE_COUNT  # noqa: E402


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


class CanonicalLayoutTests(unittest.TestCase):
    def test_required_phase1_files_exist_in_canonical_tree(self):
        required = [
            CORE_ROOT / "README.md",
            CORE_ROOT / "Arduino" / "gesture_piano_core" / "gesture_piano_core.ino",
            CORE_ROOT / "Arduino" / "gesture_piano_core" / "protocol_notes.md",
            CORE_ROOT / "tools" / "logic_reference" / "logic_reference.py",
            CORE_ROOT / "tools" / "logic_reference" / "logic_reference_test.py",
        ]
        for path in required:
            self.assertTrue(path.exists(), f"missing expected canonical file: {path}")

    def test_canonical_root_is_documented_in_project_docs(self):
        readme_text = read_text(CORE_ROOT / "README.md")
        structure_text = read_text(PROJECT_ROOT / ".planning" / "codebase" / "STRUCTURE.md")

        self.assertIn("canonical source root", readme_text)
        self.assertIn("Only edit source code in `gesture-piano-core/`", readme_text)
        self.assertIn("Active development root is now `gesture-piano-core/`.", structure_text)
        self.assertIn("reference-only snapshots", structure_text)


class ProtocolContractTests(unittest.TestCase):
    def setUp(self):
        self.firmware_text = read_text(CORE_ROOT / "Arduino" / "gesture_piano_core" / "gesture_piano_core.ino")
        self.protocol_text = read_text(CORE_ROOT / "Arduino" / "gesture_piano_core" / "protocol_notes.md")

    def test_protocol_notes_match_firmware_machine_line_order(self):
        tokens = [
            'Serial.print("DATA x=");',
            'Serial.print(" y=");',
            'Serial.print(" z=");',
            'Serial.print(" active=");',
            'Serial.print(" zone=");',
            'Serial.print(" fx=");',
        ]
        positions = [self.firmware_text.index(token) for token in tokens]
        self.assertEqual(sorted(positions), positions, "firmware DATA field order changed")

        documented_order = ["`x`", "`y`", "`z`", "`active`", "`zone`", "`fx`"]
        order_positions = [self.protocol_text.index(token) for token in documented_order]
        self.assertEqual(sorted(order_positions), order_positions, "protocol note ordering changed")

    def test_protocol_example_uses_expected_machine_line_shape(self):
        self.assertIn("DATA x=<int> y=<int> z=<int> active=<0|1> zone=<int> fx=<float>", self.protocol_text)
        self.assertRegex(self.protocol_text, r"DATA x=-1 y=-1 z=-1 active=0 zone=-1 fx=")


class FirmwareAlignmentTests(unittest.TestCase):
    def setUp(self):
        self.firmware_text = read_text(CORE_ROOT / "Arduino" / "gesture_piano_core" / "gesture_piano_core.ino")

    def _extract_numeric_constant(self, name: str) -> float:
        pattern = rf"{re.escape(name)}\s*=\s*([0-9]+(?:\.[0-9]+)?)"
        match = re.search(pattern, self.firmware_text)
        self.assertIsNotNone(match, f"unable to locate constant {name}")
        return float(match.group(1))

    def test_firmware_and_reference_logic_share_zone_and_hold_values(self):
        self.assertEqual(int(self._extract_numeric_constant("ZONE_COUNT")), 5)
        self.assertEqual(int(self._extract_numeric_constant("ZONE_SWITCH_HOLD_SAMPLES")), 3)
        self.assertEqual(PY_ZONE_COUNT, 5)
        self.assertEqual(GesturePianoConfig().zone_switch_hold_samples, 3)

    def test_firmware_thresholds_match_reference_logic_defaults(self):
        config = GesturePianoConfig()
        self.assertEqual(int(self._extract_numeric_constant("X_MIN")), config.x_min)
        self.assertEqual(int(self._extract_numeric_constant("X_MAX")), config.x_max)
        self.assertEqual(int(self._extract_numeric_constant("Z_ON")), config.z_on)
        self.assertEqual(int(self._extract_numeric_constant("Z_OFF")), config.z_off)

    def test_existing_reference_logic_suite_still_passes(self):
        result = subprocess.run(
            [sys.executable, str(LOGIC_REFERENCE_DIR / "logic_reference_test.py")],
            cwd=str(LOGIC_REFERENCE_DIR),
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            self.fail(
                "logic_reference_test.py failed\n"
                f"stdout:\n{result.stdout}\n"
                f"stderr:\n{result.stderr}"
            )


if __name__ == "__main__":
    unittest.main()
