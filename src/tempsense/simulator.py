"""Deterministic simulated sensor; never confused with hardware evidence."""
from .sensor import InfraredSample


class SimulatedSensor:
    def __init__(self):
        self.index = 0

    def read(self) -> InfraredSample:
        values = (35.6, 35.62, 35.59, 35.61, 35.60, 35.63, 35.58)
        value = values[self.index % len(values)]
        self.index += 1
        return InfraredSample(surface_c=value, ambient_c=23.7)
