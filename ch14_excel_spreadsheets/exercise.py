"""
Chapter 14: Excel Spreadsheets
Section: openpyxl Workbooks, Cells, Formulas & Census Aggregation
Exercise: Aggregate records by state and run openpyxl read/write when installed.
"""

import importlib.util
import shutil
import tempfile
from pathlib import Path


def aggregate_pop(records: list[tuple[str, int]]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for state, pop in records:
        totals[state] = totals.get(state, 0) + pop
    return totals


def run_exercise() -> None:
    print("State totals:", aggregate_pop([("AL", 1923), ("AL", 2140), ("CA", 4510)]))
    if importlib.util.find_spec("openpyxl") is None:
        print("Optional 'openpyxl' not installed.")
        return
    import openpyxl

    root = Path(tempfile.mkdtemp(prefix="atbs_ch14_"))
    try:
        out = root / "sheet.xlsx"
        wb = openpyxl.Workbook()
        ws = wb.active
        assert ws is not None
        ws["A1"] = 5
        ws["A2"] = 10
        ws["A3"] = "=SUM(A1:A2)"
        wb.save(out)
        print("Saved xlsx:", out.exists())
    finally:
        shutil.rmtree(root)


if __name__ == "__main__":
    run_exercise()
