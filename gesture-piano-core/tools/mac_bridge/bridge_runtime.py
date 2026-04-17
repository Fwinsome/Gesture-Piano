from dataclasses import dataclass

from protocol_parser import ParsedSensorState


@dataclass
class BridgeRuntimeState:
    active_zone: int | None = None


class BridgeRuntime:
    def __init__(self, *, midi_output, note_numbers: tuple[int, int, int, int, int]) -> None:
        self.midi_output = midi_output
        self.note_numbers = note_numbers
        self.state = BridgeRuntimeState()

    def _note_for_zone(self, zone: int) -> int:
        return self.note_numbers[zone]

    def handle_state(self, parsed: ParsedSensorState) -> BridgeRuntimeState:
        if not parsed.active or parsed.zone < 0:
            if self.state.active_zone is not None:
                self.midi_output.note_off(self._note_for_zone(self.state.active_zone))
                self.state.active_zone = None
            return self.state

        next_zone = parsed.zone
        if self.state.active_zone is None:
            self.midi_output.note_on(self._note_for_zone(next_zone))
            self.state.active_zone = next_zone
            return self.state

        if self.state.active_zone == next_zone:
            return self.state

        self.midi_output.note_off(self._note_for_zone(self.state.active_zone))
        self.midi_output.note_on(self._note_for_zone(next_zone))
        self.state.active_zone = next_zone
        return self.state

    def force_silence(self) -> None:
        if self.state.active_zone is not None:
            self.midi_output.note_off(self._note_for_zone(self.state.active_zone))
            self.state.active_zone = None
        self.midi_output.all_notes_off()

    def shutdown(self) -> None:
        self.force_silence()
