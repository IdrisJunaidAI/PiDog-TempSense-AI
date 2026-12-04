"""Reject invalid or unstable surface observations; not clinical calibration."""
from dataclasses import dataclass
from statistics import median
from .sensor import InfraredSample


@dataclass(frozen=True)
class Reading:
    status: str
    surface_c: float | None
    ambient_c: float | None
    spread_c: float | None
    count: int
    reason: str = ""


def validate(samples: list[InfraredSample], *, max_spread_c: float = 0.5) -> Reading:
    if len(samples) < 5:
        return Reading("REPEAT", None, None, None, len(samples), "Insufficient samples")
    surfaces = [s.surface_c for s in samples]
    ambient = [s.ambient_c for s in samples]
    if any(not (0 <= v <= 80) for v in surfaces) or any(not (-10 <= v <= 60) for v in ambient):
        return Reading("REPEAT", None, None, None, len(samples), "Out of plausible test range")
    spread = max(surfaces) - min(surfaces)
    if spread > max_spread_c:
        return Reading("REPEAT", None, round(median(ambient), 2), round(spread, 2),
                       len(samples), "Unstable infrared surface readings")
    return Reading("VALID_SURFACE_READING", round(median(surfaces), 2),
                   round(median(ambient), 2), round(spread, 2), len(samples))
