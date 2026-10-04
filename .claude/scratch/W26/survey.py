"""Read-only survey: live state of Module:GameTable, its stylesheet and the
modules and articles that draw through it."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user|timestamp", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values())).get("revisions", [None])[0]


for title, local in [("Module:GameTable", "wiki/Module_GameTable.lua"),
                     ("Template:GameTable/styles.css", "wiki/Template_GameTable_styles.css"),
                     ("Module:GameTable/sandbox", None), ("Module:Anvil", "wiki/Module_Anvil.lua")]:
    live = w.read(title)
    same = None if local is None or live is None else live.strip() == Path(local).read_text(encoding="utf-8").strip()
    print(title, rev(title), "same as local:", same)

mods, c = [], {}
while True:
    r = w._call({"action": "query", "format": "json", "list": "allpages", "apnamespace": "828",
                 "aplimit": "500", **c})
    mods += [p["title"] for p in r["query"]["allpages"]]
    if "continue" not in r:
        break
    c = r["continue"]
names = [m for m in mods if not m.endswith(".json")]
texts = {}
for i in range(0, len(names), 50):
    texts.update(w.read_many(names[i:i + 50]))
users = sorted(m for m, t in texts.items() if t and re.search(r"require\(\s*['\"]Module:GameTable['\"]", t))
print(len(users), "modules require Module:GameTable")
draws = {m: len(re.findall(r"T\.draw\(|\.draw\(frame|\.cards\(frame", texts[m])) for m in users}
emb = w.embedded_in("Module:GameTable")
print(len(emb), "pages transclude Module:GameTable")
json.dump({"modules": draws, "pages": emb}, open(HERE / "survey.json", "w", encoding="utf-8"), indent=1)
