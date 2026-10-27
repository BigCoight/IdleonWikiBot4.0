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

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.world_2.weekly_battles.weekly_trophies import WeeklyTrophies
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Any]) -> Record:
    return {
        "base": holes["base"],
        "offset": holes["offset"],
        "per": holes["per"],
        "clouds": [holes["first_cloud"], holes["second_cloud"]],
        "difficulties": holes["difficulties"],
    }


WEEKLY_TROPHIES = Fact(
    name="weekly_trophies",
    at=WHOLE_FILE,
    about="how many Trophies each Weekly Battles difficulty pays",
    read=Pieces(
        anchor=Literal("CloudBonus"),
        pieces=(
            Same(
                "this._DN2 = floor($base + (OptionsListAccount[187] + $offset) / $per"
                ' + (Dreamstuff("CloudBonus", $first_cloud) + Dreamstuff("CloudBonus", $second_cloud)))'
            ),
            Same("OptionsListAccount[186] >= $_ && $difficulties > OptionsListAccount[187]"),
        ),
        holes={
            "base": Int(0, 1000),
            "offset": Int(0, 100),
            "per": Int(1, 100),
            "first_cloud": Int(0, 1000),
            "second_cloud": Int(0, 1000),
            "difficulties": Int(1, 100),
        },
        record=_record,
    ),
    gives=WeeklyTrophies,
    publish=OneRow("trophies", place=Place("Weekly Battles")),
)
