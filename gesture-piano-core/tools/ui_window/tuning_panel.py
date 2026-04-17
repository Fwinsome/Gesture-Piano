from dataclasses import dataclass, replace


@dataclass(frozen=True)
class TuningControl:
    key: str
    label: str
    value: int
    minimum: int
    maximum: int


def default_tuning_controls() -> list[TuningControl]:
    return [
        TuningControl("x_min", "Zone Min X", 5000, 0, 30000),
        TuningControl("x_max", "Zone Max X", 60000, 30000, 65535),
        TuningControl("z_on", "Trigger Z On", 50000, 0, 65535),
        TuningControl("z_off", "Release Z Off", 58000, 0, 65535),
    ]


def update_control_values(
    controls: list[TuningControl],
    updates: dict[str, int],
) -> list[TuningControl]:
    updated_controls: list[TuningControl] = []
    for control in controls:
        if control.key in updates:
            updated_controls.append(replace(control, value=updates[control.key]))
        else:
            updated_controls.append(control)
    return updated_controls


class TuningPanel:
    def __init__(self, controls: list[TuningControl] | None = None) -> None:
        self.controls = controls or default_tuning_controls()

    def apply_updates(self, updates: dict[str, int]) -> list[TuningControl]:
        self.controls = update_control_values(self.controls, updates)
        return self.controls
