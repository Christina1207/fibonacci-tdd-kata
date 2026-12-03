import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo
    import pytest


@app.function
def fibonacci(n: int) -> int:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


@app.cell
def _():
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
    def test_fibonacci_valid_inputs(n, expected):
        assert fibonacci(n) == expected


    def test_fibonacci_invalid_inputs():
        with pytest.raises(ValueError):
            fibonacci(-1)
        with pytest.raises(TypeError):
            fibonacci(3.5)

    return


if __name__ == "__main__":
    app.run()
