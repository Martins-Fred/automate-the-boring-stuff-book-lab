"""
Chapter 19: Keeping Time, Scheduling Tasks, and Launching Programs
Section: time, datetime, timedelta, strftime, strptime & subprocess
Exercise: Compute time deltas, format timestamps, and check interval due status.
"""

import datetime
import time


def run_exercise() -> None:
    now_ts = time.time()
    start = datetime.datetime(2026, 12, 5, 10, 0, 0)
    end = start + datetime.timedelta(hours=3, minutes=45)
    formatted = end.strftime("%Y-%m-%d %H:%M")
    reparsed = datetime.datetime.strptime(formatted, "%Y-%m-%d %H:%M")
    print("Epoch ok:", now_ts > 0, "| Timestamp:", formatted, "| Equal:", reparsed == end)


if __name__ == "__main__":
    run_exercise()
