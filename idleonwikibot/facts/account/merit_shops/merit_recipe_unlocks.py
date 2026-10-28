"""The anvil recipe each purchase of a merit shop row unlocks.

``_customEvent_TaskShopPurchase`` tests the shop (``N == this._GenINFO[2]``), the
row (``R == this._TriggerNUM``) and the row's level before the purchase
(``L == Tasks[2][shop][row]``), and unlocks one recipe:
``AnvilCraftStatus[tab][recipe] = 0`` (tab and recipe counted from 0, as
``ItemToCraftNAME`` holds them). The first purchase is level 0.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: What a purchase sets: a recipe's state, 0 being unlocked.
STATUS = "AnvilCraftStatus"
NUMBER = Int()


def _record(read: Json) -> Record:
    """Each unlock: the shop, the row, the level before the purchase, and the recipe's tab and place.

    Raises:
        FactNotFound: If no purchase unlocks a recipe under a shop, row and level test.
    """
    found = rows(read)
    if not found:
        raise FactNotFound(f"no merit purchase sets {STATUS}")
    return {"unlocks": [{name: one[name] for name in ("shop", "row", "level", "tab", "recipe")} for one in found]}


class MeritRecipeUnlocksRecord(Model):
    """The ``merit_recipe_unlocks`` record: each unlock in the code's order."""

    unlocks: list[dict[str, int]]


#: The anvil recipe each merit purchase unlocks.
MERIT_RECIPE_UNLOCKS = Fact(
    name="merit_recipe_unlocks",
    at=WHOLE_FILE,
    about="the anvil recipe each purchase of a merit shop row unlocks",
    read=Collect(
        f"{STATUS}[$tab][$recipe] = 0",
        holes={"tab": NUMBER, "recipe": NUMBER},
        anchor=Literal(STATUS),
        tests=(
            ("this._GenINFO[2] == $shop", {"shop": NUMBER}),
            ("this._TriggerNUM == $row", {"row": NUMBER}),
            ("Tasks[2][$_][$_] == $level", {"level": NUMBER}),
        ),
        least=0,
        record=_record,
    ),
    gives=MeritRecipeUnlocksRecord,
    place=Place("Merit Shops"),
)
