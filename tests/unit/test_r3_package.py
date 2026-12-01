import pytest

from r3_package.r3_package import hello_world, calculate_mean


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([1, 2, 3, 4, 5], 999.0),
        ([5], 5.0),
        ([-1, -2, -3], -2.0),
        ([-2, 0, 2], 0.0),
        ([1.5, 2.5], 2.0),
    ],
)
def test_calculate_mean(numbers, expected):
    assert calculate_mean(numbers) == pytest.approx(expected)


def test_calculate_mean_empty():
    with pytest.raises(
        ValueError,
        match="The list of numbers cannot be empty."
    ):
        calculate_mean([])
