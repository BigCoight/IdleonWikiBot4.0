"""Read-only: the live text, revision and last editor of each page this change edits."""
import json, sys
from pathlib import Path
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
OUT = Path(__file__).parent / "live"
w = Wiki(DEFAULT_API)
meta = json.loads((OUT / "_meta.json").read_text(encoding="utf-8")) if (OUT / "_meta.json").exists() else {}
for title in sys.argv[1:]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user|content", "rvslots": "main", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    if "revisions" not in page:
        meta[title] = None; continue
    rev = page["revisions"][0]
    (OUT / (title.replace(":", "_").replace("/", "_").replace(" ", "_") + ".txt")).write_text(rev["slots"]["main"]["*"], encoding="utf-8")
    meta[title] = {"revid": rev["revid"], "user": rev["user"]}
(OUT / "_meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
print(json.dumps(meta, indent=1))
