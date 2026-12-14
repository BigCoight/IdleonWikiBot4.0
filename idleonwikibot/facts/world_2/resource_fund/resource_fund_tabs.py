"""The Resource Fund's tabs a player can open, from the screen's tab click.

A click on a tab opens it, except a tab the screen lists, which shows a popup instead::

    engine.contains(["1", "2", "3"], "" + min(4, floor((getMouseX() - 239) / 72)))
        ? (PopupType = 187, ...) : (... the tab opens ...)

The record is the last tab and the tabs that do not open.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal, Screen
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.whole_lists import Wholes
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class ResourceFundTabs(Model):
    """The ``resource_fund_tabs`` record: tabs 0 to ``last``, of which ``closed`` do not open."""

    last: int
    closed: list[int]


RESOURCE_FUND_TABS = Fact(
    name="resource_fund_tabs",
    at=WHOLE_FILE,
    about="the Resource Fund's tabs a player can open",
    read=Pieces(
        anchor=Screen(holds=(Literal("RF_BG.png"),)),
        pieces=('engine.contains($closed, "" + min($last, $_))',),
        holes={"closed": Wholes(), "last": Int()},
    ),
    gives=ResourceFundTabs,
    place=Place("Resource Fund"),
)
