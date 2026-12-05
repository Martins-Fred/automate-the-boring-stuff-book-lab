"""
Chapter 15: Google Sheets
Section: EZSheets Setup, Spreadsheet IDs & A1 Coordinates
Exercise: Extract sheet IDs from URLs and map column indices to A1 letters.
"""

import importlib.util
import re
from typing import Optional


def parse_sheet_id(url: str) -> Optional[str]:
    match = re.search(r"/spreadsheets/d/([a-zA-Z0-9-_]+)", url)
    return match.group(1) if match else None


def index_to_col(idx: int) -> str:
    letters: list[str] = []
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        letters.append(chr(ord("A") + rem))
    return "".join(reversed(letters))


def run_exercise() -> None:
    url = "https://docs.google.com/spreadsheets/d/EXAMPLE_SHEET_ID_1234567890/edit"
    print("Sheet ID:", parse_sheet_id(url), "| Col 28:", index_to_col(28), "| ezsheets:", importlib.util.find_spec("ezsheets") is not None)


if __name__ == "__main__":
    run_exercise()
