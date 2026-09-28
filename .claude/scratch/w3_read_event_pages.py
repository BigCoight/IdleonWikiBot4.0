"""Read every Events/ page and the Cropfall search through api.php (read only).

Writes each page's wikitext and its revision to OUT (default: argv[1]).
"""
import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
w = Wiki(DEFAULT_API)

titles = []
cont: dict[str, str] = {}
while True:
    got = w._call({"action": "query", "format": "json", "list": "allpages",
                   "apprefix": "Events", "aplimit": "500", **cont})
    titles += [p["title"] for p in got["query"]["allpages"]]
    if "continue" not in got:
        break
    cont = {"apcontinue": got["continue"]["apcontinue"]}
redirects = w._call({"action": "query", "format": "json", "list": "allpages",
                     "apprefix": "Events", "aplimit": "500",
                     "apfilterredir": "redirects"})["query"]["allpages"]
search = w._call({"action": "query", "format": "json", "list": "search",
                  "srsearch": "Cropfall", "srlimit": "50", "srwhat": "text"})
meta = {"titles": titles, "redirects": [p["title"] for p in redirects],
        "cropfall_search": [(s["title"], s.get("snippet", "")) for s in search["query"]["search"]],
        "revisions": {}}
for t in titles:
    rv = w._call({"action": "query", "format": "json", "prop": "revisions",
                  "titles": t, "rvprop": "ids|user|timestamp", "rvlimit": "1"})
    meta["revisions"][t] = next(iter(rv["query"]["pages"].values()))["revisions"][0]
    text = w.read(t) or ""
    (OUT / (t.replace("/", "__") + ".wiki")).write_text(text, encoding="utf-8")
(OUT / "_meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
print(json.dumps({k: meta[k] for k in ("titles", "redirects", "cropfall_search")}, indent=1))
