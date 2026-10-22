"""Patches the text-against-effect rows into three live data pages, and nothing else.

Each page is read live, the rows this change touches are copied from the
branch's build (``exported/1.23/wiki/``), and the patched page is refused unless
it differs from the live one in exactly those rows and fields. Dry run by
default; ``--upload`` saves, revision-guarded, and null-edits nothing (these
pages store no Cargo).
"""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

BUILT = Path(__file__).resolve().parents[4] / "IdleonWikiBot4.0" / "generated" / "exported" / "1.23" / "wiki"

#: title, built file, and per table: the key field, the rows, the fields copied, and a field added to `fields`.
PAGES: dict[str, tuple[str, dict[str, tuple[str, tuple[Any, ...], tuple[str, ...], str | None]]]] = {
    "Module:SailingShips/data.json": ("SailingShips-data.json", {
        "artifacts": ("name", ("Dreamcatcher",), ("effectNote",), "effectNote"),
    }),
    "Module:Divinity/data.json": ("Divinity-data.json", {
        "divines": ("name", ("Nobisect",), ("blessing_curve", "blessing_note"), "blessing_note"),
        "blessings": ("name", ("Nobisect",), ("blessing_curve", "blessing_note"), "blessing_note"),
    }),
    "Module:Talent/data.json": ("Talent-data.json", {
        "talents": ("id", (237,), ("enhancementNote",), None),
    }),
}
SUMMARY = {
    "Module:SailingShips/data.json": "Dreamcatcher: the game's limit on its chests, as a generated note",
    "Module:Divinity/data.json": "Nobisect: the blessing as the game applies it, 5 a level, with a generated note",
    "Module:Talent/data.json": "Pit O' Pages: the game reads it per character, as a generated note",
}


def revid(w: Wiki, title: str) -> dict[str, Any]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def patched(live: dict[str, Any], built: dict[str, Any], tables: dict[str, Any]) -> dict[str, Any]:
    out = copy.deepcopy(live)
    for name, (key, rows, fields, field) in tables.items():
        made = {one[key]: one for one in built["_tables"][name]["rows"]}
        table = out["_tables"][name]
        for row in table["rows"]:
            if row.get(key) in rows:
                for one in fields:
                    if made[row[key]].get(one) is None:
                        row.pop(one, None)
                    else:
                        row[one] = made[row[key]][one]
        if field and field not in table["fields"]:
            table["fields"] = [*table["fields"], field]
    return out


def changed(live: dict[str, Any], new: dict[str, Any]) -> list[str]:
    lines = []
    for name, table in new["_tables"].items():
        old = live["_tables"][name]
        for part in set(table) | set(old):
            if part != "rows" and table.get(part) != old.get(part):
                lines.append(f"{name}.{part}: {old.get(part)} -> {table.get(part)}")
        for at, (was, now) in enumerate(zip(old.get("rows", []), table.get("rows", []), strict=True)):
            for one in sorted(set(was) | set(now)):
                if was.get(one) != now.get(one):
                    lines.append(f"{name} row {at} ({now.get('name', now.get('id'))}).{one}: {was.get(one)!r} -> {now.get(one)!r}")
    return lines


def main(send: bool) -> None:
    w = Wiki(DEFAULT_API)
    if send:
        w.log_in(*upload.credentials(None, None))
    for title, (file, tables) in PAGES.items():
        base = revid(w, title)
        live = json.loads(w.read(title))
        new = patched(live, json.loads((BUILT / file).read_text(encoding="utf-8")), tables)
        lines = changed(live, new)
        print(f"#### {title} (rev {base['revid']}, last {base['user']}, from {live['_generated']['from']})")
        print("\n".join(lines))
        expected = sum(len(rows) * 1 for _key, rows, _fields, _field in tables.values())
        rows_hit = {line.split(").")[0] for line in lines if " row " in line}
        assert len(rows_hit) == expected, (title, rows_hit)
        if not send:
            continue
        if revid(w, title)["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved")
        w.edit(title, json.dumps(new, ensure_ascii=False, indent="\t"), SUMMARY[title])
        assert changed(json.loads(w.read(title)), new) == [], title
        print(f"saved {title}")


if __name__ == "__main__":
    main("--upload" in sys.argv)
