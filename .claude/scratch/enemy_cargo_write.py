"""Put the Cargo version of the enemy pages on the wiki, one phase at a time.

    python .claude/scratch/enemy_cargo_write.py templates         dry run of the phase
    python .claude/scratch/enemy_cargo_write.py templates --go    write it

Phases, in order:

- ``templates``: create Template:EnemyStore and Template:EnemyDropStore;
  replace Module:Enemy, Template:EnemyInfobox, Template:EnemyDropTable,
  Template:EnemyNote and Module:Enemy/data.json. The maintainer then creates
  the EnemyData, EnemyDrops and EnemyNotes tables.
- ``data``: create Data:Enemies and Data:Enemy Drops, whose saves store the rows.
- ``sandbox``: redraw the sandbox pages as the migration now writes them.

A new page must be free when it is written. An existing page is replaced only
where its live text is exactly what the bot last saved (``BASE`` and
``BASES``), and its revision has not moved since it was read.
"""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys
import time

phase = sys.argv[1] if len(sys.argv) > 1 else ""
go = "--go" in sys.argv
sys.argv = sys.argv[:1]
sys.path.insert(0, ".claude/scratch")
import enemy_migrate as mig  # noqa: E402  (its main() runs a dry run on import)

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.enemy import enemy_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

#: The commit holding what the bot last wrote to each page it replaces: the
#: sandbox write, and for Module:Enemy the text it saved before the nav fix.
BASE = "526a38e3"
BASES = {"wiki/Module_Enemy.lua": "b721a997"}
SUMMARY = "W15: the enemy pages drawn from Cargo tables of their own (EnemyData, EnemyDrops)"
SANDBOX = "User:BigCoight/sandbox/Enemy/"
#: The sandbox pages `enemy_sandbox.py` wrote: one article of each kind, and Verminous.
SAMPLES = ["Frog", "Baba Yaga", "King Doot", "Fallen Meteor", "Shell Snake", "Ghost (Event)", "Purple Mushroom",
           "Rift Slug", "Ancientfish", "Crystal Carrot", "Crystal Glunko", "Pincermin", "Baby Troll", "Trench Fish",
           "Snowman", "Verminous"]


def local(path: str) -> str:
    return pathlib.Path(path).read_text(encoding="utf-8")


def based(path: str) -> str:
    return subprocess.run(["git", "show", f"{BASES.get(path, BASE)}:{path}"], capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


def revision(title: str) -> dict | None:
    got = mig.w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user|content",
                       "rvslots": "main"})
    page = next(iter(got["query"]["pages"].values()))
    if "missing" in page:
        return None
    one = page["revisions"][0]
    return {"revid": one["revid"], "user": one["user"], "text": one["slots"]["main"]["*"]}


data_page = enemy_data(Source.for_version(Version("1.22", sections_root=pathlib.Path("generated/sections"))), "1.22")
plan: list[tuple[str, str, str, str | None]] = []  # title, new text, content model, text it must replace
if phase == "templates":
    plan += [("Template:EnemyStore", local("wiki/Template_EnemyStore.wiki"), "", None),
             ("Template:EnemyDropStore", local("wiki/Template_EnemyDropStore.wiki"), "", None)]
    for title, path in (("Module:Enemy", "wiki/Module_Enemy.lua"),
                        ("Template:EnemyInfobox", "wiki/Template_EnemyInfobox.wiki"),
                        ("Template:EnemyDropTable", "wiki/Template_EnemyDropTable.wiki"),
                        ("Template:EnemyNote", "wiki/Template_EnemyNote.wiki")):
        plan.append((title, local(path), "", based(path)))
    old = revision(data_page.title)
    plan.append((data_page.title, data_page.text, data_page.content_model, old["text"] if old else None))
elif phase == "data":
    plan += [("Data:Enemies", local("wiki/Data_Enemies.wiki"), "", None),
             ("Data:Enemy Drops", local("wiki/Data_Enemy_Drops.wiki"), "", None)]
elif phase == "sandbox":
    rows = mig.rows_by_page()
    for title in SAMPLES:
        live = mig.w.read(title)
        new = (mig.build(title, live, rows[title], sandbox=True)[0] if live is not None
               else f"{{{{EnemyInfobox|enemy={title}}}}}\n{{{{EnemyDropTable|enemy={title}}}}}\n")
        new = re.sub(r"\[\[\s*Category:[^\]]*\]\]\n?", "", new)
        old = revision(SANDBOX + title)
        plan.append((SANDBOX + title, new, "", old["text"] if old else None))
else:
    raise SystemExit("name a phase: templates, data or sandbox")

checked = []
for title, text, model, replaces in plan:
    now = revision(title)
    if replaces is None:
        state = "free" if now is None else "EXISTS -- refused"
    elif now is None:
        state = "MISSING -- refused"
    elif now["text"].strip() != replaces.strip():
        state = f"CHANGED since the bot saved it (last {now['user']}) -- refused"
    elif now["text"].strip() == text.strip():
        state = "unchanged -- skipped"
    else:
        state = f"replace (last {now['user']})"
    checked.append((title, text, model, state, now["revid"] if now else None))
    print(f"  {len(text):8,} bytes  {title}  ({state})")
if not go:
    print("\nnothing was sent. Pass --go to write this phase.")
    raise SystemExit(0)

mig.w.log_in(*upload.credentials(None, None))
for title, text, model, state, revid in checked:
    if not state.startswith(("free", "replace")):
        continue
    now = revision(title)
    if (now["revid"] if now else None) != revid:
        print(f"  REFUSE {title}: it moved while being checked")
        continue
    if model:
        mig.w.edit(title, text, SUMMARY, content_model=model)
    else:
        mig.w.edit(title, text, SUMMARY)
    print(f"  wrote  {title}")
    time.sleep(0.3)
