import pytest

from core.statistics import mean, median


def test_mean():
    assert mean([1, 2, 3]) == 2.0
    assert mean([1]) == 1.0


def test_median():
    assert median([3, 1, 2]) == 2.0
    assert median([1, 2, 3, 4]) == 2.5


def test_empty_input_raises():
    with pytest.raises(ValueError):
        mean([])
    with pytest.raises(ValueError):
        median([])
