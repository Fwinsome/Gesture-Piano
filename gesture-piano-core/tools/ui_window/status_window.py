from dataclasses import dataclass

from app_state import ConnectionState, UiAppState, active_zone_label


@dataclass(frozen=True)
class StatusViewModel:
    status_text: str
    status_color: str
    active_zone_text: str


def build_status_view_model(state: UiAppState) -> StatusViewModel:
    if state.connection_state == ConnectionState.CONNECTED:
        status_text = "Connected"
        status_color = "#15803d"
    elif state.connection_state == ConnectionState.CONNECTING:
        status_text = "Connecting..."
        status_color = "#1d4ed8"
    elif state.connection_state == ConnectionState.ERROR:
        suffix = state.error_message or "Unknown bridge error"
        status_text = f"Error: {suffix}"
        status_color = "#b45309"
    else:
        status_text = "Disconnected"
        status_color = "#b42318"

    return StatusViewModel(
        status_text=status_text,
        status_color=status_color,
        active_zone_text=active_zone_label(state.active_zone),
    )


class GestureStatusWindow:
    def __init__(self, *, title: str = "Gesture Piano Monitor") -> None:
        import tkinter as tk

        self._tk = tk
        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry("360x220")

        self.status_var = tk.StringVar(value="Disconnected")
        self.zone_var = tk.StringVar(value="No active zone")

        self.status_label = tk.Label(self.root, textvariable=self.status_var, font=("Helvetica", 16, "bold"))
        self.status_label.pack(pady=(20, 10))

        self.zone_label = tk.Label(self.root, textvariable=self.zone_var, font=("Helvetica", 20))
        self.zone_label.pack(pady=(10, 20))

        self.slider_frame = tk.Frame(self.root)
        self.slider_frame.pack(fill="x", padx=16, pady=(0, 16))

    def apply_state(self, state: UiAppState) -> StatusViewModel:
        view = build_status_view_model(state)
        self.status_var.set(view.status_text)
        self.zone_var.set(view.active_zone_text)
        self.status_label.configure(fg=view.status_color)
        return view
