import pytest

matplotlib = pytest.importorskip("matplotlib")
matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402

from stardustlab.core.exceptions import ValidationError  # noqa: E402
from stardustlab.data import load  # noqa: E402
from stardustlab.see import (  # noqa: E402
    fold, histogram, hr_diagram, light_curve, plot_orbits, sky_map)


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


@pytest.mark.parametrize("draw", [hr_diagram, sky_map, plot_orbits])
@pytest.mark.parametrize("theme", ["dark", "light"])
def test_charts_are_drawn(draw, theme):
    figure, axes = draw(theme=theme)
    assert axes in figure.axes
    assert axes.get_title()


def test_hr_diagram_puts_bright_stars_on_top():
    _, axes = hr_diagram()
    assert axes.yaxis_inverted()


def test_histogram():
    _, axes = histogram(load("exoplanets"), "period", log=True)
    assert axes.get_xlabel() == "log10(period)"


def test_fold():
    assert fold([0, 1, 2], period=2) == pytest.approx([0.0, -0.5, 0.0])


def test_light_curve():
    _, axes = light_curve([0, 1, 2], [1.0, 0.99, 1.0], period=2)
    assert axes.get_title() == "Folded light curve"


def test_light_curve_needs_matching_lengths():
    with pytest.raises(ValidationError):
        light_curve([0, 1], [1.0])


def test_unknown_theme_raises():
    with pytest.raises(ValidationError):
        hr_diagram(theme="pink")
