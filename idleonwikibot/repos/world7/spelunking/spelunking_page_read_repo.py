"""How many lore levels a read gives by stack size, run from the game's rule."""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world7.spelunking.lore_page_read import LORE_PAGE_READ
from idleonwikibot.facts.world7.table_rules import STACK_CAP
from idleonwikibot.models.world7.spelunking.page_read import PageReadLevels
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_rules import least_whole

READ_FACT, CAP_FACT, CAP = "lore_page_read", "stack_cap", "HardCappy"

#: The draw's two ends: the least it gives, and the most short of 1.
LEAST_DRAW, MOST_DRAW = 0.0, 1 - 1e-12

#: The game's two logarithms, as its blocks compute them.
LOGS: dict[str, Any] = {
    "Log2(...)": lambda value: math.log(max(value, 1)) / math.log(2),
    "getLOG(...)": lambda value: math.log(max(value, 1)) / 2.30259,
}


class SpelunkingPageReadRepo(Repository[PageReadLevels]):
    """One row per count of levels, from 1 to the most the largest stack can give.

    The stacks run from the least a read accepts (the ``lore_page_read`` fact's
    ``refused_below``, rounded up) to the game's stack cap
    (``MaxCapacity("HardCappy")``); the chapter bonus to the levels is 0.
    """
    category = "Worlds/7"

    def build(self) -> None:
        read = self.fact(LORE_PAGE_READ)
        caps = self.rules(STACK_CAP)
        if read is None or caps is None:
            return
        rule = read.levels_gained

        def levels(stack: int, draw: float) -> float:
            bindings = {**LOGS, "Spelunk(...)": lambda *_: 0, "random.randomFloat()": draw}
            return float(run_rule(rule.expression, tuple(rule.inputs), (stack, 0), bindings, ()))

        try:
            cap = int(caps[CAP].run())
            least = math.ceil(float(read.refused_below))
            most = int(levels(cap, MOST_DRAW))
            for count in range(1, most + 1):

                def gives(draw: float, count: int = count) -> Any:
                    return lambda stack: levels(stack, draw) >= count

                can = least_whole(gives(MOST_DRAW), least, cap)
                always = least_whole(gives(LEAST_DRAW), least, cap)
                if can is None:
                    continue
                self.add(str(count), PageReadLevels(levels=count, can_from=can, always_from=always))
        except RuleRefused as error:
            self.version.problem(f"{READ_FACT}: {error}")
