"""
Chapter 8: Strings and Text Editing
Section: Raw Strings, f-Strings, String Methods & Table Printer
Exercise: Align tabular columns dynamically based on longest item per column.
"""


def format_table(columns: list[list[str]]) -> list[str]:
    widths = [max(len(cell) for cell in col) for col in columns]
    output: list[str] = []
    for r in range(len(columns[0])):
        output.append(" ".join(columns[c][r].rjust(widths[c]) for c in range(len(columns))))
    return output


def run_exercise() -> None:
    data = [
        ["apples", "oranges", "cherries", "banana"],
        ["Alice", "Bob", "Carol", "David"],
        ["dogs", "cats", "moose", "goose"],
    ]
    for row in format_table(data):
        print(row)


if __name__ == "__main__":
    run_exercise()
