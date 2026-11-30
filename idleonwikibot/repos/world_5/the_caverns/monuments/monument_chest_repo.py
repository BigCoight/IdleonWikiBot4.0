"""Each monument's reward chest level, from the ``monument_chest_levels`` and ``monument_bonus_levels`` code facts."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.monuments.monument_chest_rules import (
    MONUMENT_BONUS_LEVELS,
    MONUMENT_CHEST_LEVELS,
)
from idleonwikibot.facts.world_5.the_caverns.monuments.monument_reward_waves import (
    LARGEST_RANDOM,
)
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models.world_5.the_caverns.monuments.monument_chest import (
    MonumentChest,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_terms import call_index
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo

#: What each monument's rules are named by: ``<Monument>_ChestLevel``, ``<Monument>_ChestBonusLevel``.
LEVEL, RAISED, BONUS = "_ChestLevel", "_ChestBonusLevel", "AllMonuments_BonusLVs"
#: The page input of the level's draw.
ROLL = "roll"


class MonumentChestRepo(Repository[MonumentChest]):
    """One row per monument the chest fact reads, keyed by the monument's name in the game's rules.

    The least and the most are the level's rule with the draw (``random.randomFloat()``) at its
    smallest and at its largest; the companion is the one the bonus levels read. A build without the
    facts holds nothing here.
    """

    place = Place("The Caverns", "Monuments")
    companions: CompanionRepo

    def build(self) -> None:
        levels, bonus = self.fact(MONUMENT_CHEST_LEVELS), self.rule(MONUMENT_BONUS_LEVELS, BONUS)
        if levels is None or bonus is None:
            return
        index = call_index(bonus.page_inputs["companion"])
        companions = self.companions.as_list
        if not 0 <= index < len(companions):
            self.version.problem(f"MonumentChestRepo: companion {index} is past the build's {len(companions)}")
            return
        pet = companions[index]
        for key in levels.rules:
            if not key.endswith(LEVEL) or key.removesuffix(LEVEL) + RAISED not in levels.rules:
                continue
            monument = key.removesuffix(LEVEL)
            self.add(monument, MonumentChest(
                monument=monument,
                least=RuleFormula(fact=MONUMENT_CHEST_LEVELS.name, rule=key, arguments=[], bound={ROLL: 0}),
                most=RuleFormula(fact=MONUMENT_CHEST_LEVELS.name, rule=key, arguments=[], bound={ROLL: LARGEST_RANDOM}),
                raised=RuleFormula(fact=MONUMENT_CHEST_LEVELS.name, rule=monument + RAISED, arguments=[]),
                bonus_levels=RuleFormula(fact=MONUMENT_BONUS_LEVELS.name, rule=BONUS, arguments=[]),
                companion_name=str(pet.display_name), companion_bonus=pet.bonus,
            ))
