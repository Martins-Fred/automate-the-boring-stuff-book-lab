"""
Chapter 21: Making Graphs and Manipulating Images
Section: RGBA Colors, Box Tuples, Pillow & Matplotlib
Exercise: Compute box dimensions and check optional Pillow/Matplotlib packages.
"""

import importlib.util


def box_wh(box: tuple[int, int, int, int]) -> tuple[int, int]:
    return max(0, box[2] - box[0]), max(0, box[3] - box[1])


def run_exercise() -> None:
    print("Box (3, 1, 9, 6) size:", box_wh((3, 1, 9, 6)))
    print("PIL:", importlib.util.find_spec("PIL") is not None, "| matplotlib:", importlib.util.find_spec("matplotlib") is not None)


if __name__ == "__main__":
    run_exercise()
