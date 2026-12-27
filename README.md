# Fibonacci TDD Kata

A Python implementation of the Fibonacci sequence, developed using **Test-Driven Development (TDD)** and organized as a structured, installable Python project.

## Features

- Fibonacci calculation using an efficient fast-doubling algorithm.
- Automated tests with `pytest`.
- Code quality checks using Ruff and mypy.
- Command-line interface.
- Interactive Fibonacci explorer built with Marimo.
- Automated testing and deployment using GitHub Actions.

## Project Structure

```text
fibonacci-tdd-kata/
├── .github/workflows/   # CI/CD workflows
├── notebooks/           # TDD history and interactive explorer
├── src/
│   └── fibonacci_tdd_kata/
│       ├── __init__.py
│       ├── core.py
│       └── cli.py
├── tests/               # Automated tests
├── pyproject.toml
├── README.md
└── uv.lock
```

## Installation

Requires Python 3.11 or later and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Christina1207/fibonacci-tdd-kata.git
cd fibonacci-tdd-kata
uv sync --all-groups
```

## Usage

### Python API

```python
from fibonacci_tdd_kata import fibonacci

print(fibonacci(10))  # 55
```

### Command Line

Calculate a single Fibonacci number:

```bash
uv run fibonacci-kata 10
```

Print a range of Fibonacci numbers:

```bash
uv run fibonacci-kata --start 0 --end 10
```

## Interactive Explorer

Explore Fibonacci numbers through an interactive Marimo notebook:

[Open the Fibonacci Explorer](https://christina1207.github.io/fibonacci-tdd-kata/)

## Development

Run the tests and quality checks:

```bash
uv run pytest --cov=src --cov-report=term-missing
uv run ruff check .
uv run ruff format --check .
uv run mypy src
```

Build the package:

```bash
uv build
```

## Continuous Integration and Deployment

GitHub Actions automates:

- Testing across supported Python versions.
- Formatting, linting, and type checking.
- Test coverage verification.
- Deployment of the interactive explorer to GitHub Pages.

## License

This project is licensed under the MIT License.