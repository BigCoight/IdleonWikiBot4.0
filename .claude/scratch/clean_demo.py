"""Stop the sandbox drafts writing into the wiki's live Cargo tables.

`{{InfoItem}}`, `{{InfoStamp}}` and `{{InfoCard}}` each end in a
`#cargo_store` with no namespace guard, so a draft of an item page in userspace
stores a row as though it were the article -- 200 into `Items`, 99 into
`ExtraSourceData` through the `{{Sources/datarow}}` calls inside a carried-over
`notes=`, 7 into `Stamps`, 2 into `Cards`. They were already showing up in the
used-in tables of real articles.

`{{Fishingaccessory}}` does guard, with `{{#if:{{NAMESPACE}}||...}}`, which is
the shape the other three want.

Until then the drafts carry no infobox: the four generated blocks only.
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

ROOT = "User:BigCoight/sandbox/"
NOTE = ("''The infobox is left off: <nowiki>{{InfoItem}}</nowiki> stores a Cargo "
        "row from whatever page calls it, so a draft here would write itself "
        "into the wiki's live tables. See [[User:BigCoight/sandbox/Item pages]].''")
BODY = ["{{ItemSources}}", "{{ItemRecipe}}", "{{ItemSections}}", "{{ItemUsedIn}}"]

WIKI = Wiki(DEFAULT_API)
pages = json.loads(pathlib.Path(".claude/scratch/type_pages.json").read_text(encoding="utf-8"))
username, password = upload.credentials(None, None)
WIKI.log_in(username, password)

named = {"Infinite Forge": None, "Marvelous Obol Stack": None, "Spice": None}
for one in pages:
    if one["name"] in named:
        named[one["name"]] = one["internal"]

for at, one in enumerate(pages, start=1):
    arg = named.get(one["name"])
    calls = [c[:-2] + "|" + arg + "}}" if arg else c for c in BODY]
    WIKI.edit(ROOT + one["name"], NOTE + "\n" + "\n".join(calls) + "\n",
              "Drop the infobox: it stores a Cargo row from userspace")
    if at % 50 == 0:
        print(f"  ...{at}/{len(pages)}")
print(f"{len(pages)} drafts rewritten")
