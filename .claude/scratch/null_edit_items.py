"""Null-edit every page that carries {{ItemInfobox}}.

The box sets the page's search image through WikiSEO, and a page's image is
recorded only when the page is saved. A null edit saves the page's own text:
no revision, and the page is re-parsed.
"""

from __future__ import annotations

import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

wiki = Wiki(DEFAULT_API)


def embedding(template: str) -> list[str]:
    out, keep = [], ""
    while True:
        ask = {"action": "query", "format": "json", "list": "embeddedin",
               "eititle": template, "einamespace": "0", "eilimit": "500"}
        if keep:
            ask["eicontinue"] = keep
        got = wiki._call(ask)
        out += [one["title"] for one in got["query"]["embeddedin"]]
        keep = got.get("continue", {}).get("eicontinue", "")
        if not keep:
            return out


pages = embedding("Template:ItemInfobox")
print(f"{len(pages)} page(s) carry the box", flush=True)
if "--go" not in sys.argv:
    print("nothing done. Pass --go to null-edit them.")
    raise SystemExit(0)

username, password = upload.credentials(None, None)
wiki.log_in(username, password)
done, failed = 0, []
for at, title in enumerate(pages, start=1):
    text = wiki.read(title)
    if text is None:
        continue
    try:
        wiki.edit(title, text, "")
        done += 1
    except WikiError as error:
        failed.append((title, str(error)))
    if at % 100 == 0:
        print(f"  {at}/{len(pages)}", flush=True)
    time.sleep(0.2)
print(f"done: {done} null-edited, {len(failed)} failed", flush=True)
for title, error in failed[:20]:
    print(f"  {title}: {error}")
