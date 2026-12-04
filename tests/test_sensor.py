from tempsense.sensor import decode_mlx90614, MLX90614


class FakeBus:
    def read_word_data(self, address, register):
        return 15000 if register == 0x06 else 15400


def test_decode():
    assert round(decode_mlx90614(15000), 2) == 26.85


def test_sensor_registers():
    reading = MLX90614(FakeBus()).read()
    assert round(reading.surface_c, 2) == 34.85


def test_invalid_bit():
    import pytest
    with pytest.raises(ValueError):
        decode_mlx90614(0x8000)
