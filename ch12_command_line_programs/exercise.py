"""
Chapter 12: Designing and Deploying Command Line Programs
Section: sys.argv, Shebang, PATH, Virtual Environments & subprocess
Exercise: Inspect CLI args, PATH entries, venv status, and subprocess output.
"""

import os
import subprocess
import sys


def run_exercise() -> None:
    path_dirs = [d for d in os.environ.get("PATH", "").split(os.pathsep) if d]
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    cp = subprocess.run([sys.executable, "-c", "print('ok')"], capture_output=True, text=True, check=True)
    print(f"PATH dirs={len(path_dirs)} | in_venv={in_venv} | child={cp.stdout.strip()} | argv_len={len(sys.argv)}")


if __name__ == "__main__":
    run_exercise()
