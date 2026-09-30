"""W18: the attack names move from the bot's data to Data:Boss Notes. Dry run unless --go.

1. ``Module:Bosses/data.json`` republished from 1.22: refused unless the live
   rows, with the names taken out, are the new rows.
2. ``Module:Bosses`` and ``Template:BossInfobox`` edited: refused unless the
   live text is what Part 2 sent and the revision has not moved.
3. ``Data:Boss Notes`` created: refused if the title exists.
4. The six boss sandbox pages purged, parsed and scanned.
"""

from __future__ import annotations

import difflib
import json
import pathlib
import re
import subprocess
import sys

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.boss import boss_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

SUMMARY = "W18: attack names are the wiki's notes on Data:Boss Notes; the data carries the game's damage alone"
#: The commit whose files Part 2 sent.
SENT = "706389af"
EDITED = [("Module:Bosses", "wiki/Module_Bosses.lua"), ("Template:BossInfobox", "wiki/Template_BossInfobox.wiki")]
NOTES = ("Data:Boss Notes", "wiki/Data_Boss_Notes.wiki")
SANDBOX = ["User:BigCoight/sandbox/Boss/" + one for one in
           ("Amarok", "Efaunt", "Chizoar", "Massive Troll", "Kattlekruk", "Emperor")]

w = Wiki(DEFAULT_API)


def revision(title: str) -> dict:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else {}


def sent(path: str) -> str:
    return subprocess.run(["git", "show", f"{SENT}:{path}"], capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def unnamed(data: dict) -> dict:
    for boss in data["bosses"]:
        boss.pop("attackNames", None)
        for difficulty in boss["difficulties"]:
            for attack in difficulty["attacks"]:
                attack.pop("name", None)
    return data


def same(a: object, b: object) -> bool:
    """Parsed values equal, numbers within 1e-12: the wiki re-lays JSON (60000.0 is saved as 60000,
    and a float past 1e16 as the integer its decimal spelling names)."""
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return abs(a - b) <= 1e-12 * max(abs(a), abs(b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b, strict=True))
    return a == b


problems: list[str] = []
page = boss_data(Source.for_version(Version("1.22", sections_root=pathlib.Path("generated/sections"))), "1.22")
live = json.loads(w.read(page.title) or "{}")
if not same(unnamed(live), json.loads(page.text)):
    problems.append(f"{page.title}: the live rows differ from the new ones beyond the names")
plan = [(page.title, page.text, page.content_model, revision(page.title))]
for title, path in EDITED:
    if (w.read(title) or "").strip() != sent(path).strip():
        problems.append(f"{title}: the live text is not what Part 2 sent")
    text = pathlib.Path(path).read_text(encoding="utf-8")
    plan.append((title, text, "", revision(title)))
    print("".join(difflib.unified_diff((w.read(title) or "").splitlines(True), text.splitlines(True), title,
                                       title + " (new)")))
if w.read(NOTES[0]) is not None:
    problems.append(f"{NOTES[0]} exists")
plan.append((NOTES[0], pathlib.Path(NOTES[1]).read_text(encoding="utf-8"), "", {}))
for title, text, _, base in plan:
    print(f"  {len(text):7,} bytes  {title}  (rev {base.get('revid', 'new')}, {base.get('user', '')})")
if problems:
    print("\nREFUSED:\n  " + "\n  ".join(problems))
    raise SystemExit(1)
if not go:
    print("\nnothing was sent. Pass --go to send it.")
    raise SystemExit(0)

w.log_in(*upload.credentials(None, None))
for title, text, model, base in plan:
    if revision(title).get("revid") != base.get("revid"):
        print(f"  REFUSE {title}: it moved since it was read")
        continue
    w.edit(title, text, SUMMARY, content_model=model) if model else w.edit(title, text, SUMMARY)
    print(f"  wrote  {title}")
w._call({"action": "purge", "titles": "|".join(SANDBOX), "forcelinkupdate": "1"}, post=True)
for title in SANDBOX:
    html = w._call({"action": "parse", "page": title, "prop": "text"}, post=True)["parse"]["text"]["*"]
    errors = len(re.findall(r'class="error"|scribunto-error', html))
    bad = html.count("BAD NUMBER") + html.count("1 in INF")
    wiki_names = html.count("Attack names are the wiki")
    print(f"  render {title}: errors {errors}, bad numbers {bad}, sections naming the wiki's names {wiki_names}")
