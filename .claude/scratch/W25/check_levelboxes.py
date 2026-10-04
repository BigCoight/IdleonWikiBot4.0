"""After W25's level boxes were published: purge the articles that print a per-level
fill, one at a time, and check them; then render every page that uses
Module:GameTable and list any with a module error.

    python .claude/scratch/W25/check_levelboxes.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from sandbox_levelboxes import ARTICLES  # noqa: E402

CATEGORY = "Pages_using_gadget_GameCalculator"


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    unpurged = []
    for article in ARTICLES:
        try:
            wiki._call({"action": "purge", "titles": article, "forcelinkupdate": "1"}, post=True)
        except json.JSONDecodeError:
            # The wiki sometimes appends text after the purge's JSON; the purge itself ran.
            unpurged.append(article)
    print("purge answered with extra text:", unpurged)

    total = 0
    for article in ARTICLES:
        got = wiki._call({"action": "parse", "page": article, "prop": "text|categories", "formatversion": "2",
                          "disablelimitreport": "1"})["parse"]
        html = got["text"]
        boxes = html.count('class="gt-level"')
        total += boxes
        errors = html.count('class="error"') + html.count("scribunto-error")
        in_cat = any(c["category"] == CATEGORY for c in got["categories"])
        print(f"{article:32} boxes {boxes:>4} errors {errors} category {in_cat} "
              f"base column {'Base Value / Level' in html}", flush=True)
    print("level boxes", total, flush=True)

    users, cont = [], {}
    while True:
        got = wiki._call({"action": "query", "list": "embeddedin", "eititle": "Module:GameTable", "eilimit": "500",
                          "formatversion": "2", **cont})
        users += [p["title"] for p in got["query"]["embeddedin"]]
        if "continue" not in got:
            break
        cont = got["continue"]
    bad = []
    for title in users:
        html = wiki._call({"action": "parse", "page": title, "prop": "text", "formatversion": "2",
                           "disablelimitreport": "1"})["parse"]["text"]
        if "scribunto-error" in html:
            bad.append(title)
    print(f"pages using Module:GameTable {len(users)} | with a module error {len(bad)} {bad[:20]}")


if __name__ == "__main__":
    main()
