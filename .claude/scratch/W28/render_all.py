"""Render every article that uses a module and count module errors. Reads only.

    python .claude/scratch/W28/render_all.py "Module:GameTable"
"""

from __future__ import annotations

import json
import sys

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    titles: list[str] = []
    params = {"action": "query", "format": "json", "list": "embeddedin", "eititle": sys.argv[1],
              "eilimit": "500", "einamespace": "0"}
    while True:
        got = wiki._call(params)
        titles += [one["title"] for one in got["query"]["embeddedin"]]
        if "continue" not in got:
            break
        params.update(got["continue"])
    broken, failed = [], []
    for at, title in enumerate(titles, 1):
        try:
            html = wiki._call({"action": "parse", "format": "json", "page": title, "prop": "text",
                               "disablelimitreport": "1"})["parse"]["text"]["*"]
        except WikiError as error:
            failed.append((title, str(error)[:120]))
            continue
        if "scribunto-error" in html:
            broken.append(title)
        if at % 250 == 0:
            print(at, len(titles), len(broken), flush=True)
    print(json.dumps({"pages": len(titles), "module errors": broken, "not parsed": failed}))


if __name__ == "__main__":
    main()
