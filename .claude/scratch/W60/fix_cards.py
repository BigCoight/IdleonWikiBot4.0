"""Layout fix on the live Module:Sneaking: the card's name and picture in their own columns, the title column kept."""
import sys
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

GO = "--go" in sys.argv
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": "Module:Sneaking", "rvprop": "ids|user", "rvlimit": "1"})
rev = next(iter(got["query"]["pages"].values()))["revisions"][0]
print("revid", rev["revid"], rev["user"])
live = (w.read("Module:Sneaking") or "").replace("\r\n", "\n")
steps = [
    ("form = 'upgrade', title = false, caption", "form = 'upgrade', caption"),
    ("columns = { { id = 'upgrade', head = 'Upgrade' }, { id = 'requires', head = 'Requires' },",
     "columns = { { id = 'name', head = 'Upgrade' }, { id = 'picture', head = 'Picture', role = 'image' },\n                    { id = 'requires', head = 'Requires' },"),
    ("            upgrade = '[[File:' .. one.name .. '.png|link=]]<br>' .. one.name,\n",
     "            name = one.name,\n            picture = '[[File:' .. one.name .. '.png|link=]]',\n"),
]
new = live
for old, repl in steps:
    assert new.count(old) == 1, old
    new = new.replace(old, repl, 1)
print(len(live), "->", len(new))
if GO:
    again = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": "Module:Sneaking", "rvprop": "ids", "rvlimit": "1"})
    if next(iter(again["query"]["pages"].values()))["revisions"][0]["revid"] != rev["revid"]:
        raise SystemExit("Module:Sneaking moved")
    w.edit("Module:Sneaking", new, "Upgrade cards: name and picture at the top")
    saved = (w.read("Module:Sneaking") or "").replace("\r\n", "\n")
    assert saved.strip() == new.strip()
    open("wiki/Module_Sneaking.lua", "w", encoding="utf8", newline="").write(saved)
    users = w.embedded_in("Module:Sneaking")
    w.purge(users + ["Sneaking"])
    print("saved; purged", len(users) + 1)
