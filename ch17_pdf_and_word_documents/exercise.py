"""
Chapter 17: PDF and Word Documents
Section: PyPDF & Python-Docx Workflows
Exercise: Clean line-broken words from extracted text and check optional packages.
"""

import importlib.util
import re


def clean_linewraps(text: str) -> str:
    return re.sub(r"([A-Za-z]+)-\s*\n\s*([A-Za-z]+)", r"\1\2", text).strip()


def run_exercise() -> None:
    print("Clean text:", clean_linewraps("re-\ncursion"))
    print("pypdf:", importlib.util.find_spec("pypdf") is not None, "| docx:", importlib.util.find_spec("docx") is not None)


if __name__ == "__main__":
    run_exercise()
