"""Sailing's slot prices, run from the game's own rule."""

from __future__ import annotations

import math

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_5.sailing.sailing_rules import SAILING_RULES
from idleonwikibot.models.world_5.sailing.sailing_slot_cost import SailingSlotCost
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

RULE = "NewCaptBoatSlot"

#: The rule's first input: which kind of slot.
CAPTAIN = bot_parameter(0, why="an argument or range the bot chooses when it runs the game's rule or samples a table")
SHIP = bot_parameter(1, why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: The slots the table holds: the wiki's range. The rule has no ceiling.
SLOTS = bot_parameter(range(2, 21), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class SailingSlotCostFacts(Repository[SailingSlotCost]):
    """``Sailing("NewCaptBoatSlot", kind, slot - 1)`` per slot, keyed by the slot.

    A slot is bought once ``Sailing[1][0]``, the gold bars held, is at least the
    cost, so each cost is the rule's value rounded up.
    """
    place = Place("Sailing")

    def build(self) -> None:
        rules = self.rules(SAILING_RULES)
        if rules is None:
            return
        for slot in SLOTS:
            try:
                captain = rules[RULE].run(CAPTAIN, slot - 1)
                ship = rules[RULE].run(SHIP, slot - 1)
            except RuleRefused as error:
                self.refused(f"{SAILING_RULES.name}", error)
                return
            row = SailingSlotCost(
                slot=slot, captain_cost=math.ceil(captain), ship_cost=math.ceil(ship)
            )
            self.add(str(slot), row)
