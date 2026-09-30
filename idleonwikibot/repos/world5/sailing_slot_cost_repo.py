"""Sailing's slot prices, run from the game's own rule."""

from __future__ import annotations

import math

from idleonwikibot.models.world5.sailing_slot_cost import SailingSlotCost
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE = "sailing_rules", "NewCaptBoatSlot"

#: The rule's first input: which kind of slot.
CAPTAIN, SHIP = 0, 1

#: The slots the table holds: the wiki's range. The rule has no ceiling.
SLOTS = range(2, 21)


class SailingSlotCostRepo(Repository[SailingSlotCost]):
    """``Sailing("NewCaptBoatSlot", kind, slot - 1)`` per slot, keyed by the slot.

    A slot is bought once ``Sailing[1][0]``, the gold bars held, is at least the
    cost, so each cost is the rule's value rounded up.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for slot in SLOTS:
            try:
                captain = rules[RULE].run(CAPTAIN, slot - 1)
                ship = rules[RULE].run(SHIP, slot - 1)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            row = SailingSlotCost(
                slot=slot, captain_cost=math.ceil(captain), ship_cost=math.ceil(ship)
            )
            self.add(str(slot), row)
