import sys
import unittest
from pathlib import Path


THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

from tuning_panel import default_tuning_controls, update_control_values  # noqa: E402


class TuningPanelTests(unittest.TestCase):
    def test_default_controls_are_limited_to_key_parameters(self):
        controls = default_tuning_controls()
        self.assertEqual([control.key for control in controls], ["x_min", "x_max", "z_on", "z_off"])

    def test_update_control_values_only_changes_known_controls(self):
        controls = default_tuning_controls()
        updated = update_control_values(controls, {"z_on": 48000, "z_off": 59000, "unknown": 123})
        as_dict = {control.key: control.value for control in updated}
        self.assertEqual(as_dict["z_on"], 48000)
        self.assertEqual(as_dict["z_off"], 59000)
        self.assertNotIn("unknown", as_dict)

    def test_slider_labels_remain_human_readable(self):
        controls = default_tuning_controls()
        labels = [control.label for control in controls]
        self.assertEqual(labels, ["Zone Min X", "Zone Max X", "Trigger Z On", "Release Z Off"])


if __name__ == "__main__":
    unittest.main()
