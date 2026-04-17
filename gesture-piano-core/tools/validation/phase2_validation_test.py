import sys
import unittest
from pathlib import Path


THIS_FILE = Path(__file__).resolve()
CORE_ROOT = THIS_FILE.parents[2]
LOGIC_REFERENCE_DIR = CORE_ROOT / "tools" / "logic_reference"

sys.path.insert(0, str(LOGIC_REFERENCE_DIR))

from logic_reference import (  # noqa: E402
    GesturePianoConfig,
    GesturePianoState,
    NOTE_FREQUENCIES,
    NOTE_NAMES,
    update_state,
    zone_from_x,
)


class Phase2InteractionValidationTests(unittest.TestCase):
    def setUp(self):
        self.config = GesturePianoConfig(
            x_min=0,
            x_max=500,
            z_on=50,
            z_off=70,
            smoothing_alpha=0.25,
            zone_switch_hold_samples=3,
        )

    def test_linear_five_zone_mapping_uses_c_to_g_order(self):
        self.assertEqual(NOTE_NAMES, ("C", "D", "E", "F", "G"))
        self.assertEqual(
            [zone_from_x(raw_x, self.config) for raw_x in (0, 100, 200, 300, 400)],
            [0, 1, 2, 3, 4],
        )
        self.assertEqual(NOTE_FREQUENCIES, (262, 294, 330, 349, 392))

    def test_same_zone_hover_keeps_one_held_note_without_retrigger_state(self):
        current = GesturePianoState(filtered_x=250.0, current_zone=2, current_frequency=NOTE_FREQUENCIES[2], is_active=True)
        next_state = update_state(current, has_position=True, raw_x=255, raw_z=40, config=self.config)
        self.assertTrue(next_state.is_active)
        self.assertEqual(next_state.current_zone, 2)
        self.assertEqual(next_state.current_frequency, NOTE_FREQUENCIES[2])
        self.assertEqual(next_state.candidate_zone, -1)
        self.assertEqual(next_state.candidate_zone_samples, 0)

    def test_cross_zone_move_requires_stable_samples_before_switch(self):
        current = GesturePianoState(filtered_x=250.0, current_zone=2, current_frequency=NOTE_FREQUENCIES[2], is_active=True)
        step1 = update_state(current, has_position=True, raw_x=450, raw_z=40, config=self.config)
        step2 = update_state(step1, has_position=True, raw_x=450, raw_z=40, config=self.config)
        step3 = update_state(step2, has_position=True, raw_x=450, raw_z=40, config=self.config)

        self.assertEqual(step1.current_zone, 2)
        self.assertEqual(step2.current_zone, 2)
        self.assertEqual(step3.current_zone, 3)
        self.assertTrue(step3.is_active)
        self.assertEqual(step3.current_frequency, NOTE_FREQUENCIES[3])

    def test_release_stops_immediately_and_same_zone_reentry_retriggers(self):
        current = GesturePianoState(filtered_x=250.0, current_zone=2, current_frequency=NOTE_FREQUENCIES[2], is_active=True)
        released = update_state(current, has_position=True, raw_x=250, raw_z=80, config=self.config)
        reentered = update_state(released, has_position=True, raw_x=250, raw_z=40, config=self.config)

        self.assertFalse(released.is_active)
        self.assertEqual(released.current_zone, -1)
        self.assertEqual(released.current_frequency, 0)

        self.assertTrue(reentered.is_active)
        self.assertEqual(reentered.current_zone, 2)
        self.assertEqual(reentered.current_frequency, NOTE_FREQUENCIES[2])


if __name__ == "__main__":
    unittest.main()
