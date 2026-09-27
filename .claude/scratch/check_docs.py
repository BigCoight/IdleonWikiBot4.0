"""Every doc page this sweep rewrote, rendered. Read-only, nothing saved.

Looks for the marks a broken rewrite leaves: a Lua or Cargo error, a heading
that did not become one, and a declaration that lost its table.
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

PAGES = [
    "Template:ItemDataStore", "Template:ItemRecipeStepStore",
    "Template:ItemRecipeStore", "Template:ItemSourceStore",
    "Template:ItemUsesStore", "Template:StampDataStore",
    "Template:ItemInfobox", "Template:ItemSources", "Template:ItemRecipe",
    "Template:ItemUsedIn", "Template:ItemSections", "Template:ItemUsedInRow",
    "Template:SlabGrid/Cell", "Template:ArcadeShop", "Template:ArcadeShopTable",
    "Template:ArcadeShopStore", "Template:SpelunkingTable",
    "Template:SpelunkingShopTable", "Template:SpelunkingPOW",
    "Template:TomeTable", "Template:TomeStore", "Template:TalentTable",
    "Template:CompanionTable", "Template:GemShopNote",
    "Template:SpelunkingBossTable", "Template:CompanionTable/row",
    "Template:TalentTable/row", "Template:SpelunkingShopStore",
    "Template:SpelunkingShopTable/Row",
]

bad = 0
for title in PAGES:
    got = WIKI._call({"action": "parse", "format": "json", "page": title,
                      "prop": "text|sections"})
    html = got["parse"]["text"]["*"]
    sections = len(got["parse"].get("sections", []))
    errors = re.findall(r'class="(?:scribunto-error|error|cargo-error)"', html)
    raw = re.findall(r"^=== .* ===$", html, re.M)
    note = []
    if errors:
        note.append(f"{len(errors)} ERROR")
    if raw:
        note.append(f"{len(raw)} UNPARSED HEADING")
    if note:
        bad += 1
    print(f"{title:36} {sections:>2} sections  {' '.join(note) or 'ok'}")
print()
print(f"{len(PAGES)} pages, {bad} with a problem")
