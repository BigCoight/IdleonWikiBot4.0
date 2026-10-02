"""Republish Module:Item/data.json with the item bonus slots' spaces restored.

Dry by default: builds the page on 1.22, diffs its rows against the live page's
parsed rows, and refuses if anything differs beyond `misc1`/`misc2`. `--go`
saves it revision-guarded and null-edits the four
`Data:Item` pages that store it.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.item import item_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

TITLE = "Module:Item/data.json"
SECTIONS = Path(r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections")
ALLOWED = {"misc1", "misc2"}
STORES = [f"Data:Item {n}" for n in range(1, 5)]
SUMMARY = "Item bonus slots: the space the game's leading _ stands for"


def revid(w: Wiki) -> dict:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def main() -> None:
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    base = revid(w)
    live_text = w.read(TITLE) or ""
    live = json.loads(live_text)
    print("last editor:", base["user"], "revid", base["revid"],
          "| live from", live["_generated"]["from"])
    page = item_data(Source.for_version(Version("1.22", SECTIONS)), "1.22")
    new = json.loads(page.text)
    old_rows = {row["internalName"]: row for row in live["items"]}
    new_rows = {row["internalName"]: row for row in new["items"]}
    assert old_rows.keys() == new_rows.keys(), "the item set differs"
    changed, beyond = [], []
    for key, row in new_rows.items():
        for field in sorted(row.keys() | old_rows[key].keys()):
            before, after = old_rows[key].get(field), row.get(field)
            if before != after:
                (changed if field in ALLOWED else beyond).append((key, field, before, after))
    for one in changed:
        print("  ", *one)
    print(f"{len(changed)} value(s) change; {len(beyond)} outside {sorted(ALLOWED)}")
    if beyond:
        for one in beyond[:20]:
            print(" BEYOND", *one)
        raise SystemExit("refused: rows differ beyond the bonus slots")
    if not go:
        print("dry run: nothing saved")
        return
    w.log_in(*upload.credentials(None, None))
    if revid(w)["revid"] != base["revid"]:
        raise SystemExit(f"{TITLE} moved")
    w.edit(TITLE, page.text, SUMMARY)
    for store in STORES:
        print(store, "null-edited" if w.null_edit(store, SUMMARY) else "NOT null-edited")
    print("saved")


if __name__ == "__main__":
    main()
