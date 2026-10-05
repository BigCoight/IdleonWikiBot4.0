"""Create the three new pages, in order; stop at the first failure.

Each title must not exist when it is written; the saved text is written back to
the local file so the next edit starts from the wiki's copy.
"""
import json, pathlib, sys
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API

wt = pathlib.Path(r"C:/Users/AJZul/Desktop/IdleonWork/wt-W32")
PAGES = [
    ("Module:Bonuses/data.json", wt / "generated/exported/1.22/wiki/Bonuses-data.json", "json",
     "New: every bonus the game's stat formulas read, by name, and each stat's list"),
    ("Module:Bonuses", wt / "wiki/Module_Bonuses.lua", "",
     "New: draws bonus lists by stat and by name from Module:Bonuses/data.json"),
    ("Template:BonusModifiers", wt / "wiki/Template_BonusModifiers.wiki", "",
     "New: bonus lists drawn from the game's stat formulas"),
]
w = Wiki(DEFAULT_API)
for title, _, _, _ in PAGES:
    if w.read(title) is not None:
        sys.exit(f"{title} exists; nothing written")
w.log_in(*upload.credentials(None, None))
for title, path, model, summary in PAGES:
    if w.read(title) is not None:
        sys.exit(f"{title} appeared; stopping before it")
    text = path.read_text(encoding="utf-8")
    w.edit(title, text, summary, content_model=model)
    rev = w.revisions([title])[title]
    print("created", title, "rev", rev.revid if rev else None)
    saved = w.read(title)
    if path.suffix != ".json" and saved is not None:
        path.write_text(saved, encoding="utf-8")
