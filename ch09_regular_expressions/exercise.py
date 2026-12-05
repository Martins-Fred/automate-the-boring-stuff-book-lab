"""
Chapter 9: Text Pattern Matching with Regular Expressions
Section: re.compile(), Groups, Quantifiers, findall() & sub()
Exercise: Match phone patterns, compare greedy vs. lazy quantifiers, and redact.
"""

import re


def redact_agents(text: str) -> str:
    pattern = re.compile(r"Agent (\w)\w*", re.IGNORECASE)
    return pattern.sub(r"\1****", text)


def run_exercise() -> None:
    m_greedy = re.compile(r"(Ha){3,5}").search("HaHaHaHaHa")
    m_lazy = re.compile(r"(Ha){3,5}?").search("HaHaHaHaHa")
    assert m_greedy is not None and m_lazy is not None
    print("Greedy:", m_greedy.group(), "| Lazy:", m_lazy.group())
    print("Redacted:", redact_agents("Agent Alice met Agent Bob."))


if __name__ == "__main__":
    run_exercise()
