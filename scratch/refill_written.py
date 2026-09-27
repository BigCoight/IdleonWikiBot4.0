"""Put back the WrittenSourceData rows that Create data did not restore.

Recreating a Cargo table empties it. The re-parse it queues runs on request
traffic and does not finish on a quiet wiki.

A purge with `forcelinkupdate` does not re-store rows; a null edit does, and
makes no revision. Pages already holding rows are skipped.
"""

from __future__ import annotations

import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

#: How many pages one purge call may name.
BATCH = 20

wiki = Wiki(DEFAULT_API)


def calling() -> list[str]:
    out, keep = [], ""
    while True:
        ask = {"action": "query", "format": "json", "list": "embeddedin",
               "eititle": "Template:ItemWrittenSourceStore", "einamespace": "0",
               "eilimit": "500"}
        if keep:
            ask["eicontinue"] = keep
        got = wiki._call(ask)
        out += [one["title"] for one in got["query"]["embeddedin"]]
        keep = got.get("continue", {}).get("eicontinue", "")
        if not keep:
            return out


def having() -> set[str]:
    out, at = set(), 0
    while True:
        got = wiki._call({"action": "cargoquery", "format": "json",
                          "tables": "WrittenSourceData", "fields": "_pageName=Page",
                          "limit": "500", "offset": str(at)})
        rows = [one["title"]["Page"] for one in got.get("cargoquery", [])]
        out |= set(rows)
        at += len(rows)
        if len(rows) < 500:
            return out


pages = calling()
have = having()
missing = sorted(one for one in pages if one not in have)
print(f"{len(pages)} page(s) call the template, {len(have)} have rows, "
      f"{len(missing)} to purge")

if "--go" not in sys.argv:
    print("\nnothing done. Pass --go to purge them.")
    raise SystemExit(0)

username, password = upload.credentials(None, None)
wiki.log_in(username, password)
done = 0
for at in range(0, len(missing), BATCH):
    batch = missing[at : at + BATCH]
    for title in batch:
        text = wiki.read(title)
        if text is None:
            continue
        try:
            wiki.edit(title, text, "")
        except WikiError as error:
            print(f"  failed on {title}: {error}")
            continue
        done += 1
    print(f"\r  purged {done}/{len(missing)}", end="", flush=True)
    time.sleep(0.5)
print()
