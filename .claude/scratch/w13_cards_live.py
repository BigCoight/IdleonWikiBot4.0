"""Part D: the Gaming article's Superbits and Palette drawn as boards of cards.

    python .claude/scratch/w13_cards_live.py [--go]

Dry by default: builds on the live Module:Gaming and renders the article's
calls from the draft. `--go` makes `p.superbits` and `p.palette` the board
versions (the article's calls are unchanged; `p.superbitCards` and
`p.paletteCards` are folded into them), points the cards sandbox at the new
names, purges Gaming and checks its render.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import BAD, diff, publish, render, replace_once, revision  # noqa: E402, I001
from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

GAMING, ARTICLE = "Module:Gaming", "Gaming"
SUMMARY = "Superbits and Palette as boards: the game's shape on every screen, a numbered key on a phone"
OLD_HEAD = """-- p.superbits  one page of Superbits as the screen lays it out (page=0, 1, 2)
-- p.palette    the Palette board, colour by colour as the screen lays it out
"""
NEW_HEAD = """-- p.superbits  one page of Superbits as the screen lays it out (page=0, 1, 2)
-- p.palette    the Palette board, colour by colour as the screen lays it out
--
-- Both are boards (Module:GameTable's p.cards): the game's shape on every
-- screen, full text on a wide one, numbered tiles and a key on a phone.
"""
OLD_FIRST = "-- One page of Superbits: rows of upgrades, each a name and bonus beside its cost.\n"
CARDS_FIRST = "-- One page of Superbits as a board of cards:"


def switched(live: str) -> str:
    """``live`` with the table versions removed and the board versions renamed to them."""
    text = replace_once(live, OLD_HEAD, NEW_HEAD)
    start, end = text.index(OLD_FIRST), text.index(CARDS_FIRST)
    text = text[:start] + text[end:]
    text = replace_once(text, "function p.superbitCards(frame)", "function p.superbits(frame)")
    return replace_once(text, "function p.paletteCards(frame)", "function p.palette(frame)")


def main() -> None:
    w = Wiki(DEFAULT_API)
    w.log_in(*upload.credentials(None, None))
    user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
    sandbox = f"User:{user}/sandbox/Gaming Cards"
    bases = {title: revision(w, title) for title in (GAMING, sandbox)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user']}")
    live = w.read(GAMING) or ""
    new = switched(live)
    diff(GAMING, live, new)
    calls = re.findall(r"\{\{#invoke:Gaming\|[^}]*\}\}", w.read(ARTICLE) or "")
    print("article calls", calls)
    draft = Draft(w, GAMING, new, w.read("Module:Gaming/data.json") or "")
    for call in calls:
        text = draft.expand(call)
        print(call, render(w, text, ARTICLE), "tiles", text.count('class="gt-card-number"'),
              "key lines", text.count('class="gt-cards-line"'))
    page = (w.read(sandbox) or "").replace("|superbitCards|", "|superbits|").replace("|paletteCards}}", "|palette}}")
    if "--go" not in sys.argv:
        print("nothing published")
        return
    publish(w, {GAMING: new}, {GAMING: bases[GAMING]}, SUMMARY)
    if revision(w, sandbox)["revid"] != bases[sandbox]["revid"]:
        raise SystemExit(f"{sandbox} moved")
    w.edit(sandbox, page, "W13 sandbox: the boards under their article names")
    w._call({"action": "purge", "format": "json", "titles": ARTICLE}, post=True)
    html = w._call({"action": "parse", "format": "json", "page": ARTICLE, "prop": "text"})["parse"]["text"]["*"]
    print(ARTICLE, {name: html.count(mark) for name, mark in BAD.items()},
          "tiles", html.count('class="gt-card-number"'), "key lines", html.count('class="gt-cards-line"'),
          "style tags", html.count("<style"))


if __name__ == "__main__":
    main()
