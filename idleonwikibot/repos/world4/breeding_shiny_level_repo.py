"""Shiny pet levels, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.models.world4.breeding_shiny_level import BreedingShinyLevel
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE, ASKED = "breeding_rules", "SpecialPassives", "REQ"

#: The levels past 1: the ``"Lv"`` count tests 19 thresholds, so level 20 is
#: the last.
LEVELS = range(2, 21)


class BreedingShinyLevelRepo(Repository[BreedingShinyLevel]):
    """``Breeding("SpecialPassives", "REQ")`` per level, keyed by the level reached.

    ``"REQ"`` reads the pet's current level through ``Breeding("SpecialPassives",
    "Lv")``, which is bound to the level below the one reached.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for level in LEVELS:
            bindings = {"Breeding(...)": lambda *_args, below=level - 1: below, "DNSM": {"h": {}}}
            try:
                days = rules[RULE].run(ASKED, 0, 0, bindings=bindings)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            self.add(str(level), BreedingShinyLevel(level=level, days_exceeded=days))
