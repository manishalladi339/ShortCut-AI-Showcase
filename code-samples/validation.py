from dataclasses import dataclass
import math


@dataclass(frozen=True)
class ClipWindow:
    start: float
    end: float


def validate_window(window: ClipWindow, duration: float) -> ClipWindow:
    values = (window.start, window.end, duration)
    if not all(math.isfinite(value) for value in values):
        raise ValueError('Times must be finite')
    if not 0 <= window.start < window.end <= duration:
        raise ValueError('Clip must lie within the media duration')
    return window
