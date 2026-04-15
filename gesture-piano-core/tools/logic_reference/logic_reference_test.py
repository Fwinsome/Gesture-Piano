import unittest

from logic_reference import (
    GesturePianoConfig,
    GesturePianoState,
    NOTE_FREQUENCIES,
    smooth_x,
    update_state,
    zone_from_x,
)


class ZoneMappingTests(unittest.TestCase):
    def setUp(self):
        self.config = GesturePianoConfig(
            x_min=0,
            x_max=500,
            z_on=50,
            z_off=70,
            smoothing_alpha=0.25,
            zone_switch_hold_samples=3,
        )

    def test_zone_mapping_clamps_to_first_zone(self):
        self.assertEqual(zone_from_x(-100, self.config), 0)

    def test_zone_mapping_clamps_to_last_zone(self):
        self.assertEqual(zone_from_x(999, self.config), 4)

    def test_zone_mapping_splits_into_five_equal_regions(self):
        expected = [0, 1, 2, 3, 4]
        actual = [zone_from_x(raw_x, self.config) for raw_x in (0, 100, 200, 300, 400)]
        self.assertEqual(actual, expected)


class StateMachineTests(unittest.TestCase):
    def setUp(self):
        self.config = GesturePianoConfig(
            x_min=0,
            x_max=500,
            z_on=50,
            z_off=70,
            smoothing_alpha=0.25,
            zone_switch_hold_samples=3,
        )

    def test_smooth_x_blends_previous_and_current_values(self):
        self.assertEqual(smooth_x(100.0, 300, 0.25), 150.0)

    def test_missing_position_forces_idle_state(self):
        next_state = update_state(GesturePianoState(), has_position=False, raw_x=350, raw_z=0, config=self.config)
        self.assertEqual(next_state.current_zone, -1)
        self.assertEqual(next_state.current_frequency, 0)
        self.assertFalse(next_state.is_active)

    def test_hover_starts_tone_for_matching_zone(self):
        next_state = update_state(GesturePianoState(filtered_x=0.0), has_position=True, raw_x=250, raw_z=40, config=self.config)
        self.assertEqual(next_state.filtered_x, 250.0)
        self.assertEqual(next_state.current_zone, 2)
        self.assertEqual(next_state.current_frequency, NOTE_FREQUENCIES[2])
        self.assertTrue(next_state.is_active)

    def test_hovering_past_hysteresis_keeps_current_tone(self):
        current = GesturePianoState(filtered_x=250.0, current_zone=2, current_frequency=NOTE_FREQUENCIES[2], is_active=True)
        next_state = update_state(current, has_position=True, raw_x=450, raw_z=60, config=self.config)
        self.assertEqual(next_state.current_zone, 2)
        self.assertEqual(next_state.current_frequency, NOTE_FREQUENCIES[2])
        self.assertTrue(next_state.is_active)

    def test_zone_switch_requires_stable_samples(self):
        current = GesturePianoState(filtered_x=250.0, current_zone=2, current_frequency=NOTE_FREQUENCIES[2], is_active=True)

        step1 = update_state(current, has_position=True, raw_x=450, raw_z=40, config=self.config)
        self.assertEqual(step1.current_zone, 2)
        self.assertEqual(step1.candidate_zone, 3)
        self.assertEqual(step1.candidate_zone_samples, 1)

        step2 = update_state(step1, has_position=True, raw_x=450, raw_z=40, config=self.config)
        self.assertEqual(step2.current_zone, 2)
        self.assertEqual(step2.candidate_zone, 3)
        self.assertEqual(step2.candidate_zone_samples, 2)

        step3 = update_state(step2, has_position=True, raw_x=450, raw_z=40, config=self.config)
        self.assertEqual(step3.current_zone, 3)
        self.assertEqual(step3.current_frequency, NOTE_FREQUENCIES[3])
        self.assertEqual(step3.candidate_zone, -1)
        self.assertEqual(step3.candidate_zone_samples, 0)

    def test_release_stops_tone_once_z_is_above_off_threshold(self):
        current = GesturePianoState(filtered_x=250.0, current_zone=2, current_frequency=NOTE_FREQUENCIES[2], is_active=True)
        next_state = update_state(current, has_position=True, raw_x=250, raw_z=80, config=self.config)
        self.assertEqual(next_state.current_zone, -1)
        self.assertEqual(next_state.current_frequency, 0)
        self.assertFalse(next_state.is_active)


if __name__ == "__main__":
    unittest.main()
