import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo
    import pytest


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Fibonacci TDD Kata
    Computes the $n$-th Fibonacci number $F(n)$ where $F(0)=0$, $F(1)=1$, and $F(n)=F(n-1)+F(n-2)$.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Performance Optimization: Fast Doubling ($O(\log n)$)
    we refactored fibonacci func to use fast doubling so it only takes O(log n)
    so this approach computes $f(k)$ and $f(K+1)$ recursivly by halving k at every step following this rule:

    $$f(2k) = f(k)\bigl(2f(k+1) - f(k)\bigr)$$
    $$f(2k+1) = f(k)^2 + f(k+1)^2$$

    Instead of stepping one number at a time
    """)
    return


@app.cell
def _():
    from functools import lru_cache

    def fibonacci(n: int) -> int:
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n must be an integer")
        if n < 0:
            raise ValueError("n must be non-negative")

        @lru_cache(maxsize=None)
        def _fib(k: int) -> int:
            if k == 0:
                return 0
            if k <= 2:
                return 1
            half = k >> 1
            a = _fib(half)
            b = _fib(half + 1)
            if k & 1:
                return a * a + b * b
            return a * ((b << 1) - a)

        return _fib(n)

    return (fibonacci,)


@app.cell
def _(fibonacci):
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


@app.cell
def _():
    #input cell
    n_input = mo.ui.number(start=0, stop=10000, step=1, value=10, label="n")
    n_input
    return (n_input,)


@app.cell
def _(fibonacci, n_input):
    # Widget display cell
    mo.md(f"`fibonacci({n_input.value})` = **{fibonacci(n_input.value)}**")
    return


@app.cell
def _(fibonacci):
    #testing fibonacci for big n
    def test_fibonacci_large_n():
        assert fibonacci(100) == 354224848179261915075

        assert fibonacci(200) == (280571172992510140037611932413038677189525)

        assert fibonacci(300) == (222232244629420445529739893461909967206666939096499764990979600)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
