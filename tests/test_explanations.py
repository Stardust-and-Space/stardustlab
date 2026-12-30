import pytest

from stardustlab.core import add_explanation, explain, topics
from stardustlab.core import explanations
from stardustlab.core.exceptions import ValidationError


@pytest.fixture(autouse=True)
def restore_explanations():
    saved = dict(explanations._EXPLANATIONS)
    yield
    explanations._EXPLANATIONS.clear()
    explanations._EXPLANATIONS.update(saved)


def test_every_topic_has_text():
    assert topics()
    assert all(explain(topic).strip() for topic in topics())


def test_topics_are_sorted():
    assert list(topics()) == sorted(topics())


def test_add_explanation():
    add_explanation("nebula", "A cloud of gas and dust.")
    assert explain("nebula") == "A cloud of gas and dust."
    assert "nebula" in topics()


def test_unknown_topic_raises():
    with pytest.raises(ValidationError):
        explain("warp drive")
