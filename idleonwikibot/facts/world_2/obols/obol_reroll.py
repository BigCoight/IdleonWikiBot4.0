"""What rerolling an obol at the altar can change, and how likely each change is.

The altar's reroll makes ``rolls`` independent rolls on the obol's bonus stats,
each a chain the code walks in order::

    1 == randomInt(0, 10) && Type != CIRCLE_OBOL && Type != SQUARE_OBOL ? Weapon_Power = randomInt(-1, 1)
    : 1 == randomInt(0, 4) ? STR = randomInt(-1, 1 + ID)
    : 1 == randomInt(0, 3) ? AGI = ...
    : 1 == randomInt(0, 2) ? WIS = ...
    : 1 == randomInt(0, 2) ? LUK = ...
    : 1 == randomInt(1, 2) && UQ2txt != "0" ? UQ2val = randomInt(-1, 1)
    : UQ1txt != "0" && UQ1val = randomInt(-1, 1)

``randomInt`` takes both ends. ``ID`` is the obol's rarity from 0. A later roll
on the same stat replaces the earlier, and the bonus map is emptied first, so
a reroll keeps nothing of the last one. The record holds the steps in order,
each with its odds (``1 == randomInt(low, high)``), the obol types it skips,
the misc text it needs, and its range, its top as the code writes it.

The chain is read on the canonical tree of the loop holding the first step's
skipped type: the loop's ``if`` is the first step, its ``else`` the rest.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.written import Spliced
from idleonwikibot.facts.world_2.obols.rerolls_reader import Rerolls
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Step(Model):
    """One of ``ObolRerollRecord.steps``."""

    stat: str
    odds: list[int] | None
    skips: list[str]
    needs: str
    low: int
    high: str


class ObolRerollRecord(Model):
    """The ``obol_reroll`` record."""

    rolls: int
    steps: list[Step]


OBOL_REROLL = Fact(
    name="obol_reroll",
    at=WHOLE_FILE,
    about="the stats an obol reroll can change, the odds of each and their range",
    read=Rerolls(
        # The type the first step skips: its loop is the reroll.
        Literal("CIRCLE_OBOL"),
        # A range's top as the code writes it, the obol's rarity as ``ID``.
        Spliced(names=(("ItemDefinitionsGET.h[$_].h.ID", "ID"),)),
    ),
    gives=ObolRerollRecord,
    place=Place("Obols"),
)
