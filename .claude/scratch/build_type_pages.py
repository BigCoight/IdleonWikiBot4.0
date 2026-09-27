"""Draft and upload one sandbox page per pick, grouped by Type.

The live page's own infobox is kept where it is not `{{InfoItem}}`; where it is,
it becomes `{{ItemInfobox}}` and any hand-written `notes=` is carried across.
Writes only under User:BigCoight/sandbox/.
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

sys.path.insert(0, ".claude/scratch")
from build_demo import first_call, parameter  # noqa: E402

ROOT = "User:BigCoight/sandbox/"
SUMMARY = "Stage 5 demo: what an item page of this type will look like"
KEEP = {"infostamp", "infocard", "fishingaccessory"}
BODY = ["{{ItemSources}}", "{{ItemRecipe}}", "{{ItemSections}}", "{{ItemUsedIn}}"]

WIKI = Wiki(DEFAULT_API)
picks = json.loads(pathlib.Path(".claude/scratch/type_picks.json").read_text(encoding="utf-8"))
flat = [one for got in picks.values() for one in got]

titles = sorted({one["name"] for one in flat})
live: dict[str, str | None] = {}
for start in range(0, len(titles), 50):
    live.update(WIKI.read_many(titles[start : start + 50]))

made = []
for one in flat:
    text = live.get(one["name"]) or ""
    found = first_call(text)
    if found is None:
        head, note = "{{ItemInfobox}}", "no infobox on the article"
    else:
        called, call = found
        if called.lower() in KEEP:
            head, note = call, f"kept {{{{{called}}}}}"
        elif called.lower() == "infoitem":
            notes = parameter(call, "notes")
            head = ("{{ItemInfobox|notes=" + notes + "}}") if notes else "{{ItemInfobox}}"
            note = "generated infobox" + (" + notes" if notes else "")
        else:
            head, note = call, f"kept {{{{{called}}}}}"
    body = "\n".join([head] + BODY) + "\n"
    if body.count("{{") != body.count("}}"):
        print(f"  UNBALANCED, skipped: {one['name']}")
        continue
    made.append(dict(one, body=body, note=note))

print(f"{len(made)} pages built, {len(flat) - len(made)} skipped")

username, password = upload.credentials(None, None)
WIKI.log_in(username, password)
for at, one in enumerate(made, start=1):
    WIKI.edit(ROOT + one["name"], one["body"], SUMMARY)
    if at % 25 == 0:
        print(f"  ...{at}/{len(made)}")
print(f"{len(made)} pages written")
pathlib.Path(".claude/scratch/type_pages.json").write_text(
    json.dumps([{k: v for k, v in one.items() if k != "body"} for one in made],
               ensure_ascii=False, indent=1), encoding="utf-8")
