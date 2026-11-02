"""What the Lamp's wishes cost: each wish's next wish by the wishes of it made (``LampWishCost``), and the
curved wishes' cost formula (``lamp_wish_costs``)."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import BUFF_CAVERN_RULES
from idleonwikibot.facts.world_5.the_caverns.lamp_wish_costs import (
    LAMP_WISH_COSTS,
    LampWishCostsRecord,
    WishCost,
)
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish_cost import LampWishCost
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.fact_groups import FactEntries
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wishes import LampWishRepo


def costs_of(record: LampWishCostsRecord) -> Mapping[str, WishCost]:
    """Each curved wish's cost formula by the wish's place, as ``lamp_wish_costs`` reads it."""
    return record.root


class LampWishCostFacts(Repository[LampWishCost]):
    """A row per curved wish, keyed by its place in the Lamp's list."""

    costs = FactEntries(LAMP_WISH_COSTS, costs_of, LampWishCost, key="wish")
    place = Place("The Caverns", "The Lamp")
    row_key = "wish"


class LampWishCostStepRepo(SteppedRepo):
    """What a wish's next wish costs at each count of it made, read at the wish's own slot; a wish
    the game has not made costs 999999."""

    place = Place("The Caverns", "The Lamp")
    declared = Rule(BUFF_CAVERN_RULES, "LampWishCost", over=LampWishRepo, args=("index",), slot_by="index", mode=Mode.STEPPED)
