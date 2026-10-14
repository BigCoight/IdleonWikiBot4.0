"""Replace the Pack Mule Crafter Guide section of the live Tasks/Blunder Hills with the regenerated one.

    python .claude/scratch/W60/update_guide.py <guide.wiki> [--go]
"""
import sys
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

TITLE = "Tasks/Blunder Hills"
GO = "--go" in sys.argv
guide = open(sys.argv[1], encoding="utf8", newline="").read().replace("\r\n", "\n").rstrip("\n") + "\n"
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def revid() -> int:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


base = revid()
live = (w.read(TITLE) or "").replace("\r\n", "\n")
start, end = "==Pack Mule Crafter Guide==", "{{#invoke:Tasks|task|world=0|position=5|caption=Stamp Coolection}}"
assert live.count(start) == 1 and live.count(end) == 1
a, b = live.index(start), live.index(end)
new = live[:a] + guide + "\n" + live[b:]
print(f"revid {base}: section {b - a} -> {len(guide) + 1} bytes; page {len(live)} -> {len(new)}")
if GO:
    if revid() != base:
        raise SystemExit("moved")
    w.edit(TITLE, new, "Pack Mule Crafter Guide: the tables drawn from the recipes by a module")
    assert (w.read(TITLE) or "").replace("\r\n", "\n").strip() == new.strip()
    w.purge([TITLE])
    print("saved")
