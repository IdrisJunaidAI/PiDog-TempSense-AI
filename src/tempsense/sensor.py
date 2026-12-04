"""MLX90614 infrared sensor adapter with injectable bus for testing."""
from dataclasses import dataclass
from typing import Protocol

AMBIENT_REGISTER = 0x06
OBJECT_REGISTER = 0x07


class Bus(Protocol):
    def read_word_data(self, address: int, register: int) -> int: ...
    def close(self) -> None: ...


@dataclass(frozen=True)
class InfraredSample:
    surface_c: float
    ambient_c: float


def decode_mlx90614(raw: int) -> float:
    """Decode standard MLX90614 RAM temperature reading, 0.02 K/LSB."""
    if not isinstance(raw, int) or raw < 0 or raw > 0xFFFF or (raw & 0x8000):
        raise ValueError("Invalid MLX90614 temperature word")
    return (raw & 0x7FFF) * 0.02 - 273.15


class MLX90614:
    def __init__(self, bus: Bus, address: int = 0x5A):
        if not 0x03 <= address <= 0x77:
            raise ValueError("Unsupported I2C address")
        self.bus, self.address = bus, address

    def read(self) -> InfraredSample:
        ambient = decode_mlx90614(self.bus.read_word_data(self.address, AMBIENT_REGISTER))
        surface = decode_mlx90614(self.bus.read_word_data(self.address, OBJECT_REGISTER))
        if not (-40 <= ambient <= 125) or not (-40 <= surface <= 125):
            raise ValueError("Out of configured prototype measurement range")
        return InfraredSample(surface_c=surface, ambient_c=ambient)


class LinuxSensor:
    """Context manager creating an SMBus only on supported hardware."""
    def __init__(self, bus_number: int = 1, address: int = 0x5A):
        self.bus_number, self.address = bus_number, address
        self.bus = None

    def __enter__(self):
        from smbus2 import SMBus
        self.bus = SMBus(self.bus_number)
        return MLX90614(self.bus, self.address)

    def __exit__(self, *_):
        if self.bus is not None:
            self.bus.close()
