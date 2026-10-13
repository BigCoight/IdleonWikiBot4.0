"""Page set 5: bonus-list rows drawn from the game by name instead of written in notes.

    python .claude/scratch/W52/set5.py [--go]

A list's notes row whose bonus the data page holds under that name moves into the list's own
``bonuses=``; the notes row is removed. Two notes that only re-spell the game's text go too.
Dry: diffs, and each list's article rendered with its list page's draft (TemplateSandbox).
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
from render_diff import lines  # noqa: E402
from set1 import apply, revid  # noqa: E402

#: List page: (exact old text, new text), each asserted once.
LISTS = {
    "Template:Skillingbonus/Construction": [
        ("{{BonusModifiers|title=Cogs|stat=Cog Build Speed|bonuses=Bubonic Burp|",
         "{{BonusModifiers|title=Cogs|stat=Cog Build Speed|bonuses=Bubonic Burp, Taxidermied Cog Pouches|"),
        ("{{BonusModifiers|title=Library|stat=Library Checkout Speed, Max Book Level|",
         "{{BonusModifiers|title=Library|stat=Library Checkout Speed, Max Book Level|bonuses=Library Double Agent|"),
    ],
    "Template:Skillingbonus/Choppin": [
        ("{{BonusModifiers|title=Choppin Prowess, Multi-Log Chance|stat=Multi-Log Chance|",
         "{{BonusModifiers|title=Choppin Prowess, Multi-Log Chance|stat=Multi-Log Chance|"
         "bonuses=Taped Up Timber (Bonus 2)|"),
    ],
    "Template:Skillingbonus/Mining": [
        ("{{BonusModifiers|title=Mining Prowess, Multi-Ore Chance|stat=Multi-Ore Chance|",
         "{{BonusModifiers|title=Mining Prowess, Multi-Ore Chance|stat=Multi-Ore Chance|"
         "bonuses=Dwarven Supplies (Bonus 2)|"),
    ],
    "3D Printer": [
        ("{{BonusModifiers|title=Sample Output|stat=Printer Output|bonuses=Wired In}}",
         "{{BonusModifiers|title=Sample Output|stat=Printer Output|bonuses=Wired In, Harriep (Harriep)}}"),
    ],
}
#: Notes page: the calls removed.
NOTES = {
    "Data:Skilling Bonus Notes": [
        "{{TableNote|Cogs|Taxidermied Cog Pouches Bribe|name=[[File:Bribes Icon.png|32px|link=]] [[Stamps#Bribes|"
        "Taxidermied Cog Pouches Bribe]]|system=[[Stamps#Bribes|Bribes]]|text=+4 Cog Inventory slots.}}",
        "{{TableNote|Library|Library Double Agent Bribe|name=[[File:Bribes Icon.png|32px|link=]] [[Stamps#Bribes|"
        "Library Double Agent Bribe]]|system=[[Stamps#Bribes|Bribes]]|text=+4 minimum Lv for all Talent Books from "
        "the library, so you get more of the goood stuff.}}",
        "{{TableNote|Choppin Prowess, Multi-Log Chance|Taped Up Timber (Bonus 2)|name={{Icons|Chop Shipment}} "
        "[[Post Office#Upgrade Tab 1|Taped Up Timber (Bonus 2)]]|system=[[Post Office#Upgrade Tab 1|Post Office]]|"
        "text=% Prowess Effect}}",
        "{{TableNote|Mining Prowess, Multi-Ore Chance|Dwarven Supplies (Bonus 2)|name={{Icons|Mine Shipment}} "
        "[[Post Office#Upgrade Tab 1|Dwarven Supplies (Bonus 2)]]|system=[[Post Office#Upgrade Tab 1|Post Office]]|"
        "text=% Prowess Effect}}",
        "{{TableNote|Trapping Power & Efficiency|Box Statue|name={{ItemDisplay|Box Statue}}|system=[[Statues]]|"
        "text=Trapping Power}}",
        "{{TableNote|Worship Power & Efficiency|Twosoul Statue|name={{ItemDisplay|Twosoul Statue}}|system=[[Statues]]|"
        "text=Worship Power}}",
    ],
    "Data:3D Printer Notes": [
        "{{TableNote|Sample Output|Harriep|name=[[File:Divinity_Skill_Icon.png|32px]] [[Divinity|Harriep]]|"
        "system=[[Divinity]]|text=x3 Printer Output when linked.}}",
    ],
}
#: The articles each list page's draft is rendered on.
ARTICLES = {"Template:Skillingbonus/Construction": "Construction", "Template:Skillingbonus/Choppin": "Choppin",
            "Template:Skillingbonus/Mining": "Mining", "3D Printer": "3D Printer"}
SUMMARY_LIST = "Bonus lists: rows the game's data holds drawn by name in place of hand-written rows"
SUMMARY_NOTES = "Bonus list notes drawn from the game by name, or repeating its text, removed"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    drafts = {}
    for title, swaps in LISTS.items():
        base, live = revid(wiki, title), wiki.read(title) or ""
        new = live
        for old, repl in swaps:
            assert new.count(old) == 1, (title, old)
            new = new.replace(old, repl, 1)
        drafts[title] = (base, new, SUMMARY_LIST)
    for title, calls in NOTES.items():
        base, live = revid(wiki, title), wiki.read(title) or ""
        drafts[title] = (base, apply(live, list(calls)), SUMMARY_NOTES)
    for title, (base, new, _summary) in drafts.items():
        live = wiki.read(title) or ""
        print(f"== {title} (rev {base['revid']}, last {base['user']})")
        for line in difflib.unified_diff(live.splitlines(), new.splitlines(), lineterm="", n=0):
            if line[:1] in "+-" and not line.startswith(("+++", "---")):
                print("   " + line[:200])
    if not args.go:
        for title, article in ARTICLES.items():
            new = drafts[title][1]
            model = "wikitext"
            if title == article:
                got = wiki._call({"action": "parse", "title": article, "text": new, "prop": "text"}, post=True)
            else:
                got = wiki._call({"action": "parse", "page": article, "prop": "text", "templatesandboxtitle": title,
                                  "templatesandboxtext": new, "templatesandboxcontentmodel": model}, post=True)
            before = wiki._call({"action": "parse", "page": article, "prop": "text"})["parse"]["text"]["*"]
            after = got["parse"]["text"]["*"]
            errors = len(re.findall(r'class="(?:error|scribunto-error)', after))
            diff = [one for one in difflib.ndiff(lines(before), lines(after)) if one[:1] in "-+"]
            print(f"   {article} with {title}: errors {errors}; {len(diff)} lines differ")
            for one in diff[:10]:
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
