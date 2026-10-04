"""Read the live text, revid and last editor of each page W28 drafts on, into live/.

Compares each with its local copy under wiki/ (wiki/_pages.json maps titles to
files) and prints whether they match. Reads only.

    python .claude/scratch/W28/fetch_live.py "Module:GameTable" ...
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    pages = {one["title"]: one["file"] for one in json.loads((ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8"))}
    for title in sys.argv[1:]:
        got = wiki._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                          "rvprop": "ids|user|content", "rvslots": "main", "rvlimit": "1"})
        rev = next(iter(got["query"]["pages"].values()))["revisions"][0]
        text = rev["slots"]["main"]["*"]
        stem = title.replace(":", "_").replace("/", "_").replace(" ", "_")
        (HERE / "live" / f"{stem}.{rev['revid']}.txt").write_text(text, encoding="utf-8", newline="\n")
        entry = pages.get(title)
        local = ROOT / "wiki" / entry if entry else None
        same = None
        if local and local.is_file():
            same = local.read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n") == text.rstrip("\n")
        print(title, rev["revid"], rev["user"], "local:", local.name if local else None, "same:", same)


if __name__ == "__main__":
    main()
