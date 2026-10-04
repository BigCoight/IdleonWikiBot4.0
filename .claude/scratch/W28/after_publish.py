"""Measure the articles of W28's published modules after the purge. Reads only.

For every article (namespace 0) using each module: level boxes, cost lines,
per-level boxes over tables, fills, errors and leaked braces in its live
render, and whether it is in the gadget's category.

    python .claude/scratch/W28/after_publish.py "Module:UpgradeVault" ...
"""

from __future__ import annotations

import json
import re
import sys

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

GADGET = "Pages_using_gadget_GameCalculator"


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    totals = {"articles": 0, "errors": 0, "leaked": 0, "boxes": 0, "cost lines": 0, "at boxes": 0}
    for module in sys.argv[1:]:
        got = wiki._call({"action": "query", "format": "json", "list": "embeddedin", "eititle": module,
                          "eilimit": "500", "einamespace": "0"})
        for title in [one["title"] for one in got["query"]["embeddedin"]]:
            parsed = wiki._call({"action": "parse", "format": "json", "page": title,
                                 "prop": "text|categories", "disablelimitreport": "1"})["parse"]
            html = parsed["text"]["*"]
            body = re.sub(r"<style[^>]*>.*?</style>", "", html, flags=re.S)
            row = {
                "article": title,
                "errors": html.count('class="error"') + html.count("scribunto-error"),
                "leaked": len(re.findall(r"\{\{|\}\}", body)),
                "boxes": html.count('class="gt-level"'),
                "cost lines": html.count('class="gt-calc-cost"'),
                "at boxes": html.count('class="gt-at '),
                "fills": html.count("gt-per"),
                "gadget": any(one["*"] == GADGET for one in parsed["categories"]),
                "caption": next(iter(re.findall(r"The first \d+ showdowns", html)), None),
            }
            print(json.dumps(row))
            totals["articles"] += 1
            for key in ("errors", "leaked", "boxes", "cost lines", "at boxes"):
                totals[key] += row[key]
    print(json.dumps(totals))


if __name__ == "__main__":
    main()
