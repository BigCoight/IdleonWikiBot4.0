"""Page set 6: bonus-list rows only an inline rule reads, the Equinox dream's talent and the Medal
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
    "Template:Skillingbonus/Alchemy": [
        ("S-M-R-T, Make or Break|notes=", "S-M-R-T, Make or Break, Changing the Code|notes="),
    ],
    "Template:Skillingbonus/Construction": [
        ("{{BonusModifiers|title=Shrines|stat=Shrine EXP|",
         "{{BonusModifiers|title=Shrines|stat=Shrine EXP, Shrine EXP When Moved, Shrine EXP Away From Its Map|"),
    ],
    "Template:Skillingbonus/Cooking": [
        ("Diamond Chef, Spice Stamp, Spook Pint|notes=", "Diamond Chef, Spice Stamp, Spook Pint, Richelin Kitchen|notes="),
    ],
    "Template:Skillingbonus/Smithing": [
        ("{{BonusModifiers|title=Crafting|notes=", "{{BonusModifiers|title=Crafting|stat=Crafted Item Stats|notes="),
    ],
    "Template:Skillingbonus/Worship": [
        ("{{BonusModifiers|title=Worship Tower Defense|notes=",
         "{{BonusModifiers|title=Worship Tower Defense|stat=Worship Totem HP, Worship Tower Defence Starting Points|"
         "notes="),
    ],
    "Template:Skillingbonus/General": [
        ("The Big Comatose, The OG Skiller (Bonus 1)|notes=",
         "The Big Comatose, The OG Skiller (Bonus 1), Card Set Bonus (Mining AFK Gains), "
         "Arcade Bonus (Fighting AFK Gains)|notes="),
    ],
    "Module:Equinox": [
        ("        { kind = 'text', head = 'Upgrade/Unlock', id = 'reward', field = 'reward' },\n    },\n}\n\n"
         "layout.nightmares",
         "        {\n            kind = 'text', head = 'Upgrade/Unlock', id = 'reward', field = 'reward',\n"
         "            -- The talent a dream's cloud opens, where it opens one.\n"
         "            ['then'] = { { kind = 'plain', field = 'talent', before = ': ' } },\n        },\n    },\n}\n\n"
         "layout.nightmares"),
    ],
    "Module:Farming": [
        ("            note = (one.level or 0) > 1 and ('Requires Farming Lv. ' .. T.amount(one.level)) or "
         "'Initially unlocked',",
         "            note = ((one.level or 0) > 1 and ('Requires Farming Lv. ' .. T.amount(one.level)) or "
         "'Initially unlocked')\n"
         "                -- The Spelunking lore boss a seed also waits on (Medal seeds).\n"
         "                .. (one.lore and (' and defeating ' .. (one.lore.boss and (one.lore.boss .. ', ') or '')"
         " .. 'the ' .. one.lore.tunnel .. ' Lore Boss in [[Spelunking#Lore Bosses|Spelunking]]') or ''),"),
    ],
}
#: Notes page: the rows removed, by table and row, and single arguments as (table, row, argument).
NOTES: dict[str, list[tuple[str, ...]]] = {
    "Data:Skilling Bonus Notes": [
        ("Bubble Cauldrons", "Changing the Code Bribe"), ("Shrines", "Shrine Collective Bargaining Agreement"),
        ("Shrines", "Shrine World Order Bill"), ("Printer and Samples", "W3 Merit Shop"),
        ("Cooking New Recipe Speed", "Richelin Kitchen"), ("Cooking Speed", "Richelin Kitchen"),
        ("Skill AFK", "Hard Resources Set", "{{TableNote|Skill AFK|Card Set Bonus (Mining AFK Gains)|name=[[File:Hard Resources Cardset.png|36px|link=]] [[Cards#Hard Resources|Hard Resources Set]]}}"),
        ("Skill AFK", "AFK Gains"), ("Artifact Chance", "Fractal Island"),
        ("Crafting", "Godlier Creation"), ("Worship Tower Defense", "Crate of the Creator (Bonus 3)"),
        ("Worship Tower Defense", "Gaming Superbit"), ("Worship Tower Defense", "Gaming Superbit (2)"),
        ("Worship Tower Defense", "Rooted Soul Card"), ("Worship Tower Defense", "Dune Soul Card"),
        ("Worship Tower Defense", "Crab Juice"), ("Worship Tower Defense", "Calcium Carbonate"),
        ("Worship Tower Defense", "Banked Pts Stamp"), ("Worship Tower Defense", "Arcade Gold Ball Shop"),
    ],
    "Data:Coral Reef Notes": [("Daily Coral", "Clamworks 6")],
    "Data:3D Printer Notes": [("Sample Size Bonuses", "W3 Merit Shop")],
    "Data:Equinox Notes": [("dreams", "5")],
    "Data:Farming Notes": [("seeds", "Medal Seed")],
}
#: An article each changed page is rendered on.
ARTICLES = {"Template:Skillingbonus/Alchemy": "Alchemy", "Template:Skillingbonus/Construction": "Construction",
            "Template:Skillingbonus/Cooking": "Cooking", "Template:Skillingbonus/Smithing": "Smithing",
            "Template:Skillingbonus/Worship": "Worship", "Template:Skillingbonus/General": "Choppin",
            "Module:Equinox": "Equinox", "Module:Farming": "Farming"}
SUMMARY = {"Template": "Bonus lists: rows only an inline game rule reads drawn from the game's data",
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
