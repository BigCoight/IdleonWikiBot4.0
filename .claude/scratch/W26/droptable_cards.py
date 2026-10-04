"""Every drop table is cards (the maintainer, 2026-10-04): Module:Enemy's one
drop table call (enemy pages, shared DropTable pages, and Module:Bosses
through Template:EnemyDropTable) asks for upgrade cards, whatever its rows
read like. Built on the live text at rev 100214.

    python .claude/scratch/W26/droptable_cards.py          plan and diff
    python .claude/scratch/W26/droptable_cards.py --go     write
"""

import difflib
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Module:Enemy"
BASE = 100214
NL = chr(10)
OLD = "    local out = T.draw(frame, { name = 'drops', class = 'wikitable mw-collapsible CenterColumn1Image',"
NEW = NL.join(["    -- Always cards (the maintainer, W26), whatever the rows read like.",
               "    local out = T.draw(frame, { name = 'drops', form = 'upgrade', class = 'wikitable mw-collapsible CenterColumn1Image',"])

w = Wiki(DEFAULT_API)


def rev():
    got = w._call({"action": "query", "prop": "revisions", "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


now = rev()
if now["revid"] != BASE or now["user"] != "BigCoight":
    raise SystemExit(f"{TITLE} is at {now}, not {BASE}; nothing written")
live = w.read(TITLE)
if live.count(OLD) != 1:
    raise SystemExit("the drop table's draw call is not where expected; nothing written")
new = live.replace(OLD, NEW, 1)
print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=1)))
if "--check" in sys.argv:
    w.log_in(*upload.credentials(None, None))
    token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
    for name in ["Bamboo Spirit", "Green Mushroom", "Amarok"]:
        q = (f"=(function() local out = p.drops(mw.getCurrentFrame():newChild{{ title = 'Module:Enemy', "
             f"args = {{ enemy = '{name}' }} }}); return (out:find('gt%-up') and 'cards' or 'not cards') .. "
             f"' ' .. tostring(select(2, out:gsub('gt%-item', ''))) .. ' cards' end)()")
        got = w._call({"action": "scribunto-console", "title": TITLE + "/sandbox", "content": new, "question": q,
                       "token": token, "clear": "1"}, post=True)
        print("check", name, got.get("type"), got.get("return") or got.get("message"))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev()["revid"] != BASE:
    raise SystemExit(f"{TITLE} moved; nothing written")
w.edit(TITLE, new, "W26: every drop table drawn as cards")
(ROOT / "wiki" / "Module_Enemy.lua").write_text(w.read(TITLE), encoding="utf-8", newline=NL)
print("written", TITLE, rev()["revid"])
