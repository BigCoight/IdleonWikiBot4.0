"""How many lore levels a read gives by stack size, run from the game's rule."""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.items.stack_cap import STACK_CAP
from idleonwikibot.facts.world_7.spelunking.spelunking_lore.lore_page_read import (
    LORE_PAGE_READ,
)
from idleonwikibot.models.world_7.spelunking.page_read import PageReadLevels
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place

CAP = "HardCappy"

#: The pages the rows run to: the Red Jellyfish keeps a running total of the
#: pages read per chapter with no cap in the game's code, and the page lists
#: the nearest level at one quintillion pages.
PAGES_LIMIT = 10**18

#: The draw's two ends: the least it gives, and the most short of 1.
LEAST_DRAW, MOST_DRAW = 0.0, 1 - 1e-12

#: The game's two logarithms, as its blocks compute them.
LOGS: dict[str, Any] = {
    "Log2(...)": lambda value: math.log(max(value, 1)) / math.log(2),
    "getLOG(...)": lambda value: math.log(max(value, 1)) / 2.30259,
}


class SpelunkingPageReadFacts(Repository[PageReadLevels]):
    """One row per count of levels, from 1 to the most :data:`PAGES_LIMIT` pages can give.

    The stacks run from the least a read accepts (the ``lore_page_read`` fact's
    ``refused_below``, rounded up) to :data:`PAGES_LIMIT`; a count first reached
    past the game's stack cap (``MaxCapacity("HardCappy")``) is marked
    ``past_cap``. The chapter bonus to the levels is 0.
    """
    place = Place("Spelunking")

    def build(self) -> None:
        read = self.fact(LORE_PAGE_READ)
        caps = self.rules(STACK_CAP)
        if read is None or caps is None:
            return
        rule = read.levels_gained

        def levels(stack: int, draw: float) -> float:
            bindings = {**LOGS, "Spelunk(...)": lambda *_: 0, "random.randomFloat()": draw}
            return real(run_rule(rule.expression, tuple(rule.inputs), (stack, 0), bindings, ()))

        try:
            cap = int(caps[CAP].run())
            least = math.ceil(float(read.refused_below))
            limit = max(cap, PAGES_LIMIT)
            most = int(levels(limit, MOST_DRAW))
            for count in range(1, most + 1):

                def gives(draw: float, count: int = count) -> Any:
                    return lambda stack: levels(stack, draw) >= count

                can = least_whole(gives(MOST_DRAW), least, limit)
                always = least_whole(gives(LEAST_DRAW), least, limit)
                if can is None:
                    continue
                self.add(str(count), PageReadLevels(levels=count, can_from=can, always_from=always,
                                                    past_cap=can > cap))
        except RuleRefused as error:
            self.refused(f"{LORE_PAGE_READ.name}", error)
