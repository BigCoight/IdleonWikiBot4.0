"""The average drops of one kill at any drop rate, checked against the game's own rule."""

from __future__ import annotations

import math

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.enemies.coin_drop_rule import COIN_DROP
from idleonwikibot.models.enemies.drop_average import DropAverage
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.drop_count_facts import (
    DROP_RATES,
    HALF,
    RULE,
    WHOLE,
    average_count,
)

#: One kill's average, over the chance and the drop rate: past two sure drops the product rounded with
#: halves up, and up to there one drop at most (the rule draws a second only where a kill is several).
ROUNDED_ABOVE = bot_parameter(2, why="the formula's own bound, refused where the game's rule differs at any listed rate")
FORMULA = "ifless(2, chance * dropRate, jsround(chance * dropRate), min(1, chance * dropRate))"


def average_at(chance: float, rate: float) -> float:
    """:data:`FORMULA`, worked out."""
    sure = chance * rate
    return math.floor(sure + 0.5) if sure > ROUNDED_ABOVE else min(1.0, sure)


class DropAverageRepo(Repository[DropAverage]):
    """One row, keyed by the rule: the formula, where the game's rule gives its value at every drop rate
    `DropCountFacts` lists; none, and a problem, where it does not."""

    place = Place("Enemies")

    def build(self) -> None:
        rules = self.rules(COIN_DROP)
        if rules is None:
            return
        try:
            wrong = [(chance, rate) for rate in DROP_RATES for chance in (HALF, WHOLE)
                     if not math.isclose(average_count(rules[RULE], chance, rate), average_at(chance, rate), abs_tol=1e-8)]
            if wrong:
                raise RuleRefused(f"the average's formula is not the rule's at {wrong[:3]}")
        except RuleRefused as error:
            self.refused(COIN_DROP.name, error)
            return
        self.add(RULE, DropAverage(formula=FORMULA, rounded_above=ROUNDED_ABOVE, half=HALF, whole=WHOLE))
