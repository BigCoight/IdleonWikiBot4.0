"""Compare every calculator block's visible text, live against its draft, on every article.

Values become #, input boxes and their labels are set aside (Common.js wrote
them in after load; the drafts write them in the markup), pictures are
dropped. What is left is the template's own text around the values, which
must match the live block's character for character, spaces included.

    python .claude/scratch/W25/spacing.py
"""

from __future__ import annotations

import difflib
import html
import re
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
WIKI = HERE.parents[2] / "wiki"
D = HERE / "drafts"
CASES = [
    ("Template:ItemStatueBonus", WIKI / "Template_ItemStatueBonus.wiki", "statueDiv"),
    ("Template:ItemGoldenFoodBonus", WIKI / "Template_ItemGoldenFoodBonus.wiki", "gfoodDiv"),
    ("Template:ItemStampBonus", WIKI / "Template_ItemStampBonus.wiki", "stampDiv"),
    ("Template:Boxdata", HERE / "Template_Boxdata.draft.wiki", "boxDiv"),
    ("Template:Talent", D / "Template_Talent.wiki", "skillDiv"),
    ("Template:FamilyBonus", D / "Template_FamilyBonus.wiki", "familyBonusDiv"),
    ("Template:Guildbonus", D / "Template_Guildbonus.wiki", "guildBonusDiv"),
    ("Template:Prayer", D / "Template_Prayer.wiki", "prayerDiv"),
    ("Template:Stampdata", D / "Template_Stampdata.wiki", "stampDiv"),
    ("Template:FarmUpg", D / "Template_FarmUpg.wiki", "farmMarketDiv"),
    ("Template:Bubble", D / "Template_Bubble.wiki", "bubbleDiv"),
]


def blocks(text: str, cls: str) -> list[str]:
    out, at = [], 0
    pattern = re.compile(r"""<div[^>]*class=["'][^"']*\b""" + cls + r"""\b[^"']*["'][^>]*>""")
    while (m := pattern.search(text, at)) is not None:
        depth, end = 0, len(text)
        for tag in re.finditer(r"<div\b|</div>", text[m.start():]):
            depth += 1 if tag.group(0) == "<div" else -1
            if depth == 0:
                end = m.start() + tag.end()
                break
        out.append(text[m.start():end])
        at = end
    return out


def visible(block: str) -> str:
    block = re.sub(r'<span class="tooltip"[^>]*>.*?</span></span>', "", block, flags=re.S)
    block = re.sub(r'<span class="(?:gtc|calculator)-field[^"]*"[^>]*data-calculator-type="(?:number|checkbox)"[^>]*></span>', "", block)
    block = re.sub(r"""<span class=["']valInput\d?["']></span>""", "", block)
    block = re.sub(r'<span class="gtc-field[^"]*"[^>]*data-calculator-format="picture"[^>]*>.*?</span>', "", block, flags=re.S)
    block = re.sub(r"<img[^>]*>", "", block)
    block = re.sub(r'<span class="gtc-field[^>]*>.*?</span>', "#", block, flags=re.S)
    block = re.sub(r"""<span class=["'](?:result\w*|bonusOut|material\d|atoms|cost|tcost)["'][^>]*>(?:</span>|.*?</span>)""", "#", block)
    text = html.unescape(re.sub(r"<[^>]+>", "", block)).replace("\xa0", " ")
    text = re.sub(r"\(\s*\)", "", text)
    return re.sub(r"[ \t]+", " ", re.sub(r"\s*\n\s*", "\n", text)).strip()


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    for title, path, cls in CASES:
        draft = path.read_text(encoding="utf-8")
        pages = wiki.embedded_in(title, "0")
        checked, differing = 0, []
        for page in pages:
            old = wiki._call({"action": "parse", "format": "json", "formatversion": "2", "page": page, "prop": "text"})["parse"]["text"]
            new = wiki._call({"action": "parse", "format": "json", "formatversion": "2", "page": page, "prop": "text",
                              "templatesandboxtitle": title, "templatesandboxtext": draft,
                              "templatesandboxcontentmodel": "wikitext"}, post=True)["parse"]["text"]
            for a, b in zip(blocks(old, cls), blocks(new, "gtc-container"), strict=False):
                checked += 1
                va, vb = visible(a), visible(b)
                if va != vb:
                    ops = [(op, va[max(0, i1 - 20):i2 + 20], vb[max(0, j1 - 20):j2 + 20])
                           for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, va, vb).get_opcodes() if op != "equal"]
                    differing.append((page, ops[:2]))
        print(f"{title:28} articles {len(pages):3} | blocks {checked:4} | differing {len(differing)}")
        for page, ops in differing[:4]:
            print("    ", page, ops)


if __name__ == "__main__":
    main()
