"""The pages sets 2 and 3 change: each live page's text, its new text, and the
diff. Reads the wiki; writes only pages/<title>.old.wiki and .new.wiki beside
this script, and prints each page's revision and the lines that change.

    python .claude/scratch/W32/set_pages.py
"""
import difflib
import json
import pathlib
import re

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

here = pathlib.Path(__file__).parent
out = here / "pages"
out.mkdir(exist_ok=True)
w = Wiki(DEFAULT_API)

#: The shrines the bonus list draws; the Primordial Shrine is in no list.
SHRINES = ["Woodular Shrine", "Isaccian Shrine", "Crystal Shrine", "Pantheon Shrine", "Clover Shrine",
           "Summereading Shrine", "Crescent Shrine", "Undead Shrine"]

STAMP_CALLS = {
    "{{ItemTable|type=Combat Stamp|caption=Combat Stamps|groups=main|sort=slab|hidecolumn=chance, quantity}}":
        "{{#invoke:Stamps|list|type=Combat Stamp|caption=Combat Stamps}}",
    "{{ItemTable|type=Skills Stamp|caption=Skills Stamps|groups=main|sort=slab|hidecolumn=chance, quantity}}":
        "{{#invoke:Stamps|list|type=Skills Stamp|caption=Skills Stamps}}",
    "{{ItemTable|type=Misc Stamp|caption=Misc Stamps|groups=main|sort=slab|hidecolumn=chance, quantity}}":
        "{{#invoke:Stamps|list|type=Misc Stamp|caption=Misc Stamps}}",
    "{{ItemTable|type=Combat Stamp, Skills Stamp, Misc Stamp|caption=Unobtainable Stamps|groups=unobtainable"
    "|sort=slab|hidecolumn=chance, quantity}}":
        "{{#invoke:Stamps|list|type=Combat Stamp, Skills Stamp, Misc Stamp|groups=unobtainable"
        "|caption=Unobtainable Stamps}}",
}

DUNGEON_PASSIVES = re.compile(r"\{\| class=\"wikitable\n! Stat !! Max Value\n.*?\n\|\}\n", re.S)
GODS = re.compile(r"\{\| class=\"wikitable mw-collapsible\"\n! Name !! Major Link Bonus.*?\n\|\}\n", re.S)
BALLTHEZAR = ("[[File:Divine_Name-_Ballthezar.png|link=]] Unlocking [[Coral Kid]] allows you to get Ballthezar "
              "Divine, that gives +50% [[Arcade]] Gold Ball Gain, if you have [[Pets|Doot]] pet.\n")


def stamps(text: str) -> str:
    for old, new in STAMP_CALLS.items():
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


def dungeons(text: str) -> str:
    found = DUNGEON_PASSIVES.findall(text)
    assert len(found) == 2 and "Max HP" in found[0] and "Weapon Power" in found[1], found
    text = text.replace(found[0], "{{#invoke:Dungeons|passives|source=Dungeon}}\n")
    return text.replace(found[1], "{{#invoke:Dungeons|passives|source=Flurbo}}\n")


def divinity(text: str) -> str:
    found = GODS.findall(text)
    assert len(found) == 1 and "Ballthezar" in found[0], found
    return text.replace(found[0], "{{#invoke:Divinity|links}}\n{{#invoke:Divinity|blessings}}\n" + BALLTHEZAR)


def shrine(name: str):
    def change(text: str) -> str:
        found = re.findall(r"\|shrinebonus=[^|]*\|", text)
        assert len(found) == 1, found
        return text.replace(found[0], "|shrinebonus={{#invoke:Bonuses|bonus|name=" + name + "}}|")
    return change


CHANGES = {"Stamps": stamps, "Dungeons": dungeons, "Divinity": divinity}
CHANGES.update({name: shrine(name) for name in SHRINES})

revisions = w.revisions(list(CHANGES))
summary = {}
for title, change in CHANGES.items():
    old = w.read(title)
    new = change(old)
    (out / f"{title}.old.wiki").write_text(old, encoding="utf-8")
    (out / f"{title}.new.wiki").write_text(new, encoding="utf-8")
    diff = [line for line in difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm="", n=0)
            if line[:1] in "+-" and not line.startswith(("+++", "---"))]
    rev = revisions[title]
    summary[title] = {"revid": rev.revid if rev else None, "removed": sum(1 for d in diff if d[0] == "-"),
                      "added": sum(1 for d in diff if d[0] == "+")}
    print(f"== {title} (rev {summary[title]['revid']}): -{summary[title]['removed']} +{summary[title]['added']}")
    for line in diff[:12]:
        print("  ", line[:160])
(out / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
