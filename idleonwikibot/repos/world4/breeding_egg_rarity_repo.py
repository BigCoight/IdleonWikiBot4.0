"""Egg rarities, run from the terms of the game's breeding rules."""

from __future__ import annotations

from idleonwikibot.models.world4.breeding_egg_rarity import BreedingEggRarity
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, EXP, POWER, RANK_UP = "egg_rules", "exp", "power", "rank_up"
BREEDING, NEXT_PET = "breeding_rules", "3rdMulti"

#: The breeding screen's switch the egg's multiplier tests, as the rule reads
#: it: 1 once egg rarity counts toward the next pet.
UNLOCKED = 'PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548")._GenINFO[53][1]'

#: The rarities: an egg rising a rarity is capped by ``Math.min(rarity + 1, 11)``.
RARITIES = range(1, 12)


class BreedingEggRarityRepo(Repository[BreedingEggRarity]):
    """One row per rarity, keyed by the rarity.

    Each column runs one term the facts pass cut out of a larger rule (see
    :func:`facts.world7.table_rules.read_egg_rules`); the terms around it are
    the player's and are not in the table.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        breeding_rules = game_rules(self, BREEDING)
        if rules is None or breeding_rules is None:
            return
        for rarity in RARITIES:
            breeding = [[rarity], [], [0, 0, 0, 0, 0, 0]]
            try:
                row = BreedingEggRarity(
                    rarity=rarity,
                    exp_multiplier=rules[EXP].run(bindings={"Breeding": breeding}),
                    power_multiplier=rules[POWER].run(0, rarity),
                    rank_up_chance=rules[RANK_UP].run(0, bindings={"Breeding": breeding}),
                    next_pet_multiplier=breeding_rules[NEXT_PET].run(0, 0, 0, bindings={"Breeding": breeding, UNLOCKED: 1}),
                )
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            self.add(str(rarity), row)
