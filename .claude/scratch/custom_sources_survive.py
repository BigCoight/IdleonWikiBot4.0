"""Do the editors' own sources survive the migration, and still show?

Two different questions. A page can still make the {{Sources/datarow}} calls
that fill ExtraSourceData, and separately the rebuilt page has to draw what that
table holds. Read-only: pages are rendered through the API, never saved.
"""

from __future__ import annotations

import html as H
import re
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import item_page  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def ask(tables: str, fields: str, where: str = "", limit: str = "500"):
    got = WIKI._call({"action": "cargoquery", "format": "json", "tables": tables,
                      "fields": fields, "where": where, "limit": limit})
    return [one["title"] for one in got.get("cargoquery", [])]


# Items an editor has written a source for, which is what has to keep showing.
written = ask("ExtraSourceData", "Item,Source,Link,SpecialText", limit="500")
by_item: dict[str, list[dict]] = {}
for one in written:
    by_item.setdefault(H.unescape(one["Item"] or ""), []).append(one)
print(f"{len(written)} written source rows over {len(by_item)} items\n")

# Pages that make the calls filling that table.
makers = WIKI._call({"action": "query", "format": "json", "list": "embeddedin",
                     "eititle": "Template:Sources/datarow", "einamespace": "0",
                     "eilimit": "500"})["query"]["embeddedin"]
making = sorted(one["title"] for one in makers)
print(f"{len(making)} pages make {{{{Sources/datarow}}}} calls: {making}\n")

print("=== 1. does the rebuilt page still MAKE the calls?")
for title in making:
    current = WIKI.read(title)
    if current is None:
        continue
    built = item_page.build(current)
    if built.text is None:
        print(f"   {title:26} left alone ({built.note})")
        continue
    before, after = current.count(item_page.DATAROW), built.text.count(item_page.DATAROW)
    lost = item_page.kept(current, built.text)
    print(f"   {title:26} {before} -> {after} calls   "
          f"{'ALL KEPT' if not lost else 'LOST: ' + '; '.join(lost)}")

print("\n=== 2. does the rebuilt page still SHOW the written sources?")
checked = 0
for item, rows in sorted(by_item.items()):
    if checked >= 8:
        break
    current = WIKI.read(item)
    if current is None:
        continue
    built = item_page.build(current)
    if built.text is None:
        continue
    checked += 1
    html = WIKI._call({"action": "parse", "format": "json", "title": item,
                       "text": built.text, "contentmodel": "wikitext",
                       "prop": "text"}, post=True)["parse"]["text"]["*"]
    flat = re.sub(r"<[^>]+>", " ", H.unescape(html))
    missing = []
    for one in rows:
        # The Source column is the inside of a link: Page#Section|Label.
        label = (one["Source"] or "").split("|")[-1].split("#")[0]
        if label and label not in flat:
            missing.append(label)
    print(f"   {item:26} {len(rows)} written row(s)  "
          f"{'all shown' if not missing else 'NOT SHOWN: ' + str(missing[:3])}")
