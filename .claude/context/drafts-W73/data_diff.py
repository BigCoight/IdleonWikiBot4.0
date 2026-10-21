"""Read-only: each data page this change builds from 1.23, against the live page, table by table."""
import json
import sys
from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version

WANTED = set(sys.argv[1:])
w = Wiki(DEFAULT_API)
source = Source.for_version(Version("1.23"))


def rows_of(table):
    rows = table.get("rows", [])
    return rows if isinstance(rows, list) else list(rows.values())


def keyed(table):
    key = table.get("key")
    return {str(row.get(key, at)): row for at, row in enumerate(rows_of(table))}


def short(value):
    text = json.dumps(value, ensure_ascii=False)
    return text if len(text) <= 160 else text[:157] + "..."


for cls in data_pages.declared():
    if cls.__name__ not in WANTED:
        continue
    page = cls(source, "1.23").page()
    new, live = json.loads(page.text), json.loads(w.read(page.title))
    print(f"== {page.title}  live from {live.get('_generated', {}).get('from')}")
    for name in sorted(set(new) | set(live)):
        if name in ("_generated", "_tables") or new.get(name) == live.get(name):
            continue
        print(f"  key {name}: {'added' if name not in live else 'removed' if name not in new else 'changed'}")
    nt, lt = new.get("_tables", {}), live.get("_tables", {})
    for name in sorted(set(nt) | set(lt)):
        if name not in lt:
            print(f"  table {name}: NEW, {len(rows_of(nt[name]))} rows"); continue
        if name not in nt:
            print(f"  table {name}: REMOVED"); continue
        a, b = lt[name], nt[name]
        for part in sorted((set(a) | set(b)) - {"rows"}):
            if a.get(part) != b.get(part):
                print(f"  table {name} {part}: {short(a.get(part))} -> {short(b.get(part))}")
        ka, kb = keyed(a), keyed(b)
        gone, came = sorted(set(ka) - set(kb)), sorted(set(kb) - set(ka))
        if gone: print(f"  table {name}: rows removed {gone}")
        if came: print(f"  table {name}: rows added {came}")
        for key in sorted(set(ka) & set(kb), key=str):
            if ka[key] != kb[key]:
                fields = sorted(f for f in set(ka[key]) | set(kb[key]) if ka[key].get(f) != kb[key].get(f))
                print(f"  table {name} row {key}: " + "; ".join(f"{f}: {short(ka[key].get(f))} -> {short(kb[key].get(f))}" for f in fields))
