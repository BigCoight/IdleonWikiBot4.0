"""Egg rarities, run from the terms of the game's breeding rules."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_4.breeding.breeding_rules import BREEDING_RULES
from idleonwikibot.facts.world_4.breeding.egg_rules import EGG_RULES
from idleonwikibot.models.world_4.breeding.breeding_egg_rarity import BreedingEggRarity
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

EXP, POWER, RANK_UP = "exp", "power", "rank_up"
NEXT_PET = "3rdMulti"

#: The breeding screen's switch the egg's multiplier tests, as the rule reads
#: it: 1 once egg rarity counts toward the next pet.
UNLOCKED = 'PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548")._GenINFO[53][1]'

#: The rarities: an egg rising a rarity is capped by ``Math.min(rarity + 1, 11)``.
RARITIES = bot_parameter(range(1, 12), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class BreedingEggRarityFacts(Repository[BreedingEggRarity]):
    """One row per rarity, keyed by the rarity.

    Each column runs one term the facts pass cut out of a larger rule (see
    :class:`facts.shapes.one.table_rules.EggRules`); the terms around it are
    the player's and are not in the table.
    """
    place = Place("Breeding")

    def build(self) -> None:
        rules = self.rules(EGG_RULES)
        breeding_rules = self.rules(BREEDING_RULES)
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
                self.refused(f"{EGG_RULES.name}", error)
                return
            self.add(str(rarity), row)
