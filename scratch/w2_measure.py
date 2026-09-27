"""Measure the W2 pages: text size, template calls, and the parser's limit report.

    python scratch/w2_measure.py
"""

from __future__ import annotations

import collections
import re
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
PAGES = ["Sailing", "Changelog/0.1.20/Items", "The Caverns"]

cat = w._call({"action": "query", "format": "json", "list": "categorymembers",
               "cmtitle": "Category:Pages where template include size is exceeded",
               "cmlimit": "500"})
print("category:", [m["title"] for m in cat["query"]["categorymembers"]])

for title in PAGES:
    text = w.read(title) or ""
    calls = collections.Counter(m.strip().split("|")[0].strip()
                                for m in re.findall(r"\{\{\s*([^{}|]+)", text))
    got = w._call({"action": "parse", "format": "json", "page": title,
                   "prop": "limitreportdata|sections", "disablelimitreport": "0"})
    rep = {d["name"]: d.get("0") for d in got["parse"]["limitreportdata"]}
    keep = {k: rep[k] for k in rep if k in (
        "limitreport-postexpandincludesize", "limitreport-templateargumentsize",
        "limitreport-expensivefunctioncount", "limitreport-expansiondepth",
        "scribunto-limitreport-timeusage")}
    print(f"\n{title}: {len(text.encode('utf-8'))} bytes")
    print("  top calls:", calls.most_common(8))
    print("  limits:", {k: (rep[k], next((d.get('1') for d in got['parse']['limitreportdata'] if d['name'] == k), None)) for k in keep})
    print("  sections:", [(s["level"], s["line"]) for s in got["parse"]["sections"] if s["level"] == "2"])
