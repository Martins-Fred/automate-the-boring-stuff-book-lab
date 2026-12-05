"""
Chapter 23: Controlling the Keyboard and Mouse
Section: PyAutoGUI Coordinates, Fail-Safes, Mouse & Keyboard Plans
Exercise: Clamp screen coordinates and build a deterministic form-entry plan.
"""

import importlib.util


def clamp_screen(x: int, y: int, width: int, height: int) -> tuple[int, int]:
    return max(0, min(x, width - 1)), max(0, min(y, height - 1))


def run_exercise() -> None:
    print("Clamped point:", clamp_screen(-10, 1500, 1920, 1080))
    print("pyautogui installed:", importlib.util.find_spec("pyautogui") is not None)


if __name__ == "__main__":
    run_exercise()
