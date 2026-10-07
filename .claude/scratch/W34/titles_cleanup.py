"""Remove the converted subjects' entries from Module:GameTable/titles.json. Dry run without --go.

    python .claude/scratch/W34/titles_cleanup.py Subject ... [--go]

A declared table states its own caption, so a converted module's default
titles are read by nothing. Every key naming one of the subjects' modules is
removed, line by line so the page keeps its layout; the page is built on its
live text, refused if its revision moved or its last editor is not the bot's
account, and the local copy is synced after.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot import subjects as package  # noqa: E402
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.subject import discover  # noqa: E402

TITLE, LOCAL, ACCOUNT = "Module:GameTable/titles.json", Path("wiki/Module_GameTable_titles.json"), "BigCoight"
names = [one for one in sys.argv[1:] if not one.startswith("--")]
go = "--go" in sys.argv
found = [one for one in discover(package) if one.__name__ in names]
assert len(found) == len(names), f"not all declared: {names}"
modules = {one.wiki_name() for one in found}
#: A module keeping functions of its own keeps their titles: only its declared tables' go.
HERE = Path(__file__).parent
keeps = {one.wiki_name(): set(one.tables()) for one in found if (HERE / f"kept_{one.wiki_name()}.lua").exists()}


def converted(key: str) -> bool:
    module, _, table = key.partition("|")
    return module in modules and (module not in keeps or table in keeps[module])


w = Wiki(DEFAULT_API)
live = w.revisions([TITLE])[TITLE]
if live.user != ACCOUNT:
    raise SystemExit(f"STOPPED: {TITLE} last edited by {live.user}")
lines = live.text.split("\n")
kept, removed = [], []
for line in lines:
    key = re.match(r'\s*"([^"]+)":', line)
    if key and converted(key.group(1)):
        removed.append(line.strip())
    else:
        kept.append(line)
# The entry now last in the object takes no comma.
for at in range(len(kept) - 1, -1, -1):
    if kept[at].strip() == "}":
        before = at - 1
        while before >= 0 and not kept[before].strip():
            before -= 1
        kept[before] = kept[before].rstrip().rstrip(",")
        break
text = "\n".join(kept)
assert json.loads(text) == {k: v for k, v in json.loads(live.text).items() if not converted(k)}
print(f"{TITLE} rev {live.revid}: {len(removed)} entries removed")
for one in removed:
    print("  -", one)
if not go:
    print("dry run; nothing written")
    raise SystemExit(0)
w.log_in(*upload.credentials(None, None))
now = w.revisions([TITLE])[TITLE]
if now.revid != live.revid or now.user != ACCOUNT:
    raise SystemExit(f"STOPPED: {TITLE} is rev {now.revid} by {now.user}, planned on {live.revid}")
w.edit(TITLE, text, "Default titles: the declared tables' entries removed; each states its own caption")
after = w.revisions([TITLE])[TITLE]
assert json.loads(after.text) == json.loads(text)
LOCAL.write_text(after.text, encoding="utf-8")
print(f"  saved {TITLE} rev {after.revid}; local copy synced")
