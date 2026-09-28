"""Backlinks and transclusions for the Events titles, and Template:Sources/datarow (read only)."""
import json
import sys

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

w = Wiki(DEFAULT_API)


def backlinks(title: str, redirects: bool = False) -> list[str]:
    out, cont = [], {}
    while True:
        q = {"action": "query", "format": "json", "list": "backlinks", "bltitle": title,
             "bllimit": "500", **cont}
        if redirects:
            q["blfilterredir"] = "redirects"
        got = w._call(q)
        out += [b["title"] for b in got["query"]["backlinks"]]
        if "continue" not in got:
            return out
        cont = {"blcontinue": got["continue"]["blcontinue"]}


for t in ["Events/Valenslimes Day", "Events/Valentslimes Day", "Events/Giftmas", "Events/Summer Break",
          "Events/Anniversary", "Events/Shop", "Events", "Events/Cropfall"]:
    b = backlinks(t)
    print(t, len(b), [x for x in b if not x.startswith("Changelog")][:40])
print("----- Template:Sources/datarow")
print((w.read("Template:Sources/datarow") or "")[:3000])
