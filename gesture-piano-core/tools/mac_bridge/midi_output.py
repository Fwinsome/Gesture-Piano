from dataclasses import dataclass

from bridge_config import DEFAULT_MIDI_PORT_NAME


class MidiMessageCapture:
    def __init__(self) -> None:
        self.messages: list[tuple[str, int]] = []

    def emit(self, kind: str, note: int) -> None:
        self.messages.append((kind, note))


@dataclass
class VirtualMidiOutput:
    port_name: str
    backend: object

    def note_on(self, note: int) -> None:
        self.backend.emit("note_on", note)

    def note_off(self, note: int) -> None:
        self.backend.emit("note_off", note)

    def all_notes_off(self) -> None:
        self.backend.emit("all_notes_off", -1)


class _MidoBackend:
    def __init__(self, port_name: str) -> None:
        import mido

        self._mido = mido
        self._port = mido.open_output(port_name, virtual=True)

    def emit(self, kind: str, note: int) -> None:
        if kind == "all_notes_off":
            self._port.reset()
            return
        velocity = 100 if kind == "note_on" else 0
        self._port.send(self._mido.Message(kind, note=note, velocity=velocity))


def create_virtual_midi_output(
    port_name: str = DEFAULT_MIDI_PORT_NAME,
    capture_backend: MidiMessageCapture | None = None,
) -> VirtualMidiOutput:
    backend = capture_backend if capture_backend is not None else _MidoBackend(port_name)
    return VirtualMidiOutput(port_name=port_name, backend=backend)
