"""The Hoops and Darts minigames' upgrades, read from the screen that draws them.

Each minigame's upgrade screen draws the selected upgrade's text from a literal
array, the prompt first::

    ["Select_an_upgrade,...", "+{%_Damage_to_Monsters", ...][selected + 1]

and fills ``{`` with the upgrade's level, ``OptionsListAccount[419 + selected]``
for Hoops. The minigame is told apart by the cost rule the same statement asks,
``Thingies("HoopsUpgCost")`` or ``Thingies("DartsUpgCost")``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Strings, Within
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A minigame's upgrade screen: the cost rule's key names the minigame, the
#: selected upgrade's text follows the prompt, and its level is written into it.
SCREEN = (
    "(-1 == this._GenINFO[$_] || $_ < Thingies($minigame, max(0, this._GenINFO[$_]), 0)) && $_,"
    ' this._DT1 = "" + [$_, $$$upgrades][round(this._GenINFO[$_] + 1)],'
    " 0 <= this._GenINFO[$_] && $slot"
)
#: Where the selected upgrade's level is kept: ``OptionsListAccount[n + selected]``.
SLOT = Within('$_.replace(this._DT1, "{", "" + OptionsListAccount[round($level_slot + this._GenINFO[$_])])', {"level_slot": Int()})


class Minigame(Model):
    """One of ``MinigameUpgradesRecord.minigames``."""

    minigame: str
    level_slot: int
    upgrades: list[str]


class MinigameUpgradesRecord(Model):
    """The ``minigame_upgrades`` record."""

    minigames: list[Minigame]


MINIGAME_UPGRADES = Fact(
    name="minigame_upgrades",
    at=WHOLE_FILE,
    about="the Hoops and Darts upgrades and where their levels are kept",
    read=Pieces(
        anchor=Literal("Select_an_upgrade,_these_bonuses_are_permanent_and_affect_the_rest_of_the_game!"),
        pieces=(Each(SCREEN, least=2, into="minigames", spread=("slot",)),),
        holes={"minigame": Text(suffix="UpgCost"), "slot": SLOT, "upgrades": Strings()},
    ),
    gives=MinigameUpgradesRecord,
    place=Place("Minigames"),
)
