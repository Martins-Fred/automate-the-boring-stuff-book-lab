"""
Chapter 22: Recognizing Text in Images
Section: PyTesseract OCR, Image Preprocessing & Post-Processing
Exercise: Normalize OCR hyphenation breaks and clamp crop bounding boxes.
"""

import importlib.util
import re
import shutil


def clamp_box(box: tuple[int, int, int, int], w: int, h: int) -> tuple[int, int, int, int]:
    return (max(0, box[0]), max(0, box[1]), min(w, box[2]), min(h, box[3]))


def run_exercise() -> None:
    cleaned = re.sub(r"([A-Za-z]+)-\s*\n\s*([A-Za-z]+)", r"\1\2", "pro-\ngrams")
    print("Cleaned:", cleaned, "| Clamped:", clamp_box((-5, 0, 900, 1200), 816, 1088))
    print("pytesseract:", importlib.util.find_spec("pytesseract") is not None, "| tesseract:", shutil.which("tesseract") is not None)


if __name__ == "__main__":
    run_exercise()
