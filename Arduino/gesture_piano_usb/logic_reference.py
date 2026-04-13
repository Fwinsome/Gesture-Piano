from dataclasses import dataclass


ZONE_COUNT = 7
NOTE_FREQUENCIES = (262, 294, 330, 349, 392, 440, 494)


@dataclass(frozen=True)
class GesturePianoConfig:
    x_min: int = 5000
    x_max: int = 60000
    z_on: int = 50000
    z_off: int = 58000
    smoothing_alpha: float = 0.25


@dataclass(frozen=True)
class GesturePianoState:
    filtered_x: float = 32767.0
    current_zone: int = -1
    current_frequency: int = 0
    is_active: bool = False


def clamp_x(raw_x: float, config: GesturePianoConfig) -> float:
    return max(config.x_min, min(config.x_max, raw_x))


def smooth_x(previous_x: float, raw_x: int, alpha: float) -> float:
    return previous_x * (1.0 - alpha) + raw_x * alpha


def zone_from_x(raw_x: float, config: GesturePianoConfig) -> int:
    clamped = clamp_x(raw_x, config)
    span = max(1.0, float(config.x_max - config.x_min))
    normalized = (clamped - config.x_min) / span
    zone = int(normalized * ZONE_COUNT)
    return max(0, min(ZONE_COUNT - 1, zone))


def update_state(
    current: GesturePianoState,
    *,
    has_position: bool,
    raw_x: int,
    raw_z: int,
    config: GesturePianoConfig,
) -> GesturePianoState:
    if not has_position:
        return GesturePianoState(filtered_x=current.filtered_x)

    if current.is_active:
        filtered_x = smooth_x(current.filtered_x, raw_x, config.smoothing_alpha)
    else:
        filtered_x = float(raw_x)

    if raw_z >= config.z_off:
        return GesturePianoState(filtered_x=filtered_x)

    if raw_z <= config.z_on:
        zone = zone_from_x(filtered_x, config)
        return GesturePianoState(
            filtered_x=filtered_x,
            current_zone=zone,
            current_frequency=NOTE_FREQUENCIES[zone],
            is_active=True,
        )

    return GesturePianoState(
        filtered_x=filtered_x,
        current_zone=current.current_zone,
        current_frequency=current.current_frequency,
        is_active=current.is_active,
    )
