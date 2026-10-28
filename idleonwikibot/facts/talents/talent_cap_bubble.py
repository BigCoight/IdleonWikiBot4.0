"""A talent whose highest level is a bubble's level plus a meal's bonus: ``SkillLevelsMAX[t]``.

The game sets Toilet Paper Postage's highest level from the Stamp Tramp bubble and a meal::

    SkillLevelsMAX[625] = floor(max(1, CauldronInfo[3][5] + MealBonus("TPpete")))

so its cap has no top of its own: it is the bubble's level plus the meal's bonus, and at least
``least``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class TalentCapBubbleRecord(Model):
    """The ``talent_cap_bubble`` record."""

    #: The talent whose highest level is set.
    talent: int
    #: The lowest it is set to.
    least: int
    #: The bubble whose level it adds: its cauldron and its place in it, from 0.
    cauldron: int
    bubble: int
    #: The meal bonus it adds, by the key the meals name it with.
    meal: str


TALENT_CAP_BUBBLE = Fact(
    name="talent_cap_bubble",
    at=WHOLE_FILE,
    about="the talent whose highest level is a bubble's level plus a meal's bonus",
    read=Pieces(
        anchor=Literal("TPpete"),
        pieces=("SkillLevelsMAX[$talent] = floor(max($least, CauldronInfo[$cauldron][$bubble]"
                " + MealBonus($meal)))",),
        holes={"talent": Int(), "least": Int(), "cauldron": Int(), "bubble": Int(),
               "meal": Text()},
    ),
    gives=TalentCapBubbleRecord,
    place=Place("Talents"),
)
