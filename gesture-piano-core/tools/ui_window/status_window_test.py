import sys
import unittest
from pathlib import Path


THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

from app_state import ConnectionState, UiAppState  # noqa: E402
from status_window import build_status_view_model  # noqa: E402


class StatusWindowTests(unittest.TestCase):
    def test_disconnected_state_is_obvious(self):
        state = UiAppState(connection_state=ConnectionState.DISCONNECTED)
        view = build_status_view_model(state)
        self.assertEqual(view.status_text, "Disconnected")
        self.assertEqual(view.status_color, "#b42318")
        self.assertEqual(view.active_zone_text, "No active zone")

    def test_connected_state_shows_active_zone_and_note_name(self):
        state = UiAppState(connection_state=ConnectionState.CONNECTED, active_zone=2)
        view = build_status_view_model(state)
        self.assertEqual(view.status_text, "Connected")
        self.assertEqual(view.status_color, "#15803d")
        self.assertEqual(view.active_zone_text, "Zone 3 - E")

    def test_error_state_uses_main_window_status_instead_of_popup(self):
        state = UiAppState(
            connection_state=ConnectionState.ERROR,
            error_message="Serial stream stalled",
        )
        view = build_status_view_model(state)
        self.assertEqual(view.status_text, "Error: Serial stream stalled")
        self.assertEqual(view.status_color, "#b45309")


if __name__ == "__main__":
    unittest.main()
