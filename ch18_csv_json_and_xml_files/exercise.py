"""
Chapter 18: CSV, JSON, and XML Files
Section: csv, json & xml.etree.ElementTree Serialization
Exercise: Serialize and parse CSV, JSON, and XML data cleanly.
"""

import csv
import io
import json
import xml.etree.ElementTree as ET


def run_exercise() -> None:
    sio = io.StringIO()
    w = csv.writer(sio)
    w.writerow(["Item", "Qty"])
    w.writerow(["Apples", 73])
    sio.seek(0)
    rows = list(csv.reader(sio))

    parsed_json = json.loads(json.dumps({"fruit": "Apples", "qty": 73}))
    root_el = ET.fromstring("<order><qty>73</qty></order>")
    qty_el = root_el.find("qty")
    print("CSV:", rows, "| JSON:", parsed_json, "| XML qty:", qty_el.text if qty_el is not None else None)


if __name__ == "__main__":
    run_exercise()
