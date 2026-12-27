import pytest

from fibonacci_tdd_kata.core import fibonacci


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (5, 5),
        (10, 55),
    ],
)
def test_fibonacci_valid_inputs(n: int, expected: int) -> None:
    assert fibonacci(n) == expected


def test_fibonacci_negative_input() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        fibonacci(-1)


@pytest.mark.parametrize("n", [3.5, "3", True])
def test_fibonacci_non_integer_input(n: object) -> None:
    with pytest.raises(TypeError, match="integer"):
        fibonacci(n)


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (100, 354224848179261915075),
        (200, 280571172992510140037611932413038677189525),
        (
            300,
            222232244629420445529739893461909967206666939096499764990979600,
        ),
    ],
)
def test_fibonacci_large_n(n: int, expected: int) -> None:
    assert fibonacci(n) == expected
