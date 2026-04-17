from dataclasses import dataclass


EXPECTED_KEYS = ("x", "y", "z", "active", "zone", "fx")


@dataclass(frozen=True)
class ParsedSensorState:
    raw_x: int
    raw_y: int
    raw_z: int
    active: bool
    zone: int
    filtered_x: float


def parse_machine_line(line: str) -> ParsedSensorState | None:
    parts = line.strip().split()
    if len(parts) != 7 or parts[0] != "DATA":
        return None

    payload: dict[str, str] = {}
    for token in parts[1:]:
        if "=" not in token:
            return None
        key, value = token.split("=", 1)
        payload[key] = value

    if tuple(payload.keys()) != EXPECTED_KEYS:
        return None

    try:
        active_value = int(payload["active"])
        if active_value not in (0, 1):
            return None
        return ParsedSensorState(
            raw_x=int(payload["x"]),
            raw_y=int(payload["y"]),
            raw_z=int(payload["z"]),
            active=bool(active_value),
            zone=int(payload["zone"]),
            filtered_x=float(payload["fx"]),
        )
    except ValueError:
        return None
