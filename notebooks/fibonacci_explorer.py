# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "matplotlib",
#     "fibonacci-tdd-kata",
# ]
#
# [tool.uv.sources]
# fibonacci-tdd-kata = { path = "../dist/fibonacci_tdd_kata-0.1.0-py3-none-any.whl" }
# ///

import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo
    import matplotlib.pyplot as plt

    from fibonacci_tdd_kata import fibonacci


@app.cell
def _():
    mo.md(r"""
    # Fibonacci Explorer

    Explore the Fibonacci sequence interactively.

    Select a range of indices and see the corresponding Fibonacci
    numbers as a list and a chart.

    This notebook imports the `fibonacci` function from the
    `fibonacci_tdd_kata` package. It does not reimplement the algorithm.
    """)
    return


@app.cell
def _():
    start = mo.ui.slider(
        0,
        40,
        value=0,
        label="Range start",
    )

    end = mo.ui.slider(
        0,
        40,
        value=20,
        label="Range end",
    )

    mo.hstack([start, end])
    return end, start


@app.cell
def _(end, start):
    lo, hi = sorted((start.value, end.value))

    indices = list(range(lo, hi + 1))
    values = [fibonacci(n) for n in indices]

    results = list(zip(indices, values))

    results
    return indices, values


@app.cell
def _(indices, values):
    fig, ax = plt.subplots(figsize=(9, 4))

    ax.plot(indices, values, marker="o")

    ax.set_xlabel("n")
    ax.set_ylabel("F(n)")
    ax.set_title("Fibonacci sequence over the selected range")
    ax.grid(True, alpha=0.3)

    fig
    return


if __name__ == "__main__":
    app.run()
