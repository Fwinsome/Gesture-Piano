import sys
import unittest
from pathlib import Path


THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

from bridge_runtime import BridgeRuntime, BridgeRuntimeState  # noqa: E402
from midi_output import MidiMessageCapture, create_virtual_midi_output  # noqa: E402
from protocol_parser import ParsedSensorState  # noqa: E402


class MidiOutputTests(unittest.TestCase):
    def test_virtual_port_uses_stable_default_name(self):
        capture = MidiMessageCapture()
        output = create_virtual_midi_output(capture_backend=capture)
        self.assertEqual(output.port_name, "Gesture Piano")

    def test_idle_to_active_emits_single_note_on(self):
        capture = MidiMessageCapture()
        output = create_virtual_midi_output(capture_backend=capture)
        runtime = BridgeRuntime(midi_output=output, note_numbers=(60, 62, 64, 65, 67))

        runtime.handle_state(ParsedSensorState(100, 200, 300, True, 2, 150.0))

        self.assertEqual(capture.messages, [("note_on", 64)])

    def test_holding_same_zone_does_not_repeat_note_on(self):
        capture = MidiMessageCapture()
        output = create_virtual_midi_output(capture_backend=capture)
        runtime = BridgeRuntime(midi_output=output, note_numbers=(60, 62, 64, 65, 67))

        runtime.handle_state(ParsedSensorState(100, 200, 300, True, 2, 150.0))
        runtime.handle_state(ParsedSensorState(105, 205, 305, True, 2, 152.0))

        self.assertEqual(capture.messages, [("note_on", 64)])

    def test_zone_change_emits_note_off_then_note_on(self):
        capture = MidiMessageCapture()
        output = create_virtual_midi_output(capture_backend=capture)
        runtime = BridgeRuntime(midi_output=output, note_numbers=(60, 62, 64, 65, 67))

        runtime.handle_state(ParsedSensorState(100, 200, 300, True, 1, 150.0))
        runtime.handle_state(ParsedSensorState(400, 200, 300, True, 3, 350.0))

        self.assertEqual(capture.messages, [("note_on", 62), ("note_off", 62), ("note_on", 65)])


if __name__ == "__main__":
    unittest.main()
