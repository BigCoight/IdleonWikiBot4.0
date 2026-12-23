"""What the bubble screen fills a cauldron bubble's ``$`` with.

The screen draws a bubble's text with ``{`` its bonus and then, for a few
bubbles named by cauldron and position, replaces ``$``::

    0 == C && 7 == B ? (T = replace(T, "{", bonus), T = replace(T, "$", "Pickaxes_and_Fishing_Rods."))
    : 0 == C && 5 == B ? T = replace(T, "$", FormatBonuses(bonus * getLOG(max(PlayerHPmax() - 250, 1)), ...))
    ...

where ``C`` is the cauldron (0 Power, 1 Quicc, 2 High-IQ, 3 Kazam) and ``B`` the
bubble's position in it. A ``$`` filled with a string is a fixed list the game
writes in code; one filled with an expression reads the player (their HP,
speed, MP, the cauldrons' totals) and is a number a page has no save to fill.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.fills import Filled, Fills
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


def _record(filled: Filled) -> Record:
    """``{"literals": {"0:7": "Pickaxes and Fishing Rods."}, "from_save": ["0:5", ...]}``.

    Keys are ``cauldron:position``, both from 0.

    Raises:
        FactNotFound: If no bubble's ``$`` is filled with a string.
    """
    literals: dict[str, Json] = {}
    from_save: list[Json] = []
    for key, marks in filled.items():
        value = marks["$"]
        if len(value) >= 2 and value[0] == value[-1] == '"' and '"' not in value[1:-1]:
            literals[key] = value[1:-1].replace("_", " ")
        else:
            from_save.append(key)
    if not literals:
        raise FactNotFound("the bubble screen fills no $ with a string")
    return {"literals": literals, "from_save": from_save}


class AlchemyBubbleFillsRecord(Model):
    """The ``alchemy_bubble_fills`` record."""

    literals: dict[str, str]
    from_save: list[str]


#: The screen's fills follow its read of the bubble's description list.
ALCHEMY_BUBBLE_FILLS = Fact(
    name="alchemy_bubble_fills",
    at=WHOLE_FILE,
    about="what the bubble screen fills a cauldron bubble's $ with",
    read=Fills(
        anchor=Name("AlchemyDescription"),
        start="CustomLists.h.AlchemyDescription[$cauldron][$bubble]",
        record=_record,
    ),
    gives=AlchemyBubbleFillsRecord,
    place=Place("Alchemy", "Alchemy Bubbles"),
)
