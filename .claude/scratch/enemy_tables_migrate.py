"""Move the shared drop tables' pages onto {{SharedDropTable}}.

On each page (DropTable1 ... SuperDropTable7) the hand-typed table and the
query beside it become one {{SharedDropTable}} call; nothing else is touched.

A page is refused, and left as it is, if a row names something the game's
table does not hold (a wiki-only row), if anything but the query, the head,
the rows, whitespace and category links is on the page, or if building the
result a second time changes it.

    python .claude/scratch/enemy_tables_migrate.py                 dry run; diffs under scratch/enemy_table_diffs/
    python .claude/scratch/enemy_tables_migrate.py --go --only DropTable1
"""

from __future__ import annotations

import difflib
import html
import json
import pathlib
import re
import sys
import time

sys.argv, go = sys.argv, "--go" in sys.argv
only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
sys.path.insert(0, ".claude/scratch")
argv = sys.argv
sys.argv = sys.argv[:1]
import enemy_migrate as mig  # noqa: E402  (its main() runs a dry run on import)
from idleonwikibot.core.wiki import upload  # noqa: E402

sys.argv = argv
DATA = json.loads(mig.DATA.read_text(encoding="utf-8"))
DIFFS = pathlib.Path(".claude/scratch/enemy_table_diffs")
DIFFS.mkdir(exist_ok=True)
SUMMARY = ("Shared drop table on {{SharedDropTable}}: its rows and its sources drawn from the game's data "
           "(EnemyDrops) in place of the typed rows and the RareDropTables/NormalDropTables query")
ROWS = re.compile(r"\{\{\s*((?:Rare)?DropTable(?:/(?:head|append|recipe|talent|card|coin))?)\s*[|}\n]")
QUERY = re.compile(r'<div style="float:right;">\s*\{\{#cargo_query:.*?</div>\s*', re.S)
CATEGORY = re.compile(r"\[\[\s*Category:[^\]]*\]\]")


def key(template: str, positional: list[str], named: dict[str, str]) -> tuple[str, str] | None:
    """What one typed row names, as (kind, name); None for the head."""
    get = lambda at: positional[at] if at < len(positional) else ""  # noqa: E731
    if template.endswith("/head"):
        return None
    if template.endswith("/append"):
        return ("SubTable", get(0) or named.get("appendsource", ""))
    if template.endswith("/recipe"):
        return ("Recipe", get(1))
    if template.endswith("/talent"):
        return ("Talent", get(0))
    if template.endswith("/card"):
        return ("Card", "")
    if template.endswith("/coin"):
        return ("Coin", "Coin")
    return ("Item", named.get("item") or get(0))


def wanted(table: list[dict]) -> set[tuple[str, str]]:
    out = set()
    for row in table:
        kind = row["kind"]
        if kind == "SubTable":
            out.add(("SubTable", row["table"]))
        elif kind == "Card":
            out.add(("Card", ""))
        elif kind == "Coin":
            out.add(("Coin", "Coin"))
        else:
            out.add((kind, html.unescape(row["name"])))
    return out


def build(title: str, text: str) -> tuple[str, list[str]]:
    problems: list[str] = []
    table = DATA["tables"].get(title)
    if table is None:
        return text, [f"{title} is not a table in the data"]
    spans = [(m.start(), m.end()) for m in QUERY.finditer(text)]
    rows = []
    for found in ROWS.finditer(text):
        end = mig.closes_at(text, found.start())
        spans.append((found.start(), end))
        positional, named = mig.split(text[found.start():end])
        rows.append((found.group(1), positional, named, text[found.start():end]))
    if not rows:
        return text, ["no typed rows"]
    have = wanted(table)
    for template, positional, named, raw in rows:
        one = key(template, positional, named)
        if one is not None and (one[0], html.unescape(one[1])) not in have:
            problems.append(f"a wiki-only row: {raw}")
    spans.sort()
    rest, at = [], 0
    for start, end in spans:
        rest.append(text[at:start])
        at = max(at, end)
    rest.append(text[at:])
    left = CATEGORY.sub("", "".join(rest))
    if left.strip():
        problems.append(f"text beside the table: {left.strip()[:80]!r}")
    categories = CATEGORY.findall(text)
    new = "{{SharedDropTable}}\n" + "".join(f"{one}\n" for one in categories)
    return new, problems


def main() -> None:
    titles = sorted(DATA["tables"])
    if only:
        titles = [one for one in titles if one in only]
    if go:
        mig.w.log_in(*upload.credentials(None, None))
    counts = {"ready": 0, "refused": 0, "missing": 0, "written": 0}
    for title in titles:
        got = mig.w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|content",
                           "rvslots": "main"})
        page = next(iter(got["query"]["pages"].values()))
        if "missing" in page:
            counts["missing"] += 1
            print(f"  skip   {title}: no page")
            continue
        text = page["revisions"][0]["slots"]["main"]["*"]
        new, problems = build(title, text)
        if not problems and build(title, new)[0] != new and "no typed rows" not in build(title, new)[1]:
            problems.append("building the result a second time changes it")
        if problems:
            counts["refused"] += 1
            print(f"  REFUSE {title}: {'; '.join(problems)}")
            continue
        counts["ready"] += 1
        diff = "\n".join(difflib.unified_diff(text.splitlines(), new.splitlines(), "before", "after", lineterm="", n=0))
        (DIFFS / f"{title}.diff").write_text(diff, encoding="utf-8")
        if go:
            now = mig.w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids"})
            if next(iter(now["query"]["pages"].values()))["revisions"][0]["revid"] != page["revisions"][0]["revid"]:
                print(f"  REFUSE {title}: it moved while being built")
                continue
            mig.w.edit(title, new, SUMMARY)
            counts["written"] += 1
            print(f"  wrote  {title}")
            time.sleep(0.3)
    print(f"\n{counts}")


main()
