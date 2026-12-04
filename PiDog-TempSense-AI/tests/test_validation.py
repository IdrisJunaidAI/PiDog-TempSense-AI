from tempsense.sensor import InfraredSample
from tempsense.validation import validate


def test_valid():
    readings = [InfraredSample(35.6, 23.0) for _ in range(10)]
    result = validate(readings)
    assert result.status == "VALID_SURFACE_READING"
    assert result.surface_c == 35.6


def test_unstable_rejected():
    readings = [InfraredSample(35.6, 23.0) for _ in range(9)]
    readings.append(InfraredSample(37.0, 23.0))
    assert validate(readings).status == "REPEAT"


def test_too_few():
    assert validate([InfraredSample(36, 23)]).status == "REPEAT"
