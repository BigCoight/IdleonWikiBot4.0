"""A meal's level-up cost, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_4.cooking.cooking_rules import COOKING_RULES
from idleonwikibot.models.world_4.cooking.cooking_meal_level_cost import (
    CookingMealLevelCost,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.sailing.artifacts.sailing_artifact_repo import (
    SailingArtifactRepo,
)

RULE, MOST = "CookingMenuMealCosts", "CookingMealMaxLVlol"

#: The artifact whose bonus raises every meal's highest level: Causticolumn.
CAUSTICOLUMN = section_column(17)

#: How the game multiplies an artifact's bonus at each tier past the first:
#: it tests the tier's text, "The artifact's main bonus is doubled!", and
#: multiplies by the number the word names.
TIER_WORDS = {"doubled": 2, "tripled": 3, "quadrupled": 4, "quintupled": 5, "sixtupled": 6, "seventupled": 7}


def top_tier_times(artifact: Any) -> int:
    """What an artifact's last tier multiplies its main bonus by: the number its tier text names."""
    tiers = [artifact.ancient_bonus, artifact.eldritch_bonus, artifact.sovereign_bonus,
             artifact.omnipotent_bonus, artifact.transcendent_bonus, artifact.verisimilitude_bonus]
    return max([1] + [number for text in tiers if text for word, number in TIER_WORDS.items() if word in str(text)])

#: The player's state the rule reads, held at none: the companion that divides
#: the cost, achievement 233, and the dream cloud applied over the upgrades
#: counted in ``OptionsListAccount[193]`` and ``Dream[11]``.
NO_REDUCTIONS: dict[str, Any] = {
    "Companions(162)": 0,
    "AchieveStatus(233)": 0,
    'Dreamstuff("CloudBonus",33)': 0,
    "OptionsListAccount": {193: 0},
    "Dream": {11: 0},
}


class CookingMealLevelCostRepo(Repository[CookingMealLevelCost]):
    """``CookingR("CookingMenuMealCosts")`` per level, keyed by the level, for meal 0.

    Every meal pays the same: the rule reads only the meal's level,
    ``Meals[0][meal]``. The levels run from 0 to one below the highest a meal
    reaches, ``CookingR("CookingMealMaxLVlol")`` with everything that raises
    it at its most (:meth:`highest_level`).
    """

    sections = ("ArtifactInfo",)
    place = Place("Cooking")

    artifacts: SailingArtifactRepo

    def highest_level(self, rules: dict[str, Any]) -> int:
        """The highest meal level, everything that raises it at its most.

        Causticolumn's bonus at its last tier (its bonus times the number that
        tier's text names), both Jade Emporium upgrades and the Lore Boss
        bought, and the Grimoire's upgrade past the rule's own cap.

        Raises:
            RuleRefused: The rule reads anything else.
        """
        artifact = self.artifacts.as_list[CAUSTICOLUMN]
        times = top_tier_times(artifact)
        bindings: dict[str, Any] = {
            "Sailing(...)": lambda *_: float(artifact.qty_bonus) * times,
            "Ninja(...)": lambda *_: 1,
            "Spelunk(...)": lambda *_: 1,
            "Summoning(...)": lambda *_: float("inf"),
            "MenagerieStuff(...)": lambda *_: 1,
        }
        return int(rules[MOST].run(0, 0, bindings=bindings))

    def build(self) -> None:
        rules = self.rules(COOKING_RULES)
        if rules is None:
            return
        try:
            most = self.highest_level(rules)
        except (RuleRefused, IndexError, OverflowError) as error:
            self.refused(f"{COOKING_RULES.name}: {MOST}", error)
            return
        for level in range(0, most):
            bindings = {**NO_REDUCTIONS, "Meals": [[level]]}
            try:
                cost = rules[RULE].run(0, 0, bindings=bindings)
            except RuleRefused as error:
                self.refused(f"{COOKING_RULES.name}", error)
                return
            self.add(str(level), CookingMealLevelCost(level=level, cost=cost))
