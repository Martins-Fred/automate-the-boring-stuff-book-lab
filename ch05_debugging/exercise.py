"""
Chapter 5: Debugging
Section: Exceptions, Tracebacks, Assertions & logging
Exercise: Validate arguments, format tracebacks, assert invariants, and log.
"""

import logging
import traceback


def box_print(symbol: str, width: int, height: int) -> str:
    if len(symbol) != 1:
        raise ValueError("Symbol must be a single character.")
    lines = [symbol * width]
    for _ in range(max(0, height - 2)):
        lines.append(symbol + (" " * max(0, width - 2)) + symbol)
    if height > 1:
        lines.append(symbol * width)
    return "\n".join(lines)


def run_exercise() -> None:
    print(box_print("*", 5, 4))
    try:
        box_print("**", 5, 4)
    except ValueError:
        print("Traceback lines:", len(traceback.format_exc().splitlines()))
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    logging.info("Chapter 5 debugging exercise ran.")


if __name__ == "__main__":
    run_exercise()
