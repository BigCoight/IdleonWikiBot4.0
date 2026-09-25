"""The written sources a page shows today, against the ones it would show.

Judging the rebuild on its own says nothing: a source the article does not show
now is not one the migration loses. Read-only.
"""

from __future__ import annotations

import html as H
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import item_page  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def flat(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", H.unescape(html)))


def written_for(item: str) -> list[dict]:
    got = WIKI._call({"action": "cargoquery", "format": "json",
                      "tables": "ExtraSourceData", "fields": "Source,Link,SpecialText",
                      "where": f'Item="{item}"', "limit": "100"})
    return [one["title"] for one in got.get("cargoquery", [])]


WANTED = ["1 HR Time Candy", "Copper Ore", "2021 Giftmas Box", "Gold Ore",
          "3rd Anniversary IdleOn Nametag", "Bullfrog Horn"]

for item in WANTED:
    current = WIKI.read(item)
    if current is None:
        continue
    built = item_page.build(current)
    if built.text is None:
        print(f"{item}: left alone ({built.note})")
        continue
    live = WIKI._call({"action": "parse", "format": "json", "page": item,
                       "prop": "text"})["parse"]["text"]["*"]
    ours = WIKI._call({"action": "parse", "format": "json", "title": item,
                       "text": built.text, "contentmodel": "wikitext",
                       "prop": "text"}, post=True)["parse"]["text"]["*"]
    live_flat, our_flat = flat(live), flat(ours)
    rows = written_for(item)
    shown_now = [one for one in rows
                 if (one["Source"] or "").split("|")[-1].split("#")[0] in live_flat]
    shown_new = [one for one in rows
                 if (one["Source"] or "").split("|")[-1].split("#")[0] in our_flat]
    print(f"{item:34} {len(rows):>3} written | article shows {len(shown_now):>3} "
          f"| rebuild shows {len(shown_new):>3}")
    only_now = [(one["Source"] or "") for one in shown_now if one not in shown_new]
    if only_now:
        print(f"     lost by the rebuild: {only_now[:4]}")
