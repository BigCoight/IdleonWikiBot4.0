"""Send the Divinity God Ranks rows, the Worlds lock rows and the Worlds article edit: each on the live
text, revision-guarded, then re-read and the local copy synced."""
import json
import subprocess
import sys

ONLY = sys.argv[1:]

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki import handover
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

w = Wiki(DEFAULT_API)


def revision(title):
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def rebuild(script, title):
    subprocess.run([sys.executable, script, *([title] if script == "build_articles.py" else [])], check=True)


SENDS = [
    ("Module:Arcade", "build_modules.py", "draft-Module_Arcade.txt", "live-Module_Arcade.txt",
     "Bucket tabs named from the data; a note under a chance the game's bucket panel states otherwise", True),
    ("Module:Divinity", "build_modules.py", "draft-Module_Divinity.txt", "live-Module_Divinity.txt",
     "godRanks: the bonuses God Rank scales, drawn as a list from the data", True),
    ("Divinity", "build_articles.py", "draft-Divinity.txt", "live-Divinity.txt",
     "God Ranks: the list now drawn from the game by Module:Divinity", False),
    ("BallJoePickle", "build_articles.py", "draft-BallJoePickle.txt", "live-BallJoePickle.txt",
     "Arcade source now drawn from the game's data, with its bucket and chance", False),
    ("Module:Bonuses", "build_modules.py", "draft-Module_Bonuses.txt", "live-Module_Bonuses.txt",
     "World icons: the game's own icons enlarged pixel by pixel, drawn at their own size", True),
    ("Module:ItemSources", "build_modules.py", "draft-Module_ItemSources.txt", "live-Module_ItemSources.txt",
     "An Arcade prize's source names its bucket after the Arcade link", True),
]

w.log_in(*upload.credentials(None, None))
for title, script, draft, live_copy, summary, keep in SENDS:
    if ONLY and title not in ONLY:
        continue
    base = revision(title)
    if live_copy is not None:
        # The module drafts were built on a saved copy: it must still be the live text.
        assert open(live_copy, encoding="utf-8").read() == w.read(title), f"{title} changed since its draft"
    rebuild(script, title)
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
