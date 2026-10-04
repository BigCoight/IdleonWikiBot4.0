"""Rewrites W26's own sandbox pages from their local files, each guarded by
the revid it was last written at, and renders the sheet before saving it.

    python .claude/scratch/W26/update_sandbox.py TITLE=REVID ... [--go]

TITLE=new creates a page that must not exist yet.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
SHEET = "User:BigCoight/sandbox/Card Review"
FILES = {
    SHEET: ("sheet.wiki", ""),
    f"{SHEET}/styles.css": ("cards.css", "sanitized-css"),
    "Module:GameTable/sandbox": ("Module_GameTable_sandbox.lua", ""),
    "Module:GameTable/review": ("Module_GameTable_review.lua", ""),
    "Module:Anvil/sandbox": ("Module_Anvil_sandbox.lua", ""),
    "Module:Events/sandbox": ("Module_Events_sandbox.lua", ""),
    "Module:Dungeon/sandbox": ("Module_Dungeon_sandbox.lua", ""),
    "Module:Colosseum/sandbox": ("Module_Colosseum_sandbox.lua", ""),
    "Module:Laboratory/sandbox": ("Module_Laboratory_sandbox.lua", ""),
    "Module:Skilling/sandbox": ("Module_Skilling_sandbox.lua", ""),
    "Module:Breeding/sandbox": ("Module_Breeding_sandbox.lua", ""),
    "Module:Alchemy/sandbox": ("Module_Alchemy_sandbox.lua", ""),
    "Module:Construction/sandbox": ("Module_Construction_sandbox.lua", ""),
    "Module:Dungeons/sandbox": ("Module_Dungeons_sandbox.lua", ""),
    "Module:Obols/sandbox": ("Module_Obols_sandbox.lua", ""),
    "Module:Caverns/sandbox": ("Module_Caverns_sandbox.lua", ""),
    "Module:GameTable/sandbox/titles.json": ("titles.json", "json"),
}
GO = "--go" in sys.argv
asked = dict(one.rsplit("=", 1) for one in sys.argv[1:] if "=" in one)
w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values())).get("revisions", [None])[0]


def moved(title, base):
    now = rev(title)
    return now is not None if base == "new" else (now is None or now["revid"] != int(base))


for title, base in asked.items():
    now = rev(title)
    if moved(title, base):
        raise SystemExit(f"{title} is at {now}, not {base}; nothing written")
    print(title, "new" if base == "new" else f"at {base}, last {now['user']}")
if not GO:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
for title, base in sorted(asked.items(), key=lambda one: one[0] == SHEET):
    local, model = FILES[title]
    text = (HERE / local).read_text(encoding="utf-8")
    if title == SHEET:
        sys.path.insert(0, str(HERE))
        page = w._call({"action": "parse", "title": SHEET, "text": text, "prop": "text", "contentmodel": "wikitext"},
                       post=True)["parse"]["text"]["*"]
        if 'class="error' in page or "scribunto-error" in page:
            raise SystemExit("the sheet's render holds an error; sheet not written")
    if moved(title, base):
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, text, "W26: review sheet sandbox", content_model=model)
    print("written", title, rev(title)["revid"])
