import argparse
from typing import Iterable

from bridge_config import BridgeConfig
from bridge_runtime import BridgeRuntime
from midi_output import create_virtual_midi_output
from protocol_parser import parse_machine_line
from serial_source import AutoSerialSource

try:
    from ui_window.app_state import ConnectionState, UiAppState
except ModuleNotFoundError:  # pragma: no cover - fallback for direct script execution
    import sys
    from pathlib import Path

    UI_WINDOW_DIR = Path(__file__).resolve().parents[1] / "ui_window"
    sys.path.insert(0, str(UI_WINDOW_DIR))
    from app_state import ConnectionState, UiAppState


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Gesture Piano Mac MIDI bridge")
    parser.add_argument("--port", help="Optional serial port override")
    parser.add_argument("--midi-port-name", default=BridgeConfig().midi_port_name)
    return parser


def process_lines(lines: Iterable[str], runtime: BridgeRuntime) -> None:
    for line in lines:
        parsed = parse_machine_line(line)
        if parsed is not None:
            runtime.handle_state(parsed)


def resolve_input_port(port_override: str | None, source: AutoSerialSource | None = None) -> str | None:
    if port_override:
        return port_override
    return (source or AutoSerialSource()).discover_port()


def build_ui_app_state(
    runtime: BridgeRuntime,
    *,
    connected: bool,
    error_message: str | None = None,
) -> UiAppState:
    if error_message:
        return UiAppState(
            connection_state=ConnectionState.ERROR,
            active_zone=runtime.state.active_zone,
            error_message=error_message,
        )
    if connected:
        return UiAppState(
            connection_state=ConnectionState.CONNECTED,
            active_zone=runtime.state.active_zone,
        )
    return UiAppState(
        connection_state=ConnectionState.DISCONNECTED,
        active_zone=runtime.state.active_zone,
    )


def main(argv: list[str] | None = None) -> int:
    parser = build_argument_parser()
    args = parser.parse_args(argv)
    config = BridgeConfig(midi_port_name=args.midi_port_name)
    port_name = resolve_input_port(args.port)
    runtime = BridgeRuntime(
        midi_output=create_virtual_midi_output(port_name=config.midi_port_name),
        note_numbers=config.note_numbers,
    )
    try:
        if port_name is None:
            raise RuntimeError("No compatible gesture sensor serial port found")
        process_lines([], runtime)
    finally:
        runtime.shutdown()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
