"""
Chapter 11: Organizing Files
Section: shutil, Dry-Run Deletion, os.walk() & zipfile
Exercise: Copy/move files in a temp tree, walk folders, and create a ZIP archive.
"""

import os
import shutil
import tempfile
import zipfile
from pathlib import Path


def run_exercise() -> None:
    root = Path(tempfile.mkdtemp(prefix="atbs_ch11_"))
    try:
        sub = root / "nested"
        sub.mkdir()
        f1 = root / "a.txt"
        f2 = sub / "b.txt"
        f1.write_text("A", encoding="utf-8")
        f2.write_text("B", encoding="utf-8")

        zip_file = root / "bundle.zip"
        with zipfile.ZipFile(zip_file, "w", zipfile.ZIP_DEFLATED) as zf:
            for folder, _, files in os.walk(root):
                for fn in sorted(files):
                    fp = Path(folder) / fn
                    if fp != zip_file:
                        zf.write(fp, arcname=str(fp.relative_to(root)))

        with zipfile.ZipFile(zip_file, "r") as zf:
            print("Archived entries:", zf.namelist())
    finally:
        shutil.rmtree(root)


if __name__ == "__main__":
    run_exercise()
