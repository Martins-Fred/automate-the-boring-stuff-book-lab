"""
Run all 24 chapter exercise files in order.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path


def run_all(root: Path) -> tuple[int, int]:
    ok = 0
    err = 0
    for cdir in sorted(p for p in root.iterdir() if p.is_dir() and p.name.startswith("ch")):
        for py_file in sorted(cdir.glob("*.py")):
            spec = importlib.util.spec_from_file_location(f"{cdir.name}.{py_file.stem}", py_file)
            if spec is None or spec.loader is None:
                err += 1
                continue
            mod = importlib.util.module_from_spec(spec)
            try:
                spec.loader.exec_module(mod)
                if hasattr(mod, "run_exercise") and callable(mod.run_exercise):
                    mod.run_exercise()
                    ok += 1
            except Exception as exc:
                print(f"Error in {py_file}: {exc}")
                err += 1
    return ok, err


if __name__ == "__main__":
    passed, failed = run_all(Path(__file__).resolve().parent)
    print(f"Done: {passed} chapter exercise files executed, {failed} errors.")
