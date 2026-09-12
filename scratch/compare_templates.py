"""Our own templates against the ones they replace, on the same input.

Anything that differs is either a fix or a regression, and printing the pair is
how the difference gets read rather than assumed. Read-only.
"""

from __future__ import annotations

import difflib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

PAIRS = [
    ("drop head",
     "{{detdrops/head|Detailed Drop Details for Copper Ore}}\n|}",
     "{{ItemDropHead|Detailed Drop Details for Copper Ore}}\n|}"),
    ("drop row",
     "{{detdrops/head}}{{detdrops|[[Copper Vein]]|0.25|1-3}}\n|}",
     "{{ItemDropHead}}{{ItemDropRow|[[Copper Vein]]|0.25|1-3}}\n|}"),
    ("recipe row",
     "{{detrecipe/tab|reci={{detrecipe|3|Copper Bar|5}}{{detrecipe|40|Copper Ore|10}}"
     "|tot={{detrecipe/totals|Copper Ore|50}}}}",
     "{{ItemRecipeTabs|recipe={{ItemRecipeRow|3|Copper Bar|5}}{{ItemRecipeRow|40|Copper Ore|10}}"
     "|totals={{ItemRecipeTotalRow|Copper Ore|50}}}}"),
    ("trap tiers",
     "{| class='wikitable'\n{{Traps/row|minutes=20|qty=1|shiny=2}}\n"
     "{{Traps/row|minutes=1200|qty=20|shiny=30}}\n|}",
     "{| class='wikitable'\n{{ItemTrapRow|minutes=20|qty=1|shiny=2}}\n"
     "{{ItemTrapRow|minutes=1200|qty=20|shiny=30}}\n|}"),
    ("used-in row",
     "<table>{{Usedin/row|1=[[Copper Bar]]|2=4|3=Smithing|Icon=Copper Bar}}</table>",
     "<table>{{ItemUsedInRow|1=[[Copper Bar]]|2=4|3=Smithing|Icon=Copper Bar}}</table>"),
    ("statue",
     "{{Statuedata|0.3|@ Base Damage}}",
     "{{ItemStatueBonus|0.3|@ Base Damage|name=Power Statue}}"),
    ("golden food",
     "{{gfoodbonus|30|+[% Mining Efficiency}}",
     "{{ItemGoldenFoodBonus|30|+[% Mining Efficiency|name=Golden Jam}}"),
    ("stamp",
     "{{stampdata|stype=BaseDmg|ftype=add|x1=1|x2=0|i4=5|material=Spore Cap"
     "|i6=3|i7=5|i8=10|i9=1.2|i10=0|i11={} Base Damage|i12=3}}",
     "{{ItemStampBonus|func=add|x1=1|x2=0|interval=5|offset=3|material=Spore Cap"
     "|materialBase=3|materialGrowth=5|coinBase=10|coinGrowth=1.2"
     "|text={} Base Damage|name=Sword Stamp}}"),
]


def render(title: str, text: str) -> str:
    got = WIKI._call({"action": "parse", "format": "json", "title": title,
                      "text": text, "prop": "text", "contentmodel": "wikitext"})
    html = got["parse"]["text"]["*"]
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    html = re.sub(r"\s+", " ", html).strip()
    return html


TITLE = {"statue": "Power Statue", "golden food": "Golden Jam", "stamp": "Sword Stamp"}

for label, old_text, new_text in PAIRS:
    page = TITLE.get(label, "Copper Ore")
    old, new = render(page, old_text), render(page, new_text)
    if old == new:
        print(f"{label:14} identical")
        continue
    print(f"{label:14} DIFFERS")
    for line in difflib.unified_diff(
            re.findall(r"<[^>]+>|[^<]+", old), re.findall(r"<[^>]+>|[^<]+", new),
            lineterm="", n=1):
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---")):
            print(f"    {line.strip()[:150]}")
