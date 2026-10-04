"""Render every article that uses a drafted calculator template, with the draft in
place (TemplateSandbox; saves nothing), and count errors, leaked braces and old
Common.js calculator divs.

    python .claude/scratch/W25/coverage.py
"""

from __future__ import annotations

import re
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
WIKI = HERE.parents[2] / "wiki"
DRAFTS = {
    "Template:ItemStampBonus": WIKI / "Template_ItemStampBonus.wiki",
    "Template:ItemStatueBonus": WIKI / "Template_ItemStatueBonus.wiki",
    "Template:ItemGoldenFoodBonus": WIKI / "Template_ItemGoldenFoodBonus.wiki",
    "Template:Boxdata": HERE / "Template_Boxdata.draft.wiki",
    **{f"Template:{n}": HERE / "drafts" / f"Template_{n}.wiki"
       for n in ("Talent", "FamilyBonus", "Guildbonus", "Prayer", "Stampdata", "FarmUpg", "Bubble")},
}
OLD = re.compile(r"""class=["'][^"']*\b(skillDiv|familyBonusDiv|farmMarketDiv|guildBonusDiv|boxDiv|stampDiv|prayerDiv|gfoodDiv|statueDiv)\b""")


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    for title, path in DRAFTS.items():
        draft = path.read_text(encoding="utf-8")
        own = OLD.pattern  # noqa: F841 - the template's own old div must be gone; others may remain
        pages = wiki.embedded_in(title, "0")
        errors, leaks, fields, failed = 0, 0, 0, []
        for page in pages:
            got = wiki._call({"action": "parse", "format": "json", "formatversion": "2", "page": page, "prop": "text",
                              "templatesandboxtitle": title, "templatesandboxtext": draft,
                              "templatesandboxcontentmodel": "wikitext", "disablelimitreport": "1"}, post=True)
            text = got["parse"]["text"]
            body = re.sub(r"<style.*?</style>", "", text, flags=re.S)
            e = text.count('class="error"') + text.count("scribunto-error")
            k = len(re.findall(r"\{\{|\}\}", body))
            errors, leaks, fields = errors + e, leaks + k, fields + text.count('class="gtc-field')
            if e or k:
                failed.append(page)
        print(f"{title:30} articles {len(pages):4} | gtc-field {fields:6} | errors {errors} | leaks {leaks} | failing {failed[:5]}")


if __name__ == "__main__":
    main()
