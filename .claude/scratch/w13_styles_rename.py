"""Part D: the boards' stylesheet under the wiki's name for one, `styles.css`.

    python .claude/scratch/w13_styles_rename.py [--go]

Dry by default: prints the module diff. `--go` moves
Template:GameTable/cards.css to Template:GameTable/styles.css (no redirect),
points Module:GameTable's p.cards at it, purges the pages that load it and
checks their renders.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import BAD, diff, publish, replace_once, revision  # noqa: E402, I001

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OLD, NEW, TABLE = "Template:GameTable/cards.css", "Template:GameTable/styles.css", "Module:GameTable"
SUMMARY = "The boards' stylesheet under the wiki's name for one: Template:GameTable/styles.css"


def main() -> None:
    w = Wiki(DEFAULT_API)
    w.log_in(*upload.credentials(None, None))
    bases = {title: revision(w, title) for title in (OLD, NEW, TABLE)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user'] or '(none)'}")
    if bases[NEW]["revid"]:
        raise SystemExit(f"{NEW} exists")
    live = w.read(TABLE) or ""
    new = replace_once(live, "--- (Template:GameTable/cards.css).", "--- (Template:GameTable/styles.css).")
    new = replace_once(new, "{ src = 'Template:GameTable/cards.css' }", "{ src = 'Template:GameTable/styles.css' }")
    diff(TABLE, live, new)
    users = w._call({"action": "query", "format": "json", "list": "embeddedin", "eititle": OLD,
                     "eilimit": "50"})["query"]["embeddedin"]
    pages = [one["title"] for one in users]
    print("loaded by", pages)
    if "--go" not in sys.argv:
        print("nothing published")
        return
    if revision(w, OLD)["revid"] != bases[OLD]["revid"]:
        raise SystemExit(f"{OLD} moved")
    moved = w._call({"action": "move", "format": "json", "from": OLD, "to": NEW, "reason": SUMMARY,
                     "noredirect": "1", "token": w._token}, post=True)
    print("moved", moved.get("move") or moved)
    publish(w, {TABLE: new}, {TABLE: bases[TABLE]}, SUMMARY)
    w._call({"action": "purge", "format": "json", "titles": "|".join(pages)}, post=True)
    for title in pages:
        html = w._call({"action": "parse", "format": "json", "page": title, "prop": "text"})["parse"]["text"]["*"]
        print(title, {name: html.count(mark) for name, mark in BAD.items()},
              "tiles", html.count('class="gt-card-number"'), "style tags", html.count("<style"),
              "old name", html.count("cards.css"))
    print(OLD, "exists" if revision(w, OLD)["revid"] else "gone")


if __name__ == "__main__":
    main()
