"""W23: the four live edits. Dry run by default; --go writes.

Each edit is a scripted replacement on the live text (w23_live_diffs.plan), the
revision is re-read right before saving, and the saved text is written back to
the local copy named in wiki/_pages.json. Before and after renders of one page
of each kind are scanned and stored under .claude/scratch/w23_live/.
"""
import json, pathlib, re, sys
sys.path.insert(0, ".claude/scratch"); sys.path.insert(0, ".")
import w23_live_diffs as d
from idleonwikibot.core.wiki import upload

go = "--go" in sys.argv
w = d.w
OUT = pathlib.Path(".claude/scratch/w23_live"); OUT.mkdir(exist_ok=True)
SAMPLES = {"system": "Bosses", "farming": "Farming", "npc": "Scripticus", "item": "Copper Ore", "enemy": "Frog"}
files = {m["title"]: m["file"] for m in json.load(open("wiki/_pages.json", encoding="utf-8"))}

def render(title):
    h = w._call({"action": "parse", "page": title, "prop": "text"})["parse"]["text"]["*"]
    body = re.sub(r"<style.*?</style>|<!--.*?-->", "", h, flags=re.S)
    return {"error": 'class="error"' in h or "scribunto-error" in h, "bar": "Drawn from game data" in body,
            "old_box": "messagebox" in body and "drawn from game data" in body, "len": len(h)}

def snap(tag):
    got = {k: render(t) for k, t in SAMPLES.items()}
    (OUT / f"{tag}.json").write_text(json.dumps(got, indent=1))
    print(tag, got)

plan = d.plan()
if not go:
    for t, ((rid, user, old), new) in plan.items():
        print(f"{t}: rev {rid} by {user}; {len(old)} -> {len(new)} chars")
    raise SystemExit("dry run")
snap("before")
w.log_in(*upload.credentials(None, None))
for title, ((rid, user, old), new) in plan.items():
    now = w.revisions([title])[title]
    if now.revid != rid:
        raise SystemExit(f"{title} moved ({rid} -> {now.revid}); stopped")
    w.edit(title, new, "W23: the data notice is one narrow bar on every page that draws bot data")
    saved = w.revisions([title])[title].text
    if title in files:
        pathlib.Path("wiki", files[title]).write_text(saved, encoding="utf-8", newline="\n")
    print("wrote", title, "rev", w.revisions([title])[title].revid)
