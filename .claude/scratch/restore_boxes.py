"""Put the infobox back on the drafts, now that ours guards its own store.

The drafts lost their box because {{InfoItem}} writes a Cargo row from whatever
namespace calls it. {{ItemInfoboxLayout}} is ours and guards the store with
{{#if:{{NAMESPACE}}||...}}, the same way {{Fishingaccessory}} always has, so a
draft draws the box and stores nothing.

Writes only under User:BigCoight/sandbox/.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

ROOT = "User:BigCoight/sandbox/"
#: Titles no rival of which is in the Slab, so the lookup cannot choose for them.
NAMED = {"Infinite Forge", "Marvelous Obol Stack", "Spice"}
#: A stamp, a card and a fishing toolkit are drawn by their own infobox, which
#: this migration does not replace, so those drafts keep the hand-written call.
KEEP = ("kept {{InfoStamp}}", "kept {{InfoCard}}", "kept {{Fishingaccessory}}")

WIKI = Wiki(DEFAULT_API)
pages = json.loads(pathlib.Path(".claude/scratch/type_pages.json").read_text(encoding="utf-8"))
live = {}
titles = sorted(one["name"] for one in pages)
for start in range(0, len(titles), 50):
    live.update(WIKI.read_many(titles[start : start + 50]))

username, password = upload.credentials(None, None)
WIKI.log_in(username, password)

sys.path.insert(0, ".claude/scratch")
import contextlib, io, importlib
with contextlib.redirect_stdout(io.StringIO()):
    bd = importlib.import_module("build_demo")

done = 0
for one in pages:
    name = one["name"]
    arg = "|" + one["internal"] if name in NAMED else ""
    text = live.get(name) or ""
    found = bd.first_call(text)
    # Every draft uses our own box, including the ten whose article keeps
    # {{InfoStamp}}, {{InfoCard}} or {{Fishingaccessory}}. Those three store a
    # Cargo row from whatever namespace calls them, so carrying one into a draft
    # writes it into the live table as though the draft were the article --
    # which is what put 6 rows in Stamps and 2 in Cards. Ours guards its store.
    notes = ""
    if found is not None and found[0].lower() == "infoitem":
        notes = bd.parameter(found[1], "notes")
        # {{Sources/datarow}} inside notes fills ExtraSourceData from wherever
        # it is called. The calls belong on the article; a draft repeating them
        # claims the same sources twice.
        notes = re.sub(r"\{\{Sources/datarow.*?\}\}", "", notes, flags=re.S | re.I)
        notes = re.sub(r"<noinclude>\s*</noinclude>", "", notes)
    head = "{{ItemInfobox" + arg + ("|notes=" + notes if notes.strip() else "") + "}}"
    body = "\n".join([head] + [f"{{{{{c}{arg}}}}}" for c in
                              ("ItemSources", "ItemRecipe", "ItemSections", "ItemUsedIn")])
    WIKI.edit(ROOT + name, body + "\n", "Restore the infobox: the new layout guards its own store")
    done += 1
    if done % 50 == 0:
        print(f"  ...{done}/{len(pages)}")
print(f"{done} drafts updated")
