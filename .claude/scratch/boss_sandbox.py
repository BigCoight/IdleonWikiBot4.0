"""Part 2 of W18: the boss data and templates on the wiki, and the ten articles drawn in the sandbox.

    python .claude/scratch/boss_sandbox.py        dry run: the plan and the diffs, nothing sent
    python .claude/scratch/boss_sandbox.py --go   send it

In order:

1. ``Module:Bosses/data.json`` is created from 1.22, and ``Module:Enemy/data.json``
   republished from 1.22. The republish is refused unless the live rows differ
   from the new ones in the boss monsters alone.
2. ``Module:Bosses`` and the four boss templates are created from their local
   files; a title that exists is refused.
3. ``Module:Enemy`` and ``Template:EnemyDropTable`` are edited on the live text:
   refused unless the live text is the one the local change was made on, and
   unless the revision is unchanged when saving. The saved text is written back.
4. ``Data:Enemies`` and ``Data:Enemy Drops`` are null-edited, which re-stores
   ``EnemyData`` and ``EnemyDrops``.
5. One sandbox page per article, ``User:BigCoight/sandbox/Boss/<title>``, holding
   the article as the migration would write it.
6. Every sandbox page is parsed and scanned for errors, ``<BAD NUMBER>``, ``1 in
   INF`` and leaked braces.
"""

from __future__ import annotations

import difflib
import json
import pathlib
import re
import subprocess
import sys
import time

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
import boss_migrate as mig  # noqa: E402
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.boss import boss_data  # noqa: E402
from idleonwikibot.core.wiki.subjects.enemy import enemy_data, enemy_rows  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

SUMMARY = "W18: the boss pages drawn from Module:Bosses/data.json"
#: The base the local change to each edited page was made on: the commit before W18's Lua.
BASE = "0c16bf16"
NEW = [
    ("Module:Bosses", "wiki/Module_Bosses.lua"),
    ("Template:BossInfobox", "wiki/Template_BossInfobox.wiki"),
    ("Template:BossDropTable", "wiki/Template_BossDropTable.wiki"),
    ("Template:BossSpawnTable", "wiki/Template_BossSpawnTable.wiki"),
    ("Template:EmperorShowdowns", "wiki/Template_EmperorShowdowns.wiki"),
]
EDITED = [("Module:Enemy", "wiki/Module_Enemy.lua"), ("Template:EnemyDropTable", "wiki/Template_EnemyDropTable.wiki")]
DATA_PAGES = ["Data:Enemies", "Data:Enemy Drops"]
BOSS_IDS = {f"{prefix}{letter}" for prefix in ("wolf", "Boss2", "Boss3", "Boss4", "Boss5", "Boss6") for letter in "ABC"}

w = Wiki(DEFAULT_API)
source = Source.for_version(Version("1.22", sections_root=pathlib.Path("generated/sections")))


def revision(title: str) -> dict | None:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else None


def based(path: str) -> str:
    return subprocess.run(["git", "show", f"{BASE}:{path}"], capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


plan: list[tuple[str, str, str, str]] = []   # (kind, title, text, content model)
problems: list[str] = []

bosses_page = boss_data(source, "1.22")
plan.append(("create", bosses_page.title, bosses_page.text, bosses_page.content_model))
enemy_page = enemy_data(source, "1.22")
live_rows = json.loads(w.read(enemy_page.title) or "{}")
new_rows = json.loads(enemy_page.text)
old = {one["id"]: one for one in live_rows.get("enemies", [])}
fresh = {one["id"]: one for one in new_rows["enemies"]}
outside = sorted(key for key in set(old) | set(fresh) if key not in BOSS_IDS and old.get(key) != fresh.get(key))
if outside or live_rows.get("tables") != new_rows["tables"]:
    problems.append(f"Module:Enemy/data.json differs outside the bosses: {outside[:10]}")
changed = sorted(key for key in set(old) | set(fresh) if old.get(key) != fresh.get(key))
plan.append(("republish", enemy_page.title, enemy_page.text, enemy_page.content_model))

for title, path in NEW:
    plan.append(("create", title, pathlib.Path(path).read_text(encoding="utf-8"), ""))
edits: dict[str, dict] = {}
for title, path in EDITED:
    live = w.read(title) or ""
    base = based(path)
    if live.strip() != base.strip():
        problems.append(f"{title}: the live text is not the one the change was made on")
    edits[title] = revision(title) or {}
    plan.append(("edit", title, pathlib.Path(path).read_text(encoding="utf-8"), ""))

enemies, _ = enemy_rows(source)
by_id = {one["id"]: one for one in enemies}
data = json.loads(bosses_page.text)
for title in mig.BOSSES + mig.WORLD_BOSSES:
    boss = next((one for one in data["bosses"] if one["page"] == title), None)
    spawn = next((one for one in data["worldBosses"] if one["name"] == title), None)
    rows = [by_id[one["id"]] for one in boss["difficulties"]] if boss else []
    text, _, refused = mig.build(title, w.read(title) or "", boss, rows, spawn, sandbox=True)
    problems += [f"{title}: {one}" for one in refused]
    plan.append(("sandbox", mig.SANDBOX + title, text, ""))

print(f"Module:Enemy/data.json: {len(changed)} rows change, all bosses: {changed}")
for kind, title, text, _ in plan:
    state = "exists" if w.read(title) is not None else "free"
    print(f"  {kind:9} {len(text):8,} bytes  {title}  ({state})")
    if kind == "edit":
        live = w.read(title) or ""
        diff = "".join(difflib.unified_diff(live.splitlines(True), text.splitlines(True), title, title + " (new)"))
        print(diff)
for title in DATA_PAGES:
    print(f"  null edit          {title}")
if problems:
    print("\nREFUSED:\n  " + "\n  ".join(problems))
    raise SystemExit(1)
if not go:
    print("\nnothing was sent. Pass --go to send it.")
    raise SystemExit(0)

w.log_in(*upload.credentials(None, None))
for kind, title, text, model in plan:
    exists = w.read(title) is not None
    if kind in ("create", "sandbox") and exists:
        print(f"  REFUSE {title}: it exists")
        continue
    if kind == "edit" and (revision(title) or {}).get("revid") != edits[title].get("revid"):
        print(f"  REFUSE {title}: it moved since it was read")
        continue
    w.edit(title, text, SUMMARY, content_model=model) if model else w.edit(title, text, SUMMARY)
    print(f"  wrote  {title}")
    if kind == "edit":
        path = dict(EDITED)[title]
        pathlib.Path(path).write_text(w.read(title) or "", encoding="utf-8")
    time.sleep(0.3)
for title in DATA_PAGES:
    print(f"  null edit {title}: {w.null_edit(title, SUMMARY)}")

for _, title, _, _ in [one for one in plan if one[0] == "sandbox"]:
    html = w._call({"action": "parse", "page": title, "prop": "text"}, post=True)["parse"]["text"]["*"]
    errors = len(re.findall(r'class="error"|scribunto-error', html))
    bad = html.count("BAD NUMBER") + html.count("1 in INF")
    leaked = len(re.findall(r"\{\{|\}\}|\|\*\}\}", re.sub(r"<[^>]+>", "", html)))
    print(f"  render {title}: errors {errors}, bad numbers {bad}, leaked braces {leaked}")
