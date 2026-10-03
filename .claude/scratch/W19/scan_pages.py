"""Scans the rendered articles that use the given modules: errors, leaked
braces, <BAD NUMBER>, 1 in INF, pictures hidden on number cards.

    scan_pages.py <Module>...
"""

import re
import sys

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

w = Wiki(DEFAULT_API)
pages = set()
for module in sys.argv[1:]:
    cont = {}
    while True:
        got = w._call({"action": "query", "list": "embeddedin", "eititle": f"Module:{module}", "eilimit": "500",
                       "einamespace": "0", **cont})
        pages |= {p["title"] for p in got["query"]["embeddedin"]}
        if "continue" not in got:
            break
        cont = got["continue"]
found, tables = [], 0
for page in sorted(pages):
    h = w._call({"action": "parse", "page": page, "prop": "text"})["parse"]["text"]["*"]
    h = re.sub(r"<style[^>]*>.*?</style>", "", h, flags=re.S)
    tables += h.count("gt-table")
    hits = {"errors": h.count('class="error') + h.count("scribunto-error"), "leaks": len(re.findall(r"\{\{|\}\}", h)),
            "bad": h.count("BAD NUMBER"), "inf": h.count("1 in INF"), "hidden pictures": h.count("gt-img gt-none")}
    hits = {k: v for k, v in hits.items() if v}
    if hits:
        found.append((page, hits))
print(f"{len(pages)} pages, {tables} GameTable tables, {len(found)} with a finding")
for one in found:
    print(" ", one)
