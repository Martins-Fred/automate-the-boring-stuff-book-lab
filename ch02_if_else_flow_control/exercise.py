"""
Chapter 2: if-else and Flow Control
Section: Booleans, Comparisons, Flow Control & Truthy/Falsey Values
Exercise: Evaluate boolean logic and branch cleanly with if/elif/else.
"""


def classify_spam(spam: int) -> str:
    if spam == 1:
        return "Hello"
    elif spam == 2:
        return "Howdy"
    else:
        return "Greetings!"


def run_exercise() -> None:
    for code in (1, 2, 9):
        print(f"spam={code} -> {classify_spam(code)}")


if __name__ == "__main__":
    run_exercise()
