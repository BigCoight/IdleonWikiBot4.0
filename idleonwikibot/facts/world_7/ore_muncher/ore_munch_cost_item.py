"""The item an Ore Muncher food's level is paid in, from the screen that buys it.

The purchase takes the food's price of the item the cost type names::

    removeitems("Ore" + OreMunch("CostType", muncher, food), OreMunch("CostQTY", muncher, food), "InventoryStorage")

The record is the item's name before the cost type: the item is that and the cost type, ``Ore1``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal, Screen
from idleonwikibot.facts.shapes.holes import Code, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class OreMunchCostItem(Model):
    """The ``ore_munch_cost_item`` record."""

    #: The item's name before the food's cost type (`OreMunch("CostType", muncher, food)`).
    prefix: str


ORE_MUNCH_COST_ITEM = Fact(
    name="ore_munch_cost_item",
    at=WHOLE_FILE,
    about="the item an Ore Muncher food's level is paid in",
    read=Pieces(
        anchor=Screen(holds=(Literal("OM_BG.png"),)),
        pieces=('removeitems($prefix + OreMunch("CostType", $_, $_), OreMunch("CostQTY", $_, $_), $storage)',),
        holes={"prefix": Text(), "storage": Code()},
        checks=("storage",),
    ),
    gives=OreMunchCostItem,
    place=Place("Ore Muncher"),
)
