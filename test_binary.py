"""Tests for the binary conversion module."""

import pytest
from binary import to_binary


@pytest.mark.parametrize(
    "number, expected",
    [(0, "0"), (1, "1"), (2, "10"), (5, "101"), (10, "1010"), (100, "1100100")],
)
def test_conversion_correctness(number, expected):
    """Test that numbers are converted to binary correctly."""
    assert to_binary(number) == expected


@pytest.mark.parametrize("number", [-1, -50, 101, 200])
def test_out_of_range_raises(number):
    """Test that numbers outside 0-100 raise ValueError."""
    with pytest.raises(ValueError):
        to_binary(number)


@pytest.mark.parametrize("number", [1.5, 3.14, 0.1, 50.0])
def test_non_natural_raises(number):
    """Test that non-integer numbers raise TypeError."""
    with pytest.raises(TypeError):
        to_binary(number)
