"""After W25's publish: purge every page using the 11 templates, re-parse, count.

    python .claude/scratch/W25/after_publish.py
"""

from __future__ import annotations

import re

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

TEMPLATES = ["ItemStampBonus", "ItemStatueBonus", "ItemGoldenFoodBonus", "Boxdata", "Talent", "FamilyBonus",
             "Guildbonus", "Prayer", "Stampdata", "FarmUpg", "Bubble"]
OLD = re.compile(r"""class=["'][^"']*\b(skillDiv|familyBonusDiv|farmMarketDiv|guildBonusDiv|boxDiv|stampDiv|prayerDiv|gfoodDiv|statueDiv|cauldDiv)\b""")


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    pages: dict[str, set[str]] = {}
    for name in TEMPLATES:
        for page in wiki.embedded_in(f"Template:{name}"):
            pages.setdefault(page, set()).add(name)
    titles = sorted(pages)
    purged = 0
    for start in range(0, len(titles), 40):
        purged += wiki.purge(titles[start:start + 40])
    errors, leaks, old, fields, uncategorised = [], [], [], 0, []
    for title in titles:
        got = wiki._call({"action": "parse", "format": "json", "formatversion": "2", "page": title,
                          "prop": "text|categories", "disablelimitreport": "1"})["parse"]
        text = got["text"]
        body = re.sub(r"<style.*?</style>", "", text, flags=re.S)
        if text.count('class="error"') + text.count("scribunto-error"):
            errors.append(title)
        if re.search(r"\{\{|\}\}", body):
            leaks.append(title)
        if OLD.search(text):
            old.append(title)
        fields += text.count('class="gtc-field')
        if text.count('class="gtc-field') and "Pages_using_gadget_GameCalculator" not in [c["category"] for c in got["categories"]]:
            uncategorised.append(title)
    print(f"pages {len(titles)} (purged {purged}) | gtc-field {fields} | errors {len(errors)} {errors[:6]} | "
          f"leaks {len(leaks)} {leaks[:6]} | old calculator divs {len(old)} {old[:6]} | fields but no gadget category {uncategorised[:6]}")


if __name__ == "__main__":
    main()
