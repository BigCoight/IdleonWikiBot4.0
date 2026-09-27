"""Seventh pass: drop the advocacy sections and the comparisons with the old
hand-written tables."""

from __future__ import annotations

import pathlib
import re

#: Sections that argue for the pipeline rather than document the template.
DROP = ["What updates itself now"]

FILES = [
    "Template_ArcadeShop", "Template_ArcadeShopTable", "Template_SpelunkingBossTable",
    "Template_SpelunkingShopTable", "Template_SpelunkingTable", "Template_TomeTable",
]

for name in FILES:
    path = pathlib.Path("wiki") / (name + ".wiki")
    text = path.read_text(encoding="utf-8")
    for heading in DROP:
        pattern = re.compile(
            r"\n*=== " + re.escape(heading) + r" ===\n.*?(?=\n=== |</noinclude>)",
            re.S,
        )
        text, n = pattern.subn("\n", text)
        if n:
            print(f"{name}: dropped '{heading}'")
    path.write_text(text, encoding="utf-8")

PAIRS = {
    "wiki/Template_ArcadeShop.wiki": [
        (
            "=== A collapsed grid always has a caption ===\n"
            "The caption is where the '''[Expand]''' link goes, and that is what makes the\n"
            "whole grid fold away. Without one the link goes in the first row instead and\n"
            "that row stays showing — the top three cards, which is not a collapsed table.\n"
            "So <code>collapsed</code> supplies <code>Bonuses</code> when nothing else is\n"
            "given.\n",
            "=== A collapsed grid always has a caption ===\n"
            "The caption is where the '''[Expand]''' link goes. Without one the link goes in\n"
            "the first row instead and that row stays showing, so <code>collapsed</code>\n"
            "supplies <code>Bonuses</code> when nothing else is given.\n",
        ),
        (
            "The ids are drawn in the order given, not in table order, so a rotation keeps\n"
            "the arrangement the game shows. A id with no bonus behind it says so in place\n"
            "rather than being skipped — a grid that quietly came back one card short would\n"
            "look like a rotation with eight bonuses in it.\n",
            "The ids are drawn in the order given, not in table order, so a rotation keeps\n"
            "the arrangement the game shows. An id with no bonus behind it says so in place\n"
            "rather than being skipped, so the grid is never silently short.\n",
        ),
        (
            "'''The maximum level is not on a card.''' It is 100 for every bonus in the\n"
            "shop, so a grid saying it nine times says nothing nine times. It is in the\n"
            "'''ArcadeShop''' table as <code>MaxLevel</code> for a page that wants to state\n"
            "it once.\n"
            "\n"
            "'''There is no level and no next-level price.''' Both are read from a save and a\n"
            "wiki page has none. A site that reads your cloud save can show ''Lv 50/100,\n"
            "Cost 317''; this cannot, and a number invented for the look of it would be\n"
            "worse than the space.\n",
            "'''The maximum level is not on a card.''' It is 100 for every bonus in the\n"
            "shop, and is in the '''ArcadeShop''' table as <code>MaxLevel</code> for a page\n"
            "that wants to state it once.\n"
            "\n"
            "'''There is no level and no next-level price.''' Both are read from a save, and\n"
            "a wiki page has none.\n",
        ),
    ],
    "wiki/Template_ArcadeShopTable.wiki": [
        (
            "=== The one thing still kept by hand ===\n"
            "'''Which nine are on offer.''' A rotation is an event, and the game's files\n"
            "carry no date for it — so <code>purchasable</code> is set by a person. That is\n"
            "one line to change per rotation, where the hand-written table was sixty-seven\n"
            "rows.\n",
            "=== The one thing still kept by hand ===\n"
            "'''Which nine are on offer.''' A rotation is an event and the game's files carry\n"
            "no date for it, so <code>purchasable</code> is set by a person, one line per\n"
            "rotation.\n",
        ),
        (
            "| <code>caption</code> || A caption over the table, e.g. the rotation and the date it was checked. Omitted if not given.\n",
            "| <code>caption</code> || A caption over the table. Omitted if not given.\n",
        ),
        (
            "search box takes <code>Bonus=Drop</code> and <code>Cost to Max=32,457</code> as\n"
            "well, because those are the column headings.\n",
            "search box matches on the column headings as well.\n",
        ),
    ],
    "wiki/Template_ArcadeShopStore.wiki": [
        (
            "'''Levels 0 to 99, not 1 to 100.''' The price of the next level is worked out\n"
            "from the level you are on, so the hundredth is bought at level 99. The\n"
            "[[Arcade]] article's Bonus Cost table totals 1 to 100 instead and so prints\n"
            "every figure one step high — 33,155 for a standard bonus where the game charges\n"
            "'''32,457'''.\n",
            "'''Levels 0 to 99, not 1 to 100.''' The price of the next level is worked out\n"
            "from the level a player is on, so the hundredth is bought at level 99. Totalling\n"
            "1 to 100 gives every figure one step high.\n",
        ),
        (
            "Declares and fills the '''ArcadeShop''' Cargo table — the 72 bonuses the Gold\n"
            "Ball Shop sells. [[Data:Arcade]] calls it once per bonus.\n",
            "Declares and fills the '''ArcadeShop''' Cargo table — every bonus the Gold Ball\n"
            "Shop sells. [[Data:Arcade]] calls it once per bonus.\n",
        ),
    ],
}

for path, pairs in PAIRS.items():
    f = pathlib.Path(path)
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new, 1)
        else:
            print("  MISS", path, old.splitlines()[0][:60])
    f.write_text(t, encoding="utf-8")
    print("done", path)
