"""Every sandbox subpage that still calls a storing template, neutralised.

Works from the wiki's own list of subpages rather than from a file, because the
drafts were written in two passes and neither list is the whole of them.
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

#: Templates that end in a `#cargo_store` with no namespace guard, so calling
#: one from userspace writes a row into a live table.
STORES = re.compile(r"\{\{\s*(ItemInfobox|InfoItem|InfoStamp|InfoCard|Sources/datarow)",
                    re.I)
NOTE = ("''The infobox is left off: <nowiki>{{InfoItem}}</nowiki> stores a Cargo "
        "row from whatever page calls it, so a draft here would write itself "
        "into the wiki's live tables. See [[User:BigCoight/sandbox/Item pages]].''")
BODY = "{{ItemSources}}\n{{ItemRecipe}}\n{{ItemSections}}\n{{ItemUsedIn}}\n"

WIKI = Wiki(DEFAULT_API)
titles: list[str] = []
carry: dict[str, str] = {}
while True:
    answer = WIKI._call({
        "action": "query", "format": "json", "list": "allpages",
        "apnamespace": "2", "apprefix": "BigCoight/sandbox", "aplimit": "500",
        **carry,
    })
    titles += [one["title"] for one in answer["query"]["allpages"]]
    if "continue" not in answer:
        break
    carry = answer["continue"]
print(f"{len(titles)} pages under the sandbox")

texts: dict[str, str | None] = {}
for start in range(0, len(titles), 50):
    texts.update(WIKI.read_many(titles[start : start + 50]))

dirty = [one for one in titles if texts.get(one) and STORES.search(texts[one] or "")]
print(f"{len(dirty)} still call a storing template:")
for one in dirty:
    print("   ", one)

if dirty:
    username, password = upload.credentials(None, None)
    WIKI.log_in(username, password)
    for one in dirty:
        WIKI.edit(one, NOTE + "\n" + BODY,
                  "Drop the storing templates: they write live Cargo rows")
    print(f"{len(dirty)} rewritten")
