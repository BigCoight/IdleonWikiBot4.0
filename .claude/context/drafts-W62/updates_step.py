"""The update line, data step: add the `updates` values to the PetMart, Tournament and Leaderboards data pages.

    python updates_step.py <dir holding <Subject>-data.json> [--go]

Each page is sent only if, parsed, it differs from the live page by the
`updates` table alone, and its revision has not moved since it was read. Then a
sandbox page draws the line for each subject, and its render is scanned.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

SUBJECTS = ("PetMart", "Tournament", "Leaderboards")
SANDBOX = "User:BigCoight/sandbox/Update Schedule"


def revid(wiki: Wiki, title: str) -> int:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def without_updates(page: dict) -> dict:
    tables = {k: v for k, v in page.get("_tables", {}).items() if k != "updates"}
    return {**{k: v for k, v in page.items() if k not in ("_tables", "_generated")}, "_tables": tables,
            "_from": page.get("_generated", {}).get("from")}


def main(folder: str, go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    planned = []
    for name in SUBJECTS:
        title = f"Module:{name}/data.json"
        base = revid(wiki, title)
        text = Path(folder, f"{name}-data.json").read_text(encoding="utf-8")
        live, new = json.loads(wiki.read(title)), json.loads(text)
        assert "updates" not in live.get("_tables", {}), f"{title} already has updates"
        assert without_updates(live) == without_updates(new), f"{title} differs beyond the updates table"
        planned.append((title, text, base))
        print(f"{title}: rev {base}, adds updates {json.dumps(new['_tables']['updates']['values'])}")
    calls = "\n".join(f"== {name} ==\n{{{{#invoke:Update Schedule|line|subject={name}}}}}" for name in SUBJECTS)
    if not go:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, text, base in planned:
        if revid(wiki, title) != base:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, text, "How often the server readings are taken, and the newest reading")
        print("saved", title)
    wiki.edit(SANDBOX, calls, "Update Schedule draft")
    html = wiki.rendered(SANDBOX)
    print(SANDBOX, {"errors": html.count('class="error"') + html.count("scribunto-error"),
                    "lines": html.count("update-schedule"), "countdowns": html.count("countdown-timer"),
                    "leaked": html.count("{{")})


if __name__ == "__main__":
    main(sys.argv[1], "--go" in sys.argv)
