"""Our sources table with the editors' rows merged in. Read-only."""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_ItemSources.lua").read_text(encoding="utf-8")
WANTED = [("Copper", "Copper Ore"), ("Fish1", "Goldfish"),
          ("EquipmentHats7", "Red Headband"), ("Bug1", "Fly"),
          ("Grasslands3", "Bean Slices"), ("TestObj1", "Wooden Spear")]

for internal, title in WANTED:
    html = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{#invoke:ItemSources|render|%s}}" % internal,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemSources",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)["parse"]["text"]["*"]
    print(f"===== {title} ({internal})")
    if "scribunto" in html.lower():
        print("   ", re.sub(r"<[^>]+>", " ", html)[:300]); continue
    for table in re.findall(r"<table.*?</table>", html, re.S):
        cap = re.search(r"<caption[^>]*>(.*?)</caption>", table, re.S)
        print("   ", re.sub(r"<[^>]+>", "", cap.group(1)).strip() if cap else "(no caption)")
        for row in re.findall(r"<tr.*?</tr>", table, re.S)[1:]:
            cells = [re.sub(r"<[^>]+>", "", c).strip()
                     for c in re.findall(r"<td.*?</td>", row, re.S)]
            if cells:
                print("       ", " | ".join(cells))
    # what the live article shows, for comparison
    live = WIKI._call({"action": "parse", "format": "json", "page": title,
                       "prop": "text"})["parse"]["text"]["*"]
    got = re.search(r'data-source="Sources".*?</div>', live, re.S)
    if got:
        print("    live Source row:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", got.group(0))).strip()[:150])
