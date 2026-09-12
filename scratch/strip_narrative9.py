"""Ninth pass: the last rhetorical lines, and the grammar the eighth broke."""

from __future__ import annotations

import pathlib

FIX = {
    "wiki/Template_TalentTable.wiki": [
        (
            "A tab slot whose talent the game has not named is left out: one of the\n"
            "slots hold an id with no name, and a fourth special page of thirteen shows the\n"
            "four it has.\n",
            "A tab slot whose talent the game has not named is left out.\n",
        ),
    ],
    "wiki/Template_NPCStore.wiki": [
        (
            "<code>BirthWeight</code>, <code>Starsign</code> and <code>MomsMaidenName</code>\n"
            "are '''nobody's'''. Nothing in the game holds a star sign, a maiden name or a\n"
            "birth weight and no code makes one — they are the wiki's running joke, assigned\n"
            "at random. The bot rolls all three from the NPC's name, so they never move\n"
            "between runs. They are not a record of anything and should not be read as one.\n",
            "<code>BirthWeight</code>, <code>Starsign</code> and <code>MomsMaidenName</code>\n"
            "are '''not from the game'''. Nothing in it holds a star sign, a maiden name or a\n"
            "birth weight; they are the wiki's running joke. The bot rolls all three from the\n"
            "NPC's name, so they never move between runs. They are not a record of anything\n"
            "and should not be read as one.\n",
        ),
    ],
    "wiki/Template_SpelunkingShopStore.wiki": [
        (
            "'''They are the price with nobody behind it.''' A talent, a meal and a Sushi\n"
            "bonus each discount what a particular player pays, and none of those is a fact\n"
            "about the upgrade.\n",
            "'''They are the undiscounted price.''' A talent, a meal and a Sushi bonus each\n"
            "discount what a particular player pays, and none of those is a fact about the\n"
            "upgrade.\n",
        ),
    ],
    "wiki/Template_SpelunkingShopTable_Row.wiki": [
        (
            "splits that line off into its own field. It is a live readout of your own total,\n"
            "which says nothing on a page, and the hand-written table never printed one.\n",
            "splits that line off into its own field. It is a live readout of a player's own\n"
            "total, which says nothing on a page.\n",
        ),
    ],
    "wiki/Template_SpelunkingPOW.wiki": [
        (
            "What it is, is '''the arithmetic the hand-written tables already used''', worked\n"
            "out from their own figures: every share on every rock on that page is exactly\n"
            "<code>POW x share^(5/3)</code>. Scoundrel Pommsie at 100 gives 62, 31, 10, 2 and\n"
            "0.68, which is what the page printed.\n"
            "\n"
            "So it is kept here, in a template a person can edit, rather than published by\n"
            "the bot as though the game had said it. '''If somebody establishes what the\n"
            "shares mean''', this is the one place the formula lives.\n",
            "What it is, is '''the arithmetic the hand-written tables use''':\n"
            "<code>POW x share^(5/3)</code>.\n"
            "\n"
            "It is kept here, in a template a person can edit, rather than published by the\n"
            "bot as though the game had said it. This is the one place the formula lives.\n",
        ),
        (
            "<code>{{tl|Numdisplay}}</code> renders 0.68 as <code>0</code>, so anything under\n"
            "1 is printed plainly with two decimals instead. That is what the old tables did\n"
            "too, and it is why the 5% column reads <code>0.68</code> rather than a rounded\n",
            "<code>{{tl|Numdisplay}}</code> renders 0.68 as <code>0</code>, so anything under\n"
            "1 is printed plainly with two decimals instead, which is why the 5% column reads\n"
            "<code>0.68</code> rather than a rounded\n",
        ),
    ],
}

for path, pairs in FIX.items():
    f = pathlib.Path(path)
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new, 1)
        else:
            print("  MISS", path, repr(old.splitlines()[0][:60]))
    f.write_text(t, encoding="utf-8")
    print("done", path)
