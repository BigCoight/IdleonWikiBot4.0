"""W11: the Worlds contents box beside the page, and maps that scale.

Creates Template:AreaMapDisplay/styles.css, replaces Module:AreaMapDisplay with the
draft (its revision guarded), removes Worlds' clearing line (asserted once, on the
live text, revision guarded), then purges every page that uses the module.

    python .claude/scratch/w11_toc.py          dry run
    python .claude/scratch/w11_toc.py --go     write
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

CLEAR = ("<div style=\"clear:both;\"/><!-- This is so that the Blunder Hills banner doesn't have "
         "it's border stretched up.\n-->")
SUMMARY = "W11: the maps scale to the space they have, and the world banners sit beside the contents box"
w = Wiki(DEFAULT_API)


def revision(title: str) -> dict | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return None if "missing" in page else page["revisions"][0]


def embedded(title: str) -> list[str]:
    got = w._call({"action": "query", "format": "json", "list": "embeddedin", "eititle": title,
                   "eilimit": "500"})
    return [one["title"] for one in got["query"]["embeddedin"]]


def main() -> None:
    styles = pathlib.Path("wiki/Template_AreaMapDisplay_styles.css").read_text(encoding="utf-8")
    module = pathlib.Path("wiki/Module_AreaMapDisplay.lua").read_text(encoding="utf-8")
    worlds = w.read("Worlds") or ""
    if worlds.count(CLEAR) != 1:
        raise SystemExit("Worlds' clearing line is not there once")
    plan = [
        ("Template:AreaMapDisplay/styles.css", styles, "sanitized-css", None),
        ("Module:AreaMapDisplay", module, "", revision("Module:AreaMapDisplay")),
        ("Worlds", worlds.replace(CLEAR, ""), "", revision("Worlds")),
    ]
    if plan[0][3] is None and revision(plan[0][0]):
        raise SystemExit(f"{plan[0][0]} exists")
    for title, text, _, base in plan:
        print(f"{title}: {'new' if base is None else f'revision {base['revid']} by {base['user']}'}, "
              f"{len(text.encode()):,} bytes")
    if "--go" not in sys.argv:
        return
    w.log_in(*upload.credentials(None, None))
    for title, text, model, base in plan:
        now = revision(title)
        if (now or {}).get("revid") != (base or {}).get("revid"):
            raise SystemExit(f"{title} moved since it was read; stopped")
        w.edit(title, text, SUMMARY, content_model=model)
        print(f"saved {title}")
    titles = sorted(set(embedded("Module:AreaMapDisplay")) | {"Worlds", "Star Signs"})
    for at in range(0, len(titles), 20):
        w._call({"action": "purge", "format": "json", "titles": "|".join(titles[at:at + 20])}, post=True)
    print(f"purged {len(titles)} pages")


if __name__ == "__main__":
    main()
