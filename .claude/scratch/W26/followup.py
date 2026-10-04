"""W26 follow-up from card_check over every live article: the tables still
untitled and the grouped table drawn as nameless cards.

  Module:GameTable/titles.json  keys for tables drawn through templates or on
                                pages the sample sheet did not cover
  Module:GameTable              a table whose first cell is blank on a row (a
                                group continuing the row above) stays a table
  Module:Events                 an empty |caption= is no caption: the shop and
                                prizes defaults stand

    python .claude/scratch/W26/followup.py          plan and diffs (followup.diff)
    python .claude/scratch/W26/followup.py --go     write

Each change is built on the live text, at the revid W26 saved, and refused
if an account other than the bot's edited the page since. Saved text goes
back to its local file.
"""

import difflib
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

GO = "--go" in sys.argv
SUMMARY = "W26: titles for the remaining tables; a grouped table stays a table"
NEW_TITLES = {
    "Arcade|shop": "Gold Ball Shop",
    "SushiStation|sushi": "Sushi",
    "SushiStation|upgrades": "Sushi Upgrades",
    "CardPack|CardPack*": "Card Odds",
}
TEXT_CHANGES = {
    "Module:GameTable": (100332, "Module_GameTable.lua", [(
        """            local s = shownText(row.cells[title])
            if s ~= '' then""",
        """            local s = shownText(row.cells[title])
            -- A row with no name of its own continues the one above: a grouped table.
            if s == '' then return false end
            do""",
    )]),
    "Module:Events": (100337, "Module_Events.lua", [
        ("        caption = frame.args.caption or one.minigame.name or 'Prizes',",
         "        caption = (frame.args.caption or '') ~= '' and frame.args.caption or one.minigame.name or 'Prizes',"),
        ("        caption = frame.args.caption or 'Shop',",
         "        caption = (frame.args.caption or '') ~= '' and frame.args.caption or 'Shop',"),
    ]),
}

w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


plan, diff = [], []
title = "Module:GameTable/titles.json"
now = rev(title)
if now["revid"] != 100330 or now["user"] != "BigCoight":
    raise SystemExit(f"{title} is at {now}; nothing written")
live = json.loads(w.read(title))
added = {k: v for k, v in NEW_TITLES.items() if k not in live}
new_titles = dict(sorted({**live, **added}.items()))
assert {k: v for k, v in new_titles.items() if k not in live} == added and all(new_titles[k] == v for k, v in live.items())
new_text = json.dumps(new_titles, indent="\t", ensure_ascii=False) + "\n"
plan.append((title, now["revid"], new_text, "json", "Module_GameTable_titles.json"))
diff += [f"=== {title} (rev {now['revid']})"] + [f"+ {k}: {v}" for k, v in added.items()] + [""]

for title, (base, local, changes) in TEXT_CHANGES.items():
    now = rev(title)
    if now["revid"] != base or now["user"] != "BigCoight":
        raise SystemExit(f"{title} is at {now}, not {base}; nothing written")
    text = w.read(title)
    new = text
    for old, rep in changes:
        if new.count(old) != 1:
            raise SystemExit(f"{title}: expected one occurrence of\n{old}")
        new = new.replace(old, rep, 1)
    plan.append((title, base, new, "", local))
    diff += [f"=== {title} (rev {base})"]
    diff += difflib.unified_diff(text.splitlines(), new.splitlines(), "live", "new", lineterm="", n=2)
    diff += [""]
(HERE / "followup.diff").write_text("\n".join(diff), encoding="utf-8", newline="\n")
print("\n".join(diff))
if not GO:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
for title, base, new, model, local in plan:
    if rev(title)["revid"] != base:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, new, SUMMARY, content_model=model)
    (ROOT / "wiki" / local).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("written", title, rev(title)["revid"])
