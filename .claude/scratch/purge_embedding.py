"""Purge every page that transcludes a template.

A purge re-renders a page from its current text. It is enough where a template
changed what it draws and nothing is stored; it does not re-store Cargo rows.

    python scratch/purge_embedding.py "Template:ItemDetails" --go
"""

from __future__ import annotations

import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

#: How many titles one purge call names.
BATCH = 20

wiki = Wiki(DEFAULT_API)
template = sys.argv[1]

pages, keep = [], ""
while True:
    ask = {"action": "query", "format": "json", "list": "embeddedin",
           "eititle": template, "eilimit": "500"}
    if keep:
        ask["eicontinue"] = keep
    got = wiki._call(ask)
    pages += [one["title"] for one in got["query"]["embeddedin"]]
    keep = got.get("continue", {}).get("eicontinue", "")
    if not keep:
        break
print(f"{len(pages)} page(s) transclude {template}", flush=True)
if "--go" not in sys.argv:
    print("nothing done. Pass --go to purge them.")
    raise SystemExit(0)

username, password = upload.credentials(None, None)
wiki.log_in(username, password)
failed = 0
for at in range(0, len(pages), BATCH):
    batch = pages[at : at + BATCH]
    try:
        wiki._call({"action": "purge", "format": "json", "titles": "|".join(batch)}, post=True)
    except WikiError as error:
        failed += len(batch)
        print(f"  failed at {batch[0]}: {error}", flush=True)
    if (at // BATCH) % 10 == 0:
        print(f"  {min(at + BATCH, len(pages))}/{len(pages)}", flush=True)
    time.sleep(0.5)
print(f"done: {len(pages) - failed} purged, {failed} failed", flush=True)
