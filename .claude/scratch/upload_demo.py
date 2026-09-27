"""Put the drafted demo pages in the sandbox. Writes only under User:BigCoight/sandbox/."""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

ROOT = "User:BigCoight/sandbox/"
SUMMARY = "Stage 5 demo: what an item page will look like"

WIKI = Wiki(DEFAULT_API)
username, password = upload.credentials(None, None)
WIKI.log_in(username, password)

pages = json.loads(pathlib.Path(".claude/scratch/demo_pages.json").read_text(encoding="utf-8"))
for one in pages:
    title = ROOT + one["name"]
    text = pathlib.Path(one["file"]).read_text(encoding="utf-8")
    WIKI.edit(title, text, SUMMARY)
    print(f"  wrote {title}")
print(f"\n{len(pages)} pages written")
