"""
Chapter 3: Loops
Section: while, for, range(), break, continue & Modules
Exercise: Sum positive numbers until zero, skipping negatives, and use range().
"""

import math
import random


def sum_until_zero(values: list[int]) -> int:
    total = 0
    idx = 0
    while idx < len(values):
        val = values[idx]
        idx += 1
        if val < 0:
            continue
        if val == 0:
            break
        total += val
    return total


def run_exercise() -> None:
    rng = random.Random(42)
    print("Sum until zero:", sum_until_zero([5, -3, 10, 0, 99]))
    print("Gauss 1..100:", sum(range(1, 101)), "| Pick:", rng.randint(1, 10), "| sqrt(144):", math.sqrt(144))


if __name__ == "__main__":
    run_exercise()
