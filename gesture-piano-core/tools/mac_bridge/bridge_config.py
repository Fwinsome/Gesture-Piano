from dataclasses import dataclass


DEFAULT_MIDI_PORT_NAME = "Gesture Piano"
DEFAULT_NOTE_NUMBERS = (60, 62, 64, 65, 67)
DEFAULT_BAUD_RATE = 115200


@dataclass(frozen=True)
class BridgeConfig:
    midi_port_name: str = DEFAULT_MIDI_PORT_NAME
    note_numbers: tuple[int, int, int, int, int] = DEFAULT_NOTE_NUMBERS
    baud_rate: int = DEFAULT_BAUD_RATE
