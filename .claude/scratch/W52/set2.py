"""Page set 2: written item sources that repeat a source the game gives, removed from their item pages.

    python .claude/scratch/W52/set2.py [--go]

A written source repeats the game's when the item's game source is the same thing: the listed
exact repeats, and an event-named source whose game row (a minigame, box or special) carries that
same event edition in ``when``. Dry: each page's call, and its render before and after (the
Sources table's lines that differ). --go saves each page on the revision read.
"""

from __future__ import annotations

import argparse
import collections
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
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402
from render_diff import lines  # noqa: E402
from set1 import revid  # noqa: E402

#: Item page -> the written source repeating the game's, by its Source.
EXACT = {
    "Gold Pocketwatch": "Weekly Battles", "Silver Pocketwatch": "Weekly Battles", "Pink Headband": "Weekly Battles",
    "The Crow Perch": "Weekly Battles", "Palm Tree Log": "Dungeons", "Ice Dollar": "Dungeons: Igloo's Basement",
    "Platinum Ore (Dungeon)": "Dungeons: Igloo's Basement", "Wispy Tree Log": "Dungeons: Igloo's Basement",
    "Baseball Hat": "Character Creation", "Grey Beret": "Character Creation", "Propeller Cap": "Character Creation",
    "Traffic Cone": "Character Creation", "Sesame Seed": "Mimics, Quest", "Megalodon": "Fishing Minigame",
    # Straw Hat waits: its written source holds an unlock condition the game's row lacks.
}
SUMMARY = "Sources: a written source the game's own source list already gives removed"


def norm(text: str | None) -> str:
    text = (text or "").lower().replace("valentslimes", "valenslimes").replace("event", "")
    return re.sub(r"[^a-z0-9]", "", text)


def call_text(text: str, source: str) -> str:
    """The whole ``{{ItemWrittenSourceStore|...}}`` call on the page whose Source is ``source``."""
    found = []
    for start in [m.start() for m in re.finditer(r"\{\{ItemWrittenSourceStore\|", text)]:
        depth, at = 0, start + 2
        while at < len(text):
            two = text[at:at + 2]
            if two == "{{":
                depth, at = depth + 1, at + 2
            elif two == "}}":
                if depth == 0:
                    break
                depth, at = depth - 1, at + 2
            else:
                at += 1
        call = text[start:at + 2]
        if re.search(r"\|Source=" + re.escape(source) + r"\s*(?:\||\}\}$)", call):
            found.append(call)
    assert len(found) == 1, (source, found)
    return found[0]


def plan(wiki: Wiki) -> dict[str, list[str]]:
    rows = json.loads(wiki.read("Module:ItemSource/data.json") or "{}")["sources"]
    names = Source.for_version(Version("1.22"))
    game = collections.defaultdict(list)
    for one in rows:
        game[names.item_name(one["item"])].append(one)
    out: dict[str, list[str]] = collections.defaultdict(list)
    for page in wiki.embedded_in("Template:ItemWrittenSourceStore"):
        for call in note_calls(wiki.read(page) or "", "ItemWrittenSourceStore")[0]:
            item, source = call.named.get("Item", page), call.named.get("Source", "")
            if EXACT.get(page) == source:
                out[page].append(source)
            elif call.named.get("Category") == "Event" and any(
                    one.get("when") and norm(source) in {norm(w) for w in one["when"].split(", ")}
                    for one in game[item]):
                out[page].append(source)
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    todo = plan(wiki)
    print(f"{sum(map(len, todo.values()))} written sources on {len(todo)} pages")
    drafts = {}
    for page, sources in sorted(todo.items()):
        base = revid(wiki, page)
        live = wiki.read(page) or ""
        new = live
        for source in sources:
            call = call_text(new, source)
            new = re.sub(re.escape(call) + r"[ \t]*\n?", "", new, count=1)
        drafts[page] = (base, new)
        print(f"== {page} (rev {base['revid']}, last {base['user']}): -{len(sources)} {sources}")
        if not args.go:
            before = wiki._call({"action": "parse", "format": "json", "page": page, "prop": "text"})["parse"]["text"]["*"]
            after = wiki._call({"action": "parse", "format": "json", "title": page, "text": new, "prop": "text"},
                               post=True)["parse"]["text"]["*"]
            errors = len(re.findall(r'class="(?:error|scribunto-error)', after)) - len(
                re.findall(r'class="(?:error|scribunto-error)', before))
            diff = [line for line in difflib.ndiff(lines(before), lines(after)) if line[:1] in "-+"]
            print(f"   new errors {errors}; {len(diff)} lines differ")
            for line in diff[:8]:
                print("      " + line[:150])
    if not args.go:
        return 0
    wiki.log_in(*upload.credentials(None, None))
    for page, (base, new) in drafts.items():
        if revid(wiki, page)["revid"] != base["revid"]:
            raise SystemExit(f"{page} moved")
        wiki.edit(page, new, SUMMARY)
        print(f"saved {page}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
