"""Part D: the Palette and Superbits as boards of cards, on the sandbox first.

    python .claude/scratch/w13_cards.py [--go]

Dry by default: builds on the live pages and renders the drafts. `--go` writes
Template:GameTable/styles.css, puts `p.cards` in Module:GameTable and
`p.superbitCards` / `p.paletteCards` in Module:Gaming (nothing calls any of
them yet, so no article changes), then draws them on
User:<account>/sandbox/Gaming Cards. A block already live in its previous form
(w13/previous/) is replaced; one not yet live is added before `return p`.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import ROOT, diff, publish, render, replace_once, revision  # noqa: E402, I001
from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

CSS, TABLE, GAMING = "Template:GameTable/styles.css", "Module:GameTable", "Module:Gaming"
SUMMARY = "Cards for Gaming's Superbits and Palette: readable on a phone (not yet used by an article)"
CALLS = [f"{{{{#invoke:Gaming|superbitCards|page={page}}}}}" for page in range(3)] + ["{{#invoke:Gaming|paletteCards}}"]


def inserted(live: str, name: str) -> str:
    """``live`` with the block ``w13/<name>``: as it is, in place of its previous
    form, or before the final ``return p``."""
    block = (HERE / "w13" / name).read_text(encoding="utf-8")
    previous = (HERE / "w13" / "previous" / name).read_text(encoding="utf-8")
    if block in live:
        return live
    if previous in live:
        return replace_once(live, previous, block)
    at = live.rstrip().rfind("return p")
    assert at > 0, "no final return p"
    return live[:at] + block + live[at:]


def main() -> None:
    w = Wiki(DEFAULT_API)
    bases = {title: revision(w, title) for title in (CSS, TABLE, GAMING)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user'] or '(new)'}")
    css = (ROOT / "wiki" / "Template_GameTable_styles.css").read_text(encoding="utf-8")
    print(f"{CSS}: {'unchanged' if (w.read(CSS) or '') == css else 'changes'}")
    live = {title: w.read(title) or "" for title in (TABLE, GAMING)}
    new = {
        TABLE: inserted(live[TABLE], "gametable_cards.lua"),
        GAMING: inserted(live[GAMING], "gaming_cards.lua"),
    }
    for title in new:
        diff(title, live[title], new[title])
    w.log_in(*upload.credentials(None, None))
    lua = ("do local p = require('Module:GameTable')\n"
           + (HERE / "w13" / "gametable_cards.lua").read_text(encoding="utf-8") + "end\n" + new[GAMING])
    draft = Draft(w, GAMING, lua, w.read("Module:Gaming/data.json") or "")
    for call in CALLS:
        text = draft.expand(call)
        print(call, render(w, text, "Gaming"), "cards", text.count('class="gt-card"'),
              "key lines", text.count('class="gt-cards-line"'))
    if "--go" not in sys.argv:
        print("nothing published")
        return
    publish(w, {CSS: css, TABLE: new[TABLE], GAMING: new[GAMING]}, bases, SUMMARY)
    user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
    page = ("The Superbits and the Palette as cards. On a wide screen each keeps its board's shape; "
            "on a phone the cards go two to a row, each labelled with its place.\n")
    for at, name in enumerate(("Superbits", "Duperbits", "Zuperbits")):
        page += f"\n== {name} ==\n{CALLS[at]}\n"
    page += f"\n== Palette ==\n{CALLS[3]}\n"
    w.edit(f"User:{user}/sandbox/Gaming Cards", page, "W13 sandbox: the Superbits and Palette as cards")
    print(f"sandbox saved: User:{user}/sandbox/Gaming Cards")


if __name__ == "__main__":
    main()
