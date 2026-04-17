import sys
import unittest
from pathlib import Path


THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

from protocol_parser import ParsedSensorState, parse_machine_line  # noqa: E402
from serial_source import GesturePortCandidate, choose_auto_port  # noqa: E402


class ProtocolParserTests(unittest.TestCase):
    def test_parse_valid_machine_line(self):
        parsed = parse_machine_line("DATA x=32450 y=30812 z=46200 active=1 zone=2 fx=32194.4")
        self.assertEqual(
            parsed,
            ParsedSensorState(
                raw_x=32450,
                raw_y=30812,
                raw_z=46200,
                active=True,
                zone=2,
                filtered_x=32194.4,
            ),
        )

    def test_rejects_non_data_lines(self):
        self.assertIsNone(parse_machine_line("Zone: 3 Note: E Freq: 330"))

    def test_rejects_lines_missing_required_fields(self):
        self.assertIsNone(parse_machine_line("DATA x=1 y=2 z=3 active=1 zone=2"))

    def test_rejects_invalid_numbers(self):
        self.assertIsNone(parse_machine_line("DATA x=abc y=2 z=3 active=1 zone=2 fx=4.0"))


class AutoDiscoveryTests(unittest.TestCase):
    def test_prefers_metadata_match_with_valid_probe_line(self):
        ports = [
            GesturePortCandidate(device="COM9", description="USB Serial Device", manufacturer="Unknown", probe_lines=[]),
            GesturePortCandidate(
                device="COM3",
                description="USB JTAG/serial debug unit",
                manufacturer="Espressif",
                probe_lines=["DATA x=10 y=20 z=30 active=0 zone=-1 fx=10.0"],
            ),
        ]
        self.assertEqual(choose_auto_port(ports), "COM3")

    def test_falls_back_to_first_port_with_valid_data_line(self):
        ports = [
            GesturePortCandidate(
                device="COM5",
                description="Unlabeled device",
                manufacturer="Unknown",
                probe_lines=["DATA x=10 y=20 z=30 active=0 zone=-1 fx=10.0"],
            ),
            GesturePortCandidate(device="COM6", description="Something else", manufacturer="Unknown", probe_lines=[]),
        ]
        self.assertEqual(choose_auto_port(ports), "COM5")

    def test_returns_none_when_no_candidates_look_valid(self):
        ports = [
            GesturePortCandidate(device="COM7", description="Unknown", manufacturer="Unknown", probe_lines=["garbage"]),
        ]
        self.assertIsNone(choose_auto_port(ports))


if __name__ == "__main__":
    unittest.main()
