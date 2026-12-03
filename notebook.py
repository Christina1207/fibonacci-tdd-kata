import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pytest

    return (pytest,)


@app.function
def fibonacci(n: int) -> int:
    pass


@app.cell
def _(pytest):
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
    def test_fibonacci_valid_inputs(fibonacci, n, expected):
        assert fibonacci(n) == expected


    def test_fibonacci_invalid_inputs(fibonacci):
        with pytest.raises(ValueError):
            fibonacci(-1)
        with pytest.raises(TypeError):
            fibonacci(3.5)

    return


if __name__ == "__main__":
    app.run()
