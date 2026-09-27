"""Put the drafts in the maintainer's sandbox.

`wiki-edit-once` edits an article that exists and `wiki-pages` refuses anything
outside Template:, Module: and Data:, so neither will create a sandbox subpage.
This does, and only that: it writes under one `User:` prefix, refuses any title
outside it, and writes no marker.

Each draft is {{ItemTable}} calls and the page's own prose. {{ItemTable}} reads
Cargo and stores nothing, so a draft does not put rows in a live table.
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

#: The only place this may write.
UNDER = "User:BigCoight/sandbox/"

SUMMARY = "Draft: this list on {{ItemTable}}, for review before the article moves"

wiki = Wiki(DEFAULT_API)
wanted = []
for line in pathlib.Path(".claude/scratch/drafts2.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    title, path = line.split("\t")
    if not title.startswith(UNDER):
        raise SystemExit(f"refusing {title!r}: not under {UNDER}")
    text = pathlib.Path(path).read_text(encoding="utf-8")
    # What a comment says is never expanded, so a call named inside one stores
    # nothing. The draft's own note names the template it left out.
    import re as _re
    said = _re.sub(r"<!--.*?-->", "", text, flags=_re.S)
    # Templates that store, directly or through another template. {{Skilling/row}}
    # calls {{Sources/datarow}} itself, so a page carrying one stores a row
    # without the call appearing anywhere in its text -- which is how 43 rows
    # reached a live table from a sandbox draft.
    STORES = ("cargo_store", "Sources/datarow", "Skilling/row", "Usedin/datarow",
              "ItemWrittenSourceStore")
    found = [one for one in STORES if one in said]
    if found:
        raise SystemExit(f"refusing {title!r}: it would store Cargo rows ({found})")
    wanted.append((title, text))

print(f"{len(wanted)} draft(s) to write:")
for title, text in wanted:
    print(f"   {title:40} {len(text):>6} bytes")

if "--upload" not in sys.argv:
    print("\ndry run -- nothing was sent. Pass --upload to write them.")
    raise SystemExit(0)

username, password = upload.credentials(None, None)
if not username or not password:
    raise SystemExit("no wiki account")
wiki.log_in(username, password)
for title, text in wanted:
    try:
        wiki.edit(title, text, SUMMARY)
    except WikiError as error:
        print(f"  FAILED {title}: {error}")
        continue
    print(f"  wrote {title}")
