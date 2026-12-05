"""
Chapter 4: Functions
Section: def, Scope, try/except & Collatz Sequence
Exercise: Implement collatz(number) and guard zero division cleanly.
"""

from typing import Optional


def collatz(number: int) -> int:
    if number % 2 == 0:
        return number // 2
    return 3 * number + 1


def safe_divide(a: float, b: float) -> Optional[float]:
    try:
        return a / b
    except ZeroDivisionError:
        return None


def run_exercise() -> None:
    seq = [3]
    while seq[-1] != 1:
        seq.append(collatz(seq[-1]))
    print("Collatz(3):", seq, "| Safe div zero:", safe_divide(10, 0))


if __name__ == "__main__":
    run_exercise()
