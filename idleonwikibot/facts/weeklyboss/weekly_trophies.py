"""How many Trophies each Weekly Battles difficulty pays, from the kill handler.

When a boss's health runs out the handler moves the account to the next
difficulty (``OptionsListAccount[187] += 1``) and, the first time it reaches
that difficulty this week, pays::

    _DN2 = Math.floor(6 + (OptionsListAccount[187] + 1) / 3 + (CloudBonus(1) + CloudBonus(11)))

so each difficulty's Trophies are ``floor(base + (difficulty + offset) / per)``
plus two Equinox clouds' bonuses. A boss has as many difficulties as the
handler's ``5 > OptionsListAccount[187]`` lets it advance through.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.weeklyboss.weekly_trophies import WeeklyTrophies

SLOT = r"c\.asNumber\(a\.engine\.getGameAttribute\(\"OptionsListAccount\"\)\[187\]\)"
PAY = re.compile(
    rf"this\._DN2=Math\.floor\((\d+)\+\({SLOT}\+(\d+)\)/(\d+)\+\(m\._customBlock_Dreamstuff\(\"CloudBonus\",(\d+)\)"
    r"\+m\._customBlock_Dreamstuff\(\"CloudBonus\",(\d+)\)\)\)"
)
LAST = re.compile(rf"(\d+)>{SLOT}\)\{{if\(a\.engine\.getGameAttribute\(\"OptionsListAccount\"\)\[186\]")


def read_weekly_trophies(root: Node, source: bytes) -> Record:
    """``{"base", "offset", "per", "clouds", "difficulties"}``.

    Raises:
        FactNotFound: If the payment or the difficulty bound is not found once.
    """
    text = source.decode("utf-8", "replace")
    pays = set(PAY.findall(text))
    lasts = set(LAST.findall(text))
    if len(pays) != 1 or len(lasts) != 1:
        raise FactNotFound(f"the weekly Trophies are paid {len(pays)} ways and bounded {len(lasts)} ways, not one each")
    base, offset, per, first_cloud, second_cloud = pays.pop()
    return {"base": int(base), "offset": int(offset), "per": int(per),
            "clouds": [int(first_cloud), int(second_cloud)], "difficulties": int(lasts.pop())}


WEEKLY_TROPHIES = Fact(
    name="weekly_trophies",
    at=WHOLE_FILE,
    about="how many Trophies each Weekly Battles difficulty pays",
    read=read_weekly_trophies,
    gives=WeeklyTrophies,
    publish=OneRow("trophies", category="Misc/WeeklyBoss"),
)
