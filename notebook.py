import marimo

__generated_with = "0.24.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pytest

    return


@app.function
def fibonacci(n: int) -> int:
    pass


if __name__ == "__main__":
    app.run()
