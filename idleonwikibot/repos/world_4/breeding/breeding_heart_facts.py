"""Breedability hearts, run from the game's own rules."""

from __future__ import annotations

from idleonwikibot.facts.rules import GameRule, RuleRefused
from idleonwikibot.facts.world7.table_rules import BREEDING_RULES
from idleonwikibot.models.world_4.breeding.breeding_heart import BreedingHeart
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_real
from idleonwikibot.repos._core.places import Place

MULTI, HEART = "2ndMulti", "heart"

#: The breeding screen's switch the multiplier tests, as the rule reads it: 1
#: once breedability is unlocked.
UNLOCKED = 'PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548")._GenINFO[53][0]'

#: The pet the multiplier is run for, world 0 pet 0: every pet's is the same
#: formula of its own breedability.
WORLD, PET = 0, 0

#: The hearts: the image index is capped by the rule's ``Math.min(9, ...)``.
HEARTS = range(0, 10)

#: The search bounds: every heart's multiplier is below the first, and its
#: breedability below the second.
MOST_MULTI, MOST_BREEDABILITY = 1e3, 1e12


class BreedingHeartFacts(Repository[BreedingHeart]):
    """One row per heart, keyed by the game's heart index.

    Both columns are searched for on the game's rules rather than solved: the
    least multiplier whose heart is at least the row's, then the least
    breedability whose multiplier is at least that.
    """
    place = Place("Breeding")

    def build(self) -> None:
        rules = self.rules(BREEDING_RULES)
        if rules is None:
            return
        for heart in HEARTS:

            def draws(multi: float, heart: int = heart) -> bool:
                return self._heart(rules[HEART], multi) >= heart

            try:
                multi = least_real(draws, 1.0, MOST_MULTI)

                def gives(breedability: float, least: float = multi or 0.0) -> bool:
                    return self._multi(rules[MULTI], breedability) >= least

                needed = None if multi is None else least_real(gives, 0.0, MOST_BREEDABILITY, 4)
            except RuleRefused as error:
                self.refused(f"{BREEDING_RULES.name}", error)
                return
            if multi is None or needed is None:
                self.version.problem(f"{BREEDING_RULES.name}: heart {heart} is not reached")
                continue
            row = BreedingHeart(heart=heart, multi_required=multi, breedability_required=needed)
            self.add(str(heart), row)

    @staticmethod
    def _heart(rule: GameRule, multi: float) -> float:
        pet = {"this._GenINFO[44]": WORLD, "this._GenINFO[46]": PET}
        return rule.run(bindings={"Breeding(...)": lambda *_args: multi, **pet})

    @staticmethod
    def _multi(rule: GameRule, breedability: float) -> float:
        breeding: list[list[float]] = [[0] for _ in range(WORLD + 14)]
        breeding[WORLD + 13] = [breedability]
        return rule.run(0, WORLD, PET, bindings={"Breeding": breeding, UNLOCKED: 1})
