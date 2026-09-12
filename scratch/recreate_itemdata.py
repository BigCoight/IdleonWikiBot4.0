"""Create the ItemData Cargo table from its declaration, and report the result.

The API's own *Create data* button. Read-only as far as page content goes: it
builds the table from `Template:ItemDataStore`'s `#cargo_declare` and re-stores
rows from whatever calls it.

Credentials come from the project's own helper. Neither half is printed.
"""

from __future__ import annotations

import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.upload import credentials  # noqa: E402

user, password = credentials()
if not user or not password:
    raise SystemExit("no credentials: set them the way wiki-data does")

wiki = Wiki(DEFAULT_API)
wiki.log_in(user, password)
print(f"signed in as {user}")

answer = wiki._call(
    {
        "action": "cargorecreatedata",
        "template": "ItemDataStore",
        "table": "ItemData",
        "token": wiki._token,
    },
    post=True,
)
print("recreate:", answer)

tables = wiki._call({"action": "cargotables", "format": "json"}).get("cargotables", [])
print("ItemData declared:", "ItemData" in tables)
