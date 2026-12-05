"""
Chapter 7: Dictionaries and Structuring Data
Section: setdefault(), Inventory Merging & Chess Board Validation
Exercise: Count characters with setdefault() and merge inventory items.
"""


def char_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for ch in text:
        counts.setdefault(ch, 0)
        counts[ch] += 1
    return counts


def run_exercise() -> None:
    inv = {"gold coin": 42, "rope": 1}
    for loot in ["gold coin", "ruby", "gold coin"]:
        inv[loot] = inv.get(loot, 0) + 1
    print("Counts:", char_counts("abbccc"), "| Inventory:", inv)


if __name__ == "__main__":
    run_exercise()
