"""Send the Divinity God Ranks rows, the Worlds lock rows and the Worlds article edit: each on the live
text, revision-guarded, then re-read and the local copy synced."""
import json
import subprocess
import sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki import handover
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

w = Wiki(DEFAULT_API)


def revision(title):
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def rebuild(script):
    subprocess.run([sys.executable, script], check=True)


SENDS = [
    # title, script that rebuilds the draft on the live text, the draft, its live copy, summary, local copy
    ("Module:Divinity/data.json", "build_divinity_data.py", "draft-Module_Divinity_data.json", None,
     "God Ranks: every bonus the game scales by God Rank, drawn from the game", False),
    ("Module:Worlds", "build_modules.py", "draft-Module_Worlds.txt", "live-Module_Worlds.txt",
     "Area rows: the characters a locked map's entrance needs, from the portal requirements data", True),
    ("Worlds", "build_articles.py", "draft-Worlds.txt", "live-Worlds.txt",
     "Character locks now drawn by Module:Worlds from the game's portal data", False),
]

w.log_in(*upload.credentials(None, None))
for title, script, draft, live_copy, summary, keep in SENDS:
    base = revision(title)
    if live_copy is not None:
        # The module drafts were built on a saved copy: it must still be the live text.
        assert open(live_copy, encoding="utf-8").read() == w.read(title), f"{title} changed since its draft"
    rebuild(script)
    text = open(draft, encoding="utf-8").read()
    if revision(title)["revid"] != base["revid"]:
        raise SystemExit(f"{title} moved; nothing sent from here on")
    w.edit(title, text, summary)
    saved = w.read(title)
    same = json.loads(saved) == json.loads(text) if title.endswith(".json") else saved.strip() == text.strip()
    print(f"sent {title}: {revision(title)['revid']} (was {base['revid']}), saved text matches: {same}")
    if not same:
        raise SystemExit(f"{title}: the saved text is not the draft")
    if keep:
        print("  local copy:", handover.save_local(title, saved))
