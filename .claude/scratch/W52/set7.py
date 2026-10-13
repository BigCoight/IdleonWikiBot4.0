"""Page set 7: merit-shop rows and a Clamworks row drawn from the game; their notes rows removed.
seed's lore boss, drawn from the game; their notes rows removed.

    python .claude/scratch/W52/set6.py [--go]

The data pages (``Module:Bonuses``, ``Module:Equinox``, ``Module:Farming``) go first, through
``wiki-update --only``, outside this script. Dry: every diff, and each changed list's article
rendered with its list page's draft. --go saves the modules, the list pages and the notes pages,
each on its read revision.
"""

from __future__ import annotations

import argparse
import difflib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.notes import note_calls  # noqa: E402
from render_diff import lines  # noqa: E402
from set1 import apply, revid  # noqa: E402

#: Page: (exact old text, new text), each asserted once.
EDITS: dict[str, list[tuple[str, str]]] = {
    "Template:Skillingbonus/General": [
        ("Card Set Bonus (Mining AFK Gains), Arcade Bonus (Fighting AFK Gains)|notes=",
         "Card Set Bonus (Mining AFK Gains), Arcade Bonus (Fighting AFK Gains), Merit Shop (Fighting AFK Gains)|notes="),
    ],
}
#: Notes page: the rows removed, by table and row.
NOTES: dict[str, list[tuple[str, ...]]] = {
    "Data:Skilling Bonus Notes": [
        ("Library", "Merit Shop Bonus"), ("Divinity EXP", "W5 Merit"), ("OverGrowth", "W6 Merit"),
        ("Gaming EXP", "W5 Merit"), ("Laboratory Connection Range", "W4 Merit Shop"), ("Skill AFK", "AFK Gains Merit"),
        ("Gallery Bonus Multi", "Worker's Comp Lvl 8"),
    ],
    "Data:Crystal Monster Notes": [("Guaranteed Crystal Spawns", "W4 Merit")],
}
#: An article each changed page is rendered on.
ARTICLES = {"Template:Skillingbonus/General": "Choppin"}
SUMMARY = {"Template": "Bonus lists: merit shop rows drawn from the game's data",
           "Module": "The game's own data drawn where a note stood: a dream's talent, a seed's lore boss",
           "Data": "Notes the game's own data now gives removed"}


def note_call(text: str, table: str, row: str) -> str:
    """The exact text of the one TableNote call on ``table`` and ``row``."""
    lines_ = text.split("\n")
    found = [one for one in lines_ if one.startswith("{{TableNote|") and
             (calls := note_calls(one)[0]) and calls[0].args[:2] == (table, row)]
    assert len(found) == 1, (table, row, len(found))
    return found[0]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    drafts = {}
    for title, swaps in EDITS.items():
        base, live = revid(wiki, title), wiki.read(title) or ""
        new = live
        for old, repl in swaps:
            assert new.count(old) == 1, (title, old[:60])
            new = new.replace(old, repl, 1)
        drafts[title] = (base, new, SUMMARY["Module" if title.startswith("Module:") else "Template"])
    for title, rows in NOTES.items():
        base, live = revid(wiki, title), wiki.read(title) or ""
        changes: list[str | tuple[str, str]] = []
        for one in rows:
            call = note_call(live, one[0], one[1])
            if len(one) == 3 and one[2].startswith("{{"):
                # The note moves onto the row the game now draws, keeping only the wiki's own name.
                assert live.count(call) == 1
                live = live.replace(call, one[2], 1)
            elif len(one) == 3:
                changes.append((call[:call.index("|", len("{{TableNote|" + one[0] + "|")) + 1], one[2]))
            else:
                changes.append(call)
        drafts[title] = (base, apply(live, changes), SUMMARY["Data"])
    for title, (base, new, _summary) in drafts.items():
        live = wiki.read(title) or ""
        print(f"== {title} (rev {base['revid']}, last {base['user']})")
        for line in difflib.unified_diff(live.splitlines(), new.splitlines(), lineterm="", n=0):
            if line[:1] in "+-" and not line.startswith(("+++", "---")):
                print("   " + line[:190])
    if not args.go:
        for title, article in ARTICLES.items():
            model = "Scribunto" if title.startswith("Module:") else "wikitext"
            before = wiki._call({"action": "parse", "page": article, "prop": "text"})["parse"]["text"]["*"]
            after = wiki._call({"action": "parse", "page": article, "prop": "text", "templatesandboxtitle": title,
                                "templatesandboxtext": drafts[title][1], "templatesandboxcontentmodel": model},
                               post=True)["parse"]["text"]["*"]
            errors = len(re.findall(r'class="(?:error|scribunto-error)', after))
            diff = [one for one in difflib.ndiff(lines(before), lines(after)) if one[:1] in "-+"]
            print(f"   {article} with {title}: errors {errors}; {len(diff)} lines differ")
            for one in diff[:12]:
                print("      " + one[:160])
        return 0
    wiki.log_in(*upload.credentials(None, None))
    pages = json.loads((ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8"))
    for title, (base, new, summary) in drafts.items():
        if revid(wiki, title)["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, new, summary)
        print(f"saved {title}")
        local = next((one["file"] for one in pages if one["title"] == title), None)
        if local:
            (ROOT / "wiki" / local).write_text(wiki.read(title) or "", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
