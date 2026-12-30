import pytest

from stardustlab.core.exceptions import ValidationError
from stardustlab.explore import (
    brightest_stars, find_star, get_planet, list_planets,
    nearest_exoplanets, stars_in_constellation)


def test_planets_are_listed_from_the_sun():
    assert list_planets()[:4] == ["Mercury", "Venus", "Earth", "Mars"]


def test_planet_lookup_ignores_case_and_spaces():
    assert get_planet("  eArTh ")["planet"] == "Earth"


def test_unknown_planet_raises():
    with pytest.raises(ValidationError):
        get_planet("Vulcan")


def test_brightest_stars_are_sorted():
    stars = brightest_stars(5)
    magnitudes = [float(s["mag"]) for s in stars]
    assert len(stars) == 5
    assert magnitudes == sorted(magnitudes)
    assert stars[0]["proper"] == "Sirius"


@pytest.mark.parametrize("limit", [0, -1])
def test_limit_must_be_positive(limit):
    with pytest.raises(ValidationError):
        brightest_stars(limit)


def test_find_star():
    assert find_star("vega")["proper"] == "Vega"
    with pytest.raises(ValidationError):
        find_star("")


def test_constellation_filter():
    stars = stars_in_constellation("ori")
    assert stars
    assert all(s["con"] == "Ori" for s in stars)


def test_nearest_exoplanets_are_sorted():
    distances = [float(p["system_distance"]) for p in nearest_exoplanets(5)]
    assert distances == sorted(distances)
