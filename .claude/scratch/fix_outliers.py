"""The six pages the bulk run could not write correctly.

Five share a title with items none of which is in the Slab, so they are named
outright -- the one case where an item page would carry the argument too. The
sixth had its notes truncated by a brace-counting bug, now fixed.
"""

from __future__ import annotations

import contextlib
import importlib
import io
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):
    bd = importlib.import_module("build_demo")

ROOT = "User:BigCoight/sandbox/"
KEEP = {"infostamp", "infocard", "fishingaccessory"}
BODY = ["{{ItemSources}}", "{{ItemRecipe}}", "{{ItemSections}}", "{{ItemUsedIn}}"]

WIKI = Wiki(DEFAULT_API)
picks = json.loads(pathlib.Path(".claude/scratch/type_picks.json").read_text(encoding="utf-8"))
flat = {one["name"]: one for got in picks.values() for one in got}

#: Named outright because the title alone cannot find them: every item sharing
#: it is outside the Slab, so there is no Slab member to prefer.
WANTED = ["Infinite Forge", "Marvelous Obol Stack", "Spice", "Smolderin Card Pack"]

username, password = upload.credentials(None, None)
WIKI.log_in(username, password)

for name in WANTED:
    one = flat.get(name)
    if one is None:
        print(f"  {name}: not among the picks")
        continue
    text = WIKI.read(name) or ""
    found = bd.first_call(text)
    named = f"|{one['internal']}"
    if found is None:
        head = "{{ItemInfobox" + named + "}}"
    else:
        called, call = found
        if called.lower() in KEEP:
            head = call
        elif called.lower() == "infoitem":
            notes = bd.parameter(call, "notes")
            head = "{{ItemInfobox" + named + ("|notes=" + notes if notes else "") + "}}"
        else:
            head = call
    calls = [c[:-2] + named + "}}" for c in BODY]
    body = "\n".join([head] + calls) + "\n"
    ok = body.count("{{") == body.count("}}")
    print(f"  {name:24} balanced={ok} len={len(body)}")
    if ok:
        WIKI.edit(ROOT + name, body, "Named outright: no rival is in the Slab")
