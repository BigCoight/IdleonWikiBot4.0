"""Where the box's Type row points, and whether that page exists. Read-only.

The row is drawn as a link to the pluralised type, so a type with no page of its
own is a red link on every item carrying it.
"""

from __future__ import annotations

import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

rows = [one["title"] for one in WIKI._call({
    "action": "cargoquery", "format": "json", "tables": "ItemData",
    "fields": "Type,COUNT(*)=N", "where": "Type IS NOT NULL AND Type!=''",
    "group_by": "Type", "limit": "500",
}).get("cargoquery", [])]
kinds = {one["Type"]: int(one["N"]) for one in rows}
print(f"{len(kinds)} distinct types over {sum(kinds.values())} items")

# What the link says, one expansion for all of them.
call = "".join("{{Pluralizer|" + k + "}}\n" for k in kinds)
said = WIKI._call({"action": "expandtemplates", "format": "json", "title": "X",
                   "text": call, "prop": "wikitext"})["expandtemplates"]["wikitext"]
plural = dict(zip(kinds, said.strip().split("\n")))

titles = sorted({p.strip() for p in plural.values() if p.strip()})
exists: dict[str, bool] = {}
for at in range(0, len(titles), 50):
    batch = titles[at:at + 50]
    got = WIKI._call({"action": "query", "format": "json",
                      "titles": "|".join(batch), "prop": "info"})
    for page in got["query"]["pages"].values():
        exists[page["title"]] = "missing" not in page
    for old, new in (got["query"].get("normalized") or []):
        pass

red = sorted(((n, k, plural[k]) for k, n in kinds.items()
              if not exists.get(plural[k].strip(), False)), reverse=True)
print(f"\n{len(red)} types link to a page that does not exist, "
      f"covering {sum(n for n, _, _ in red)} items:\n")
for n, kind, to in red[:30]:
    print(f"   {n:>5} items  {kind:28} -> {to}")
if len(red) > 30:
    print(f"   ... and {len(red) - 30} more types")
