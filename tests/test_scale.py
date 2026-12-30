import pytest

from stardustlab.core.exceptions import ValidationError
from stardustlab.scale import (
    compare_distances, cosmic_calendar, light_travel_time,
    parallax_to_parsecs, scale_model, travel_time)


def test_sunlight_takes_about_499_seconds():
    result = light_travel_time(1, "au")
    assert result.unit == "s"
    assert result.value == pytest.approx(499.005, abs=0.001)


def test_parallax():
    result = parallax_to_parsecs(100)
    assert result.value == pytest.approx(10)
    assert result.unit == "pc"
    assert result.notes


def test_compare_distances():
    assert compare_distances(2, "au", 1, "au") == pytest.approx(2)


def test_scale_model():
    assert scale_model({"Earth": 1.0}, metres_per_au=10) == {"Earth": 10.0}


def test_travel_time():
    result = travel_time(1, "au", 1)
    assert result.unit == "yr"
    assert result.value == pytest.approx(4.74, abs=0.01)


def test_cosmic_calendar_ends():
    assert cosmic_calendar(13.8e9) == "01 January 00:00:00"
    assert cosmic_calendar(0) == "31 December 23:59:59"


@pytest.mark.parametrize("call", [
    lambda: light_travel_time(-1),
    lambda: parallax_to_parsecs(0),
    lambda: travel_time(1, "au", 0),
    lambda: cosmic_calendar(20e9),
])
def test_bad_values_raise(call):
    with pytest.raises(ValidationError):
        call()
