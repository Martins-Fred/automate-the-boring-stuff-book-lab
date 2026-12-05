"""
Chapter 10: Reading and Writing Files
Section: pathlib.Path, File I/O & shelve Persistence
Exercise: Build Path objects, write/read temp files, and persist via shelve.
"""

import shelve
import shutil
import tempfile
from pathlib import Path


def run_exercise() -> None:
    p = Path("spam") / "bacon" / "eggs"
    root = Path(tempfile.mkdtemp(prefix="atbs_ch10_"))
    try:
        txt = root / "sample.txt"
        txt.write_text("Hello file\n", encoding="utf-8")
        shelf_base = root / "shelf_store"
        with shelve.open(str(shelf_base)) as db:
            db["items"] = ["one", "two"]
        with shelve.open(str(shelf_base)) as db:
            print("Path:", p, "| Text:", txt.read_text(encoding="utf-8").strip(), "| Shelf:", db["items"])
    finally:
        shutil.rmtree(root)


if __name__ == "__main__":
    run_exercise()
