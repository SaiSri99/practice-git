#!/usr/bin/env python3
"""
basic.py — A tiny collection of basic Python examples:
- printing
- functions
- control flow
- simple class
- command-line argument parsing
Run: python basic.py [name]
"""

import sys
from typing import List


def greet(name: str = "World") -> str:
    """Return a greeting for name."""
    return f"Hello, {name}!"


def add_numbers(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def factorial(n: int) -> int:
    """Return n! (iterative). Raises ValueError for negative n."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


class Counter:
    """A tiny example of a simple class."""

    def __init__(self, start: int = 0) -> None:
        self.value = start

    def increment(self, by: int = 1) -> None:
        self.value += by

    def __repr__(self) -> str:
        return f"Counter(value={self.value})"


def parse_args(argv: List[str]) -> str:
    """Return the first argument as a name, or default to 'World'."""
    return argv[1] if len(argv) > 1 else "World"


def main(argv: List[str]) -> int:
    name = parse_args(argv)
    print(greet(name))

    # simple math
    print("2 + 3 =", add_numbers(2, 3))

    # factorial examples
    for i in range(6):
        print(f"{i}! =", factorial(i))

    # class usage
    c = Counter()
    print("Initial", c)
    c.increment()
    c.increment(4)
    print("After increments", c)

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))