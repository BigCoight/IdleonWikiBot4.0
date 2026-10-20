"""Build data pages from this branch and diff them against the live pages, table by table.

    python diff_data.py <version> <out_dir> <Subject>...   (subject classes from idleonwikibot.subjects)
"""

from __future__ import annotations

import importlib
import json
import pkgutil
import sys
from pathlib import Path

import idleonwikibot.subjects as package
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.repos.version import Version


def subject_named(name: str) -> type[Subject]:
    for one in pkgutil.walk_packages(package.__path__, package.__name__ + "."):
        found = getattr(importlib.import_module(one.name), name, None)
        if isinstance(found, type) and issubclass(found, Subject):
            return found
    raise SystemExit(f"no subject {name}")


def rows_by_key(table: dict) -> dict[str, dict]:
    return {str(row.get(table.get("key"))): row for row in table.get("rows", [])}


def main(version: str, out: str, names: list[str]) -> None:
    source, wiki = Source.for_version(Version(version)), Wiki(DEFAULT_API)
    for name in names:
        page = subject_named(name)(source, version).page()
        Path(out, f"{name}-data.json").write_text(page.text, encoding="utf-8")
        new, live = json.loads(page.text), json.loads(wiki.read(page.title) or "{}")
        print(f"== {page.title}: live from {live.get('_generated', {}).get('from')}, new from {version}")
        for table in sorted(set(new.get("_tables", {})) | set(live.get("_tables", {}))):
            a, b = live.get("_tables", {}).get(table), new.get("_tables", {}).get(table)
            if a == b:
                continue
            if a is None or b is None:
                print(f"  {table}: {'added' if a is None else 'removed'}", json.dumps((b or a).get("values"))[:300])
                continue
            ra, rb = rows_by_key(a), rows_by_key(b)
            changed = [k for k in ra.keys() & rb.keys() if ra[k] != rb[k]]
            print(f"  {table}: +{len(rb.keys() - ra.keys())} rows, -{len(ra.keys() - rb.keys())} rows, {len(changed)} changed"
                  + (", values changed" if a.get("values") != b.get("values") else "")
                  + (", declaration changed" if {k: v for k, v in a.items() if k not in ('rows', 'values')}
                     != {k: v for k, v in b.items() if k not in ('rows', 'values')} else ""))
        others = {k for k in set(new) | set(live) if k not in ("_tables", "_generated") and new.get(k) != live.get(k)}
        if others:
            print("  other keys changed:", sorted(others))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
