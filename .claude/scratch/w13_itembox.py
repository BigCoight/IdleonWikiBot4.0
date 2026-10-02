"""Module:ItemBox leaves the Sell Price row out of a card's infobox.

Dry by default: reads the live module, applies the one replacement, renders the
draft for a card and an ordinary item through `scribunto-console` (saves
nothing), and prints the diff. `--go` saves it, revision-guarded, and writes the
saved text back to wiki/Module_ItemBox.lua.
"""

from __future__ import annotations

import difflib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Module:ItemBox"
LOCAL = Path(__file__).resolve().parents[2] / "wiki" / "Module_ItemBox.lua"
OLD = "        { 'Sell Price', price },\n"
NEW = ("        -- A card cannot be sold: its infobox has no Sell Price row.\n"
       "        { 'Sell Price', card and '' or price },\n")
SUMMARY = "No Sell Price row on a card's infobox"


def revid(w: Wiki) -> dict:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def render(w: Wiki, content: str, item: str) -> str:
    """The draft infobox for `item`, an internal name (Frog Card is CardsA2)."""
    # The infobox is a strip marker once preprocessed; the check reads its rows.
    wrapped = "frame:preprocess('<infobox>' .. table.concat(out) .. '</infobox>')"
    assert content.count(wrapped) == 1
    content = content.replace(wrapped, "'<infobox>' .. table.concat(out) .. '</infobox>'")
    token = w._call({"action": "query", "format": "json", "meta": "tokens"})
    question = (f"=p.render(mw.getCurrentFrame():newChild{{title = '{item}', "
                f"args = {{ [[{item}]] }}}})")
    got = w._call({"action": "scribunto-console", "format": "json", "title": TITLE,
                   "content": content, "question": question, "clear": "1",
                   "token": token["query"]["tokens"]["csrftoken"]}, post=True)
    if got.get("type") != "normal":
        raise SystemExit(f"{item}: {got.get('message') or got}")
    return str(got["print"] + got["return"])


def main() -> None:
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    base = revid(w)
    print("last editor:", base["user"], "revid", base["revid"])
    live = w.read(TITLE) or ""
    assert live.count(OLD) == 1, "the Sell Price row is not there exactly once"
    new = live.replace(OLD, NEW, 1)
    sys.stdout.writelines(difflib.unified_diff(
        live.splitlines(True), new.splitlines(True), "live", "new"))
    w.log_in(*upload.credentials(None, None))
    for item, wanted in (("CardsA2", False), ("Copper", True)):
        text = render(w, new, item)
        shown = "Sell Price" in text
        print(f"{item}: Sell Price row {'shown' if shown else 'absent'}; "
              f"errors {text.count('scribunto-error') + text.count('class=\"error\"')}")
        assert shown == wanted, item
    if not go:
        print("dry run: nothing saved")
        return
    if revid(w)["revid"] != base["revid"]:
        raise SystemExit(f"{TITLE} moved")
    w.edit(TITLE, new, SUMMARY)
    LOCAL.write_text(w.read(TITLE) or "", encoding="utf-8", newline="\n")
    print("saved; local copy synced")


if __name__ == "__main__":
    main()
