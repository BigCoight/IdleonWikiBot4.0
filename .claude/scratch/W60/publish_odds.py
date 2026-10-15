"""The raid win chances: the Tournament data page's odds table, the module's layout and the Raids page's text.

    python .claude/scratch/W60/publish_odds.py <scratch dir> [--go]
"""
import json
import os
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

SP = sys.argv[1]
GO = "--go" in sys.argv
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def revid(title: str) -> int:
    g = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(g["query"]["pages"].values()))["revisions"][0]["revid"])


DATA, MODULE, ARTICLE = "Module:Tournament/data.json", "Module:Tournament", "Tournament/Raids"
base = {t: revid(t) for t in (DATA, MODULE, ARTICLE)}
live_data = json.loads(w.read(DATA) or "")
fresh = json.load(open(os.path.join(SP, "Tournament.data.json"), encoding="utf8"))
data = json.loads(json.dumps(live_data))
data["_tables"]["odds"] = fresh["_tables"]["odds"]
assert {k: v for k, v in data["_tables"].items() if k != "odds"} == live_data["_tables"]
module = open(os.path.join(SP, "Tournament.draft.lua"), encoding="utf8", newline="").read()
assert (w.read(MODULE) or "").replace("\r\n", "\n") == open("wiki/Module_Tournament.lua", encoding="utf8", newline="").read().replace("\r\n", "\n")
article = (w.read(ARTICLE) or "").replace("\r\n", "\n")
anchor = "==Raids==\n"
assert article.count(anchor) == 1
text = (
    "Each tab ends with the chance of winning that raid, for a total of pet power and a number of pets. "
    "A pet wins a duel with its power over the two pets' combined power: a 150 power pet against a 50 power pet wins "
    "150 in 200, or 75%. How a whole army is matched is not in the game's files, so the table is an estimate on the simplest "
    "way: the front pets of the two armies duel, the winner stays and the loser is out, your pets all have the same power "
    "(the total over the number of pets), the raid's pets come in the roster's order, and you win when none is left.\n"
)
new_article = article.replace(anchor, anchor + text, 1)
print(base, "odds rows", len(data["_tables"]["odds"]["rows"]), "| module", 4011, "->", len(module), "| article", len(article), "->", len(new_article))
if GO:
    for title, body, summary in (
        (DATA, json.dumps(data, indent="\t", ensure_ascii=False), "Raids: the win chance by total pet power and number of pets"),
        (MODULE, module, "Raids: the win chance table in each tab"),
        (ARTICLE, new_article, "Raids: how the win chance is estimated"),
    ):
        if revid(title) != base[title]:
            raise SystemExit(f"{title} moved")
        w.edit(title, body, summary)
        saved = w.read(title) or ""
        assert (json.loads(saved) == data) if title == DATA else saved.replace("\r\n", "\n").strip() == body.replace("\r\n", "\n").strip()
        print("saved", title)
    open("wiki/Module_Tournament.lua", "w", encoding="utf8", newline="").write(module)
    w.purge([ARTICLE, "Tournament"] + w.embedded_in(MODULE))
