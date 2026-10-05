"""Publish local wiki/ files over their live pages, each guarded.

A page is written only when its live text is the committed copy (HEAD), so an
edit made on the wiki since the last sync refuses it; the revision is checked
again just before the save. The chain stops at the first refusal.

    python publish_pages.py "Summary" Module:ItemSources=wiki/Module_ItemSources.lua ...
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[3]))
sys.path.insert(0, str(HERE.parent))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from retire_datarow import revision, save  # noqa: E402

summary, pairs = sys.argv[1], [a.split("=", 1) for a in sys.argv[2:]]
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
for title, file in pairs:
    synced = subprocess.run(["git", "show", f"HEAD:{file}"], capture_output=True, text=True,
                            encoding="utf-8", check=True).stdout
    revid, live = revision(w, title)
    if live.strip() != synced.strip():
        sys.exit(f"{title}: changed on the wiki since the last sync; stopped")
    new = Path(file).read_text(encoding="utf-8")
    if not save(w, title, revid, new, summary):
        sys.exit(f"{title}: moved before the save; stopped")
    print(f"{title}: saved")
