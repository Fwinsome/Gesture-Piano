import sys
import unittest
from pathlib import Path


THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

from bridge_runtime import BridgeRuntime  # noqa: E402
from midi_output import MidiMessageCapture, create_virtual_midi_output  # noqa: E402
from protocol_parser import ParsedSensorState  # noqa: E402


class CleanupTests(unittest.TestCase):
    def test_inactive_transition_sends_note_off(self):
        capture = MidiMessageCapture()
        output = create_virtual_midi_output(capture_backend=capture)
        runtime = BridgeRuntime(midi_output=output, note_numbers=(60, 62, 64, 65, 67))

        runtime.handle_state(ParsedSensorState(100, 200, 300, True, 4, 150.0))
        runtime.handle_state(ParsedSensorState(-1, -1, -1, False, -1, 150.0))

        self.assertEqual(capture.messages, [("note_on", 67), ("note_off", 67)])

    def test_shutdown_clears_active_note_and_sends_all_notes_off(self):
        capture = MidiMessageCapture()
        output = create_virtual_midi_output(capture_backend=capture)
        runtime = BridgeRuntime(midi_output=output, note_numbers=(60, 62, 64, 65, 67))

        runtime.handle_state(ParsedSensorState(100, 200, 300, True, 0, 150.0))
        runtime.shutdown()

        self.assertEqual(capture.messages, [("note_on", 60), ("note_off", 60), ("all_notes_off", -1)])
        self.assertIsNone(runtime.state.active_zone)

    def test_error_cleanup_is_idempotent(self):
        capture = MidiMessageCapture()
        output = create_virtual_midi_output(capture_backend=capture)
        runtime = BridgeRuntime(midi_output=output, note_numbers=(60, 62, 64, 65, 67))

        runtime.handle_state(ParsedSensorState(100, 200, 300, True, 0, 150.0))
        runtime.force_silence()
        runtime.force_silence()

        self.assertEqual(
            capture.messages,
            [("note_on", 60), ("note_off", 60), ("all_notes_off", -1), ("all_notes_off", -1)],
        )


if __name__ == "__main__":
    unittest.main()
