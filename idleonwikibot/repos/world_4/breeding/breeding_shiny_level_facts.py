"""Shiny pet levels, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_4.breeding.breeding_rules import BREEDING_RULES
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_max_levels import (
    MENAGERIE_MAX_LEVELS,
    SHINY_RULE,
)
from idleonwikibot.models.world_4.breeding.breeding_shiny_level import BreedingShinyLevel
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

RULE, ASKED = "SpecialPassives", "REQ"

#: The last level before the Luminous Menagerie: the ``"Lv"`` count tests 19
#: thresholds. A build with the Menagerie reads its top from ``menagerie_max_levels``.
BEFORE_MENAGERIE = pending(20)



class BreedingShinyLevelFacts(Repository[BreedingShinyLevel]):
    """``Breeding("SpecialPassives", "REQ")`` per level, keyed by the level reached.

    ``"REQ"`` reads the pet's current level through ``Breeding("SpecialPassives",
    "Lv")``, which is bound to the level below the one reached.
    """
    place = Place("Breeding")
    #: A build before the Menagerie has no ``menagerie_max_levels``.
    facts_optional = True

    def _top(self) -> int:
        """The highest shiny level: the rule's base and the Menagerie unlock's levels."""
        unlocks = self.fact(MENAGERIE_MAX_LEVELS)
        held = unlocks.rules.get(SHINY_RULE) if unlocks is not None else None
        if held is None or held.base is None:
            return BEFORE_MENAGERIE
        return held.base + sum(one.times for one in held.sources)

    def build(self) -> None:
        rules = self.rules(BREEDING_RULES)
        if rules is None:
            return
        for level in range(2, self._top() + 1):

            def below(*_arguments: Evaluated, below: int = level - 1) -> Evaluated:
                return below

            bindings: dict[str, Evaluated] = {"Breeding(...)": below, "DNSM": {"h": {}}}
            try:
                days = rules[RULE].run(ASKED, 0, 0, bindings=bindings)
            except RuleRefused as error:
                self.refused(f"{BREEDING_RULES.name}", error)
                return
            self.add(str(level), BreedingShinyLevel(level=level, days_exceeded=days))
