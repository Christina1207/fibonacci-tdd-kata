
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
