"""Cache the live wiki's enemy pages, templates and Cargo tables. Read-only.

    python .claude/scratch/enemy_fetch.py <out-dir>

Writes `pages.json` (title -> wikitext, with revid and last user), `embedded.json`
(template -> transcluding titles), `cargo.json` (table -> rows) and
`code.json` (every Template: and Module: page's text, for finding readers).
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
w = Wiki(DEFAULT_API)

TEMPLATES = [
    "Template:InfoEnemy", "Template:DropTable", "Template:DropTable/head",
    "Template:DropTable/coin", "Template:DropTable/card", "Template:DropTable/talent",
    "Template:DropTable/append", "Template:DropTable/recipe", "Template:Boss",
    "Template:Detdrops", "Template:EnemyInfobox", "Template:EnemyNote",
    "Template:EnemyDropTable", "Template:BossInfobox",
]
TABLES = {
    "Enemies": None, "NormalDropTables": None, "RareDropTables": None, "DefenseList": None,
}


def listing(params: dict[str, str], key: str, cont_key: str) -> list[dict]:
    found: list[dict] = []
    cont: dict[str, str] = {}
    while True:
        body = w._call({"action": "query", **params, **cont})
        found += body["query"][key]
        if "continue" not in body:
            return found
        cont = {k: v for k, v in body["continue"].items()}


def revisions(titles: list[str]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for at in range(0, len(titles), 50):
        chunk = titles[at:at + 50]
        body = w._call({"action": "query", "prop": "revisions", "rvprop": "ids|user|content|timestamp",
                        "rvslots": "main", "titles": "|".join(chunk)})
        for page in body["query"]["pages"].values():
            if "missing" in page or not page.get("revisions"):
                out[page["title"]] = {"missing": True}
                continue
            rev = page["revisions"][0]
            out[page["title"]] = {"revid": rev["revid"], "user": rev["user"],
                                  "timestamp": rev["timestamp"], "text": rev["slots"]["main"]["*"]}
    return out


embedded: dict[str, list[str]] = {}
for tpl in TEMPLATES:
    rows = listing({"list": "embeddedin", "eititle": tpl, "eilimit": "500"}, "embeddedin", "eicontinue")
    embedded[tpl] = sorted(one["title"] for one in rows)
    print(f"{tpl}: {len(embedded[tpl])}")
(OUT / "embedded.json").write_text(json.dumps(embedded, indent=1), encoding="utf-8")

titles = sorted({t for tpl in TEMPLATES for t in embedded[tpl]} | set(TEMPLATES))
pages = revisions(titles)
(OUT / "pages.json").write_text(json.dumps(pages, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"pages: {len(pages)}")

cargo: dict[str, list[dict]] = {}
for table in TABLES:
    fields = w._call({"action": "cargofields", "table": table})["cargofields"]
    names = ["_pageName=Page"] + [f for f in fields]
    rows: list[dict] = []
    offset = 0
    while True:
        body = w._call({"action": "cargoquery", "tables": table, "fields": ",".join(names),
                        "limit": "500", "offset": str(offset)})
        got = [one["title"] for one in body["cargoquery"]]
        rows += got
        if len(got) < 500:
            break
        offset += 500
    cargo[table] = rows
    print(f"cargo {table}: {len(rows)} rows, fields {list(fields)}")
(OUT / "cargo.json").write_text(json.dumps(cargo, indent=1, ensure_ascii=False), encoding="utf-8")

code_titles = []
for ns in ("10", "828"):
    code_titles += [one["title"] for one in listing(
        {"list": "allpages", "apnamespace": ns, "aplimit": "500"}, "allpages", "apcontinue")]
code = revisions(code_titles)
(OUT / "code.json").write_text(json.dumps(code, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"code pages: {len(code)}")
