"""Put the enemy templates on the wiki and draw sample articles in the sandbox.

    python .claude/scratch/enemy_sandbox.py        dry run: the plan, and the drafts under scratch/enemy_sandbox/
    python .claude/scratch/enemy_sandbox.py --go   create them

Creates four new presentation pages from their local files (Module:Enemy,
Template:EnemyInfobox, Template:EnemyDropTable, Template:EnemyNote) and one
sandbox page per sample article, holding that article as the migration would
write it, with `enemy=` naming the monster. Every title must be free at the
moment it is written: a page that exists is refused, never overwritten.
`Module:Enemy/data.json` goes first, built from 1.22 under the JSON content model.
"""

from __future__ import annotations

import pathlib
import re
import sys
import time

sys.argv, go = sys.argv[:1], "--go" in sys.argv
sys.path.insert(0, ".claude/scratch")
import enemy_migrate as mig  # noqa: E402  (its main() runs a dry run on import)
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.enemy import enemy_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

SANDBOX = "User:BigCoight/sandbox/Enemy/"
#: One article of each kind: type, scaled, condition on a drop, title, name clash.
SAMPLES = ["Frog", "Baba Yaga", "King Doot", "Fallen Meteor", "Shell Snake", "Ghost (Event)", "Purple Mushroom",
           "Rift Slug", "Ancientfish", "Crystal Carrot", "Crystal Glunko", "Pincermin", "Baby Troll", "Trench Fish",
           "Snowman"]
#: Monsters with no article yet, drawn as the page Part 3 creates.
NEW = ["Verminous"]
PAGES = [
    ("Module:Enemy", "wiki/Module_Enemy.lua", ""),
    ("Template:EnemyInfobox", "wiki/Template_EnemyInfobox.wiki", ""),
    ("Template:EnemyDropTable", "wiki/Template_EnemyDropTable.wiki", ""),
    ("Template:EnemyNote", "wiki/Template_EnemyNote.wiki", ""),
]
SUMMARY = "W15: the enemy templates, drawn from Module:Enemy/data.json"
DRAFTS = pathlib.Path(".claude/scratch/enemy_sandbox")
DRAFTS.mkdir(exist_ok=True)

rows = mig.rows_by_page()
# The data page, built from 1.22 alone. `wiki-data` builds every subject first,
# and one of them reads builds this worktree does not hold.
DATA_PAGE = enemy_data(Source.for_version(Version("1.22", sections_root=pathlib.Path("generated/sections"))), "1.22")
plan = [(DATA_PAGE.title, DATA_PAGE.text, DATA_PAGE.content_model)]
plan += [(title, pathlib.Path(path).read_text(encoding="utf-8"), model) for title, path, model in PAGES]
for title in SAMPLES:
    new, _, problems = mig.build(title, mig.w.read(title), rows[title], sandbox=True)
    if problems:
        raise SystemExit(f"{title}: {problems}")
    # A sandbox page is filed under no category; the article's own links stay on the article.
    new = re.sub(r"\[\[\s*Category:[^\]]*\]\]\n?", "", new)
    (DRAFTS / (re.sub(r"[^\w]+", "_", title) + ".wiki")).write_text(new, encoding="utf-8")
    plan.append((SANDBOX + title, new, ""))

for title in NEW:
    draft = f"{{{{EnemyInfobox|enemy={title}}}}}\n{{{{EnemyDropTable|enemy={title}}}}}\n"
    (DRAFTS / (re.sub(r"[^\w]+", "_", title) + ".wiki")).write_text(draft, encoding="utf-8")
    plan.append((SANDBOX + title, draft, ""))

for title, text, _ in plan:
    state = "free" if mig.w.read(title) is None else "EXISTS -- refused"
    print(f"  {len(text):7,} bytes  {title}  ({state})")
if not go:
    print("\nnothing was sent. Pass --go to create these.")
    raise SystemExit(0)

mig.w.log_in(*upload.credentials(None, None))
for title, text, model in plan:
    if mig.w.read(title) is not None:
        print(f"  REFUSE {title}: it exists")
        continue
    if model:
        mig.w.edit(title, text, SUMMARY, content_model=model)
    else:
        mig.w.edit(title, text, SUMMARY)
    print(f"  wrote  {title}")
    time.sleep(0.3)
