from dataclasses import dataclass
from enum import Enum


NOTE_NAMES = ("C", "D", "E", "F", "G")


class ConnectionState(str, Enum):
    DISCONNECTED = "disconnected"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    ERROR = "error"


@dataclass(frozen=True)
class UiAppState:
    connection_state: ConnectionState
    active_zone: int | None = None
    error_message: str | None = None


def active_zone_label(active_zone: int | None) -> str:
    if active_zone is None or active_zone < 0:
        return "No active zone"
    return f"Zone {active_zone + 1} - {NOTE_NAMES[active_zone]}"
