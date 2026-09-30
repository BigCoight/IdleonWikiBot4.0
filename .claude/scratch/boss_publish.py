"""Part 3 of W18: the item sources republished, the ten boss articles moved onto the boss templates.

    python .claude/scratch/boss_publish.py        dry run: the plan, nothing sent
    python .claude/scratch/boss_publish.py --go   send it

1. ``Module:ItemSource/data.json`` republished from 1.22: refused unless every
   source row that changes names a boss monster. ``Data:ItemSource 1`` to ``4``
   are null-edited.
2. Each article is built on its live text by ``boss_migrate.build`` and refused
   on any of its guards, or if building the result again changes it, or if the
   page moved between reading and saving.
3. The articles, the pages that transclude them, and the item pages whose
   sources changed are purged, then every article is parsed and scanned.
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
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
from idleonwikibot.core.wiki.subjects.enemy import enemy_rows  # noqa: E402
from idleonwikibot.core.wiki.subjects.item_source import item_source_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

SUMMARY = ("Boss page on the boss templates: {{Boss}} and the typed drop rows become BossInfobox and "
           "BossDropTable, drawn from the game's data; every note kept")
SOURCES_SUMMARY = "W18: item sources from 1.22 with each boss kill's drops as the game rolls them"
DATA_PAGES = ["Data:ItemSource 1", "Data:ItemSource 2", "Data:ItemSource 3", "Data:ItemSource 4"]
BOSS = re.compile(r"^(wolf|Boss\d)[A-C]?$")
TRANSCLUDERS = ["Secrets", "Bestiary/Table"]

w = Wiki(DEFAULT_API)
source = Source.for_version(Version("1.22", sections_root=pathlib.Path("generated/sections")))


def revision(title: str) -> dict:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def strip(row: dict) -> str:
    return json.dumps({k: v for k, v in row.items() if k != "ordering"}, sort_keys=True)


problems: list[str] = []
sources_page = item_source_data(source, "1.22")
live_sources = json.loads(w.read(sources_page.title) or "{}")
new_sources = json.loads(sources_page.text)
before = collections.Counter(map(strip, live_sources.get("sources", [])))
after = collections.Counter(map(strip, new_sources["sources"]))
moved = [json.loads(one) for one in list((before - after).elements()) + list((after - before).elements())]
outside = [one for one in moved if not BOSS.match(str(one.get("reference", "")))]
if outside or live_sources.get("_generated", {}).get("from") != "1.22":
    problems.append(f"the item sources change outside the bosses: {outside[:3]}")
items = sorted({str(one["item"]) for one in moved})
item_pages = sorted({source.item_name(one) for one in items})
print(f"{sources_page.title}: {sum((before - after).values())} rows out, {sum((after - before).values())} in, "
      f"{len(items)} items, all boss sources")

data = json.loads(boss_data(source, "1.22").text)
enemies, _ = enemy_rows(source)
by_id = {one["id"]: one for one in enemies}
articles: dict[str, tuple[str, dict]] = {}
for title in mig.BOSSES + mig.WORLD_BOSSES:
    boss = next((one for one in data["bosses"] if one["page"] == title), None)
    spawn = next((one for one in data["worldBosses"] if one["name"] == title), None)
    rows = [by_id[one["id"]] for one in boss["difficulties"]] if boss else []
    base = revision(title)
    live = w.read(title) or ""
    new, report, refused = mig.build(title, live, boss, rows, spawn)
    again, _, _ = mig.build(title, new, boss, rows, spawn)
    if again != new:
        refused.append("building the result a second time changes it")
    if new == live:
        refused.append("nothing to change")
    problems += [f"{title}: {one}" for one in refused]
    articles[title] = (new, base)
    print(f"  article {title}: {len(live)} -> {len(new)} bytes, last edit by {base['user']} (rev {base['revid']})")
print(f"  purge: {len(mig.BOSSES + mig.WORLD_BOSSES)} articles, {TRANSCLUDERS}, {len(item_pages)} item pages")
if problems:
    print("\nREFUSED:\n  " + "\n  ".join(problems))
    raise SystemExit(1)
if not go:
    print("\nnothing was sent. Pass --go to send it.")
    raise SystemExit(0)

w.log_in(*upload.credentials(None, None))
w.edit(sources_page.title, sources_page.text, SOURCES_SUMMARY, content_model=sources_page.content_model)
print(f"  wrote  {sources_page.title}")
for title in DATA_PAGES:
    print(f"  null edit {title}: {w.null_edit(title, SOURCES_SUMMARY)}")
for title, (new, base) in articles.items():
    if revision(title)["revid"] != base["revid"]:
        print(f"  REFUSE {title}: it moved since it was read")
        continue
    w.edit(title, new, SUMMARY)
    print(f"  wrote  {title}")
    time.sleep(0.5)

purge = list(articles) + TRANSCLUDERS + item_pages
for at in range(0, len(purge), 40):
    w._call({"action": "purge", "titles": "|".join(purge[at:at + 40]), "forcelinkupdate": "1"}, post=True)
print(f"  purged {len(purge)} pages")
for title in articles:
    parsed = w._call({"action": "parse", "page": title, "prop": "text|categories"}, post=True)["parse"]
    html = parsed["text"]["*"]
    errors = len(re.findall(r'class="error"|scribunto-error', html))
    bad = html.count("BAD NUMBER") + html.count("1 in INF")
    leaked = len(re.findall(r"\{\{|\}\}|\|\*\}\}", re.sub(r"<[^>]+>", "", html)))
    drops = html.count("Droptable for")
    print(f"  render {title}: errors {errors}, bad numbers {bad}, leaked braces {leaked}, drop tables {drops}, "
          f"categories {[one['*'] for one in parsed['categories']]}")
