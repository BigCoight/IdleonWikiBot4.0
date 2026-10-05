import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API)
t = "Module:TableNotes"
def rev():
    g = w._call({"action":"query","prop":"revisions","titles":t,"rvprop":"ids|user","rvlimit":"1"})
    return next(iter(g["query"]["pages"].values()))["revisions"][0]
new = (ROOT/"wiki/Module_TableNotes.lua").read_text(encoding="utf-8").replace("\r\n","\n")
r = rev(); assert r["revid"] == 101418 and r["user"].startswith("BigCoight"), r
old = w.read(t)
w.log_in(*upload.credentials(None, None))
assert rev()["revid"] == 101418
w.edit(t, new, "Notice: name only what a notes-page call names, in a page variable")
print("written", rev())
open(ROOT/".claude/scratch/W31/TableNotes_101418.lua","w",encoding="utf-8").write(old)
