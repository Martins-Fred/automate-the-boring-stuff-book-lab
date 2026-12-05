"""
Chapter 6: Lists
Section: List Methods, enumerate(), random, deepcopy & Comma Code
Exercise: Format a list with comma_code() and clone nested lists safely.
"""

import copy
import random


def comma_code(items: list[str]) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + ", and " + items[-1]


def run_exercise() -> None:
    print(comma_code(["apples", "bananas", "tofu", "cats"]))
    nested = [[1, 2], [3, 4]]
    cloned = copy.deepcopy(nested)
    cloned[0][0] = 99
    rng = random.Random(7)
    print("Original:", nested, "| Cloned:", cloned, "| Choice:", rng.choice(["a", "b", "c"]))


if __name__ == "__main__":
    run_exercise()
