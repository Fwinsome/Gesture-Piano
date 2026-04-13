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
            x_max=700,
            z_on=50,
            z_off=70,
            smoothing_alpha=0.25,
        )

    def test_zone_mapping_clamps_to_first_zone(self):
        self.assertEqual(zone_from_x(-100, self.config), 0)

    def test_zone_mapping_clamps_to_last_zone(self):
        self.assertEqual(zone_from_x(999, self.config), 6)

    def test_zone_mapping_splits_into_seven_equal_regions(self):
        expected = [0, 1, 2, 3, 4, 5, 6]
        actual = [zone_from_x(raw_x, self.config) for raw_x in (0, 100, 200, 300, 400, 500, 600)]
        self.assertEqual(actual, expected)


class StateMachineTests(unittest.TestCase):
    def setUp(self):
        self.config = GesturePianoConfig(
            x_min=0,
            x_max=700,
            z_on=50,
            z_off=70,
            smoothing_alpha=0.25,
        )

    def test_smooth_x_blends_previous_and_current_values(self):
        self.assertEqual(smooth_x(100.0, 300, 0.25), 150.0)

    def test_missing_position_forces_idle_state(self):
        next_state = update_state(GesturePianoState(), has_position=False, raw_x=350, raw_z=0, config=self.config)
        self.assertEqual(next_state.current_zone, -1)
        self.assertEqual(next_state.current_frequency, 0)
        self.assertFalse(next_state.is_active)

    def test_hover_starts_tone_for_matching_zone(self):
        next_state = update_state(GesturePianoState(filtered_x=0.0), has_position=True, raw_x=350, raw_z=40, config=self.config)
        self.assertEqual(next_state.filtered_x, 350.0)
        self.assertEqual(next_state.current_zone, 3)
        self.assertEqual(next_state.current_frequency, NOTE_FREQUENCIES[3])
        self.assertTrue(next_state.is_active)

    def test_hovering_past_hysteresis_keeps_current_tone(self):
        current = GesturePianoState(filtered_x=350.0, current_zone=3, current_frequency=NOTE_FREQUENCIES[3], is_active=True)
        next_state = update_state(current, has_position=True, raw_x=650, raw_z=60, config=self.config)
        self.assertEqual(next_state.current_zone, 3)
        self.assertEqual(next_state.current_frequency, NOTE_FREQUENCIES[3])
        self.assertTrue(next_state.is_active)

    def test_release_stops_tone_once_z_is_above_off_threshold(self):
        current = GesturePianoState(filtered_x=350.0, current_zone=3, current_frequency=NOTE_FREQUENCIES[3], is_active=True)
        next_state = update_state(current, has_position=True, raw_x=350, raw_z=80, config=self.config)
        self.assertEqual(next_state.current_zone, -1)
        self.assertEqual(next_state.current_frequency, 0)
        self.assertFalse(next_state.is_active)


if __name__ == "__main__":
    unittest.main()
