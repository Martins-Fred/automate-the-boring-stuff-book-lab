"""
Chapter 13: Web Scraping
Section: URLs, webbrowser, requests, BeautifulSoup & Browser Automation
Exercise: Build query URLs safely and check optional requests/bs4 packages.
"""

import importlib.util
from urllib.parse import quote


def make_search_url(base: str, query: str) -> str:
    return f"{base}?query={quote(query)}"


def run_exercise() -> None:
    print("Search URL:", make_search_url("https://www.openstreetmap.org/search", "221B Baker St"))
    print("requests:", importlib.util.find_spec("requests") is not None, "| bs4:", importlib.util.find_spec("bs4") is not None)


if __name__ == "__main__":
    run_exercise()
