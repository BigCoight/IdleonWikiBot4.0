"""The least and most level of a Talent Book Library book, and what raises each.

``ArbitraryCode``'s ``"minBookLv"`` and ``"maxBookLv"``::

    minBookLv: round(101 + 5 * GemItemsPurchased[113] + (GetBribeBonus("18") + Atoms[7]))
    maxBookLv: round(125 + Sailing("ArtifactBonus", 21) + Summoning("WinBonus", 19) + 10 * min(Atoms[7], 1)
                     + (min(5, max(0, 5 * AchieveStatus(145))) + SaltLick(4) + TaskShopDesc[2][2][11] * Tasks[2][2][2]))

and the Summoning winner bonus the most reads, ``WinBonus``'s arm for it::

    3.5 * SummWinBonus[19] * (1 + Ninja("PristineBon", 8) / 100) * (1 + 10 * GemItemsPurchased[11] / 100)
        * (1 + (Sailing("ArtifactBonus", 32) + min(10, Tasks[2][5][4]) + AchieveStatus(379) + AchieveStatus(373)
                + GetSetBonus("GODSHARD_SET") + 50 * Thingies("Have_ban_i")) / 100)
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

N = r"(\d+(?:\.\d+)?)"
ATTR = r'c\.asNumber\(a\.engine\.getGameAttribute\("{}"\)\[{}\]\)'
LEAST = re.compile(
    r'"minBookLv"==e\?Math\.round\(' + N + r"\+" + N + r"\*" + ATTR.format("GemItemsPurchased", r"(\d+)")
    + r'\+\(\w\._customBlock_GetBribeBonus\("(\d+)"\)\+' + ATTR.format("Atoms", r"(\d+)") + r"\)\)"
)
MOST = re.compile(
    r'"maxBookLv"==e\?Math\.round\(' + N + r'\+\w\._customBlock_Sailing\("ArtifactBonus",(\d+),0\)'
    r'\+\w\._customBlock_Summoning\("WinBonus",(\d+),0\)\+' + N + r"\*Math\.min\(" + ATTR.format("Atoms", r"(\d+)")
    + r",1\)\+\(Math\.min\(" + N + r",Math\.max\(0," + N + r"\*\w\._customBlock_AchieveStatus\((\d+)\)\)\)"
    r"\+\w\._customBlock_SaltLick\((\d+)\)\+c\.asNumber\(a\.engine\.getGameAttribute\(\"CustomLists\"\)\.h\."
    r"TaskShopDesc\[(\d+)\]\[(\d+)\]\[(\d+)\]\)\*" + ATTR.format("Tasks", r"(\d+)\]\[(\d+)\]\[(\d+)") + r"\)\)"
)
WINNER = (
    r"{bonus}==t\?" + N + r'\*c\.asNumber\(a\.engine\.getGameAttribute\("DNSM"\)\.h\.SummWinBonus\[0\|t\]\)'
    r'\*\(1\+\w\._customBlock_Ninja\("PristineBon",(\d+),0\)/100\)\*\(1\+' + N + r"\*"
    + ATTR.format("GemItemsPurchased", r"(\d+)") + r'/100\)\*\(1\+\(\w\._customBlock_Sailing\("ArtifactBonus",(\d+),0\)'
    r"\+\(Math\.min\(" + N + "," + ATTR.format("Tasks", r"(\d+)\]\[(\d+)\]\[(\d+)") + r"\)"
    r"((?:\+\(\w\._customBlock_AchieveStatus\(\d+\))+)"
    r'\+\(\w\._customBlock_GetSetBonus\("(\w+)","Bonus",0,0\)\+' + N + r'\*\w\._customBlock_Thingies\("Have_ban_(\w+)",0,0\)'
)


class BookLeast(Model):
    """``base + gem_each * <gem purchase gem>`` + bribe ``bribe`` + atom ``atom``'s level."""

    base: float
    gem_each: float
    gem: int
    bribe: int
    atom: int


class BookMost(Model):
    """``base`` + artifact ``artifact`` + winner bonus ``winner`` + ``atom_each`` once atom ``atom`` is
    levelled + ``achievement_each`` for achievement ``achievement`` (at most ``achievement_most``) +
    Salt Lick ``salt`` + merit ``merit`` (``[shop, row]``) at its level."""

    base: float
    artifact: int
    winner: int
    atom_each: float
    atom: int
    achievement_most: float
    achievement_each: float
    achievement: int
    salt: int
    merit: list[int]


class WinnerMultipliers(Model):
    """Winner bonus ``bonus``: ``times`` its battles' sum, times ``1 + charm`` (Pristine Charm ``charm``),
    ``1 + gem_each * <gem purchase gem>``, and one plus the sum of artifact ``artifact``, merit ``merit``
    up to ``merit_most``, achievements ``achievements``, set ``set``'s bonus and ``bundle_each`` with
    bundle ``bundle``, each in hundredths."""

    bonus: int
    times: float
    charm: int
    gem_each: float
    gem: int
    artifact: int
    merit_most: float
    merit: list[int]
    achievements: list[int]
    set: str
    bundle_each: float
    bundle: str


class TalentBookLevelsRecord(Model):
    """The ``talent_book_levels`` record."""

    least: BookLeast
    most: BookMost
    winner: WinnerMultipliers


def read_talent_book_levels(root: Node, source: bytes) -> Record:
    """The two formulas and the winner bonus the most reads.

    Raises:
        FactNotFound: If a formula is not the shape above.
    """
    text = text_of(root, source)
    least, most = LEAST.search(text), MOST.search(text)
    if least is None or most is None:
        raise FactNotFound("minBookLv or maxBookLv is not the shape it was")
    winner_bonus = most.group(3)
    winner = re.search(WINNER.format(bonus=winner_bonus), text)
    if winner is None:
        raise FactNotFound(f"WinBonus {winner_bonus} is not the shape it was")
    w = winner.groups()
    return {
        "least": {"base": float(least[1]), "gem_each": float(least[2]), "gem": int(least[3]),
                  "bribe": int(least[4]), "atom": int(least[5])},
        "most": {"base": float(most[1]), "artifact": int(most[2]), "winner": int(most[3]),
                 "atom_each": float(most[4]), "atom": int(most[5]), "achievement_most": float(most[6]),
                 "achievement_each": float(most[7]), "achievement": int(most[8]), "salt": int(most[9]),
                 "merit": [int(most[10]), int(most[11])]},
        "winner": {"bonus": int(winner_bonus), "times": float(w[0]), "charm": int(w[1]), "gem_each": float(w[2]),
                   "gem": int(w[3]), "artifact": int(w[4]), "merit_most": float(w[5]), "merit": [int(w[7]), int(w[8])],
                   "achievements": [int(one) for one in re.findall(r"AchieveStatus\((\d+)\)", w[9])],
                   "set": w[10], "bundle_each": float(w[11]), "bundle": w[12]},
    }


TALENT_BOOK_LEVELS = Fact(
    name="talent_book_levels",
    at=WHOLE_FILE,
    about="the least and most Talent Book Library level, each source raising them, and the winner bonus's multipliers",
    read=read_talent_book_levels,
    gives=TalentBookLevelsRecord,
)
