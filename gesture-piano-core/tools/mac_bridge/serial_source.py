from dataclasses import dataclass, field
from typing import Callable, Iterable

from protocol_parser import parse_machine_line


@dataclass(frozen=True)
class GesturePortCandidate:
    device: str
    description: str = ""
    manufacturer: str = ""
    probe_lines: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        object.__setattr__(self, "probe_lines", tuple(self.probe_lines))


def _metadata_score(candidate: GesturePortCandidate) -> int:
    haystack = f"{candidate.description} {candidate.manufacturer}".lower()
    score = 0
    if "espressif" in haystack:
        score += 3
    if "jtag" in haystack or "serial" in haystack:
        score += 2
    if "usb" in haystack:
        score += 1
    return score


def _has_valid_probe(candidate: GesturePortCandidate) -> bool:
    return any(parse_machine_line(line) is not None for line in candidate.probe_lines)


def choose_auto_port(candidates: Iterable[GesturePortCandidate]) -> str | None:
    ordered = list(candidates)
    metadata_matches = [
        candidate for candidate in ordered if _metadata_score(candidate) > 0 and _has_valid_probe(candidate)
    ]
    if metadata_matches:
        metadata_matches.sort(key=_metadata_score, reverse=True)
        return metadata_matches[0].device

    for candidate in ordered:
        if _has_valid_probe(candidate):
            return candidate.device
    return None


class AutoSerialSource:
    def __init__(
        self,
        *,
        list_candidates_fn: Callable[[], list[GesturePortCandidate]] | None = None,
    ) -> None:
        self._list_candidates_fn = list_candidates_fn or self._default_candidates

    def discover_port(self) -> str | None:
        return choose_auto_port(self._list_candidates_fn())

    def _default_candidates(self) -> list[GesturePortCandidate]:
        try:
            from serial.tools import list_ports
        except ImportError:
            return []

        return [
            GesturePortCandidate(
                device=port.device,
                description=getattr(port, "description", "") or "",
                manufacturer=getattr(port, "manufacturer", "") or "",
                probe_lines=(),
            )
            for port in list_ports.comports()
        ]
