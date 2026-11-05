"""The Cape Vine page's join: the vine's rules with the map that unlocks them and the companion
that adds to their count.

Built for the build being sent, never exported; a View's row sits with it.
"""

from __future__ import annotations

from idleonwikibot.facts.world_4.cape_vine.cape_vine_multiplier_rule import (
    CAPE_VINE_MULTIPLIER,
)
from idleonwikibot.models._core.last_only import LastOnlyStats
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_4.cape_vine.cape_vine_rules import CapeVineRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.world_4.cape_vine.cape_vine_rules_facts import CapeVineRulesFacts


class CapeVinePageRules(LastOnlyStats):
    """The vine's rules, with the name the game shows for its ``unlock_map``, and its ``companion``'s
    name and what it adds to the count: ``companion_bonus`` owned, ``companion_levelled`` levelled; ``last_only`` the stats only the last deposited cape gives."""

    vine: CapeVineRules
    unlock_map_name: str
    companion_name: str
    companion_bonus: Numeric
    companion_levelled: Numeric
    #: The multiplier on a cape in the first slot, a golden one once any golden vine is owned.
    multiplier: RuleFormula


class CapeVineRulesView(View[CapeVinePageRules]):
    """`CapeVineRulesFacts`' one row joined with `MapNameRepo` and `CompanionRepo` by index.
    **An index the build's list does not reach, or a companion with no levelled bonus, is a
    problem**, which holds the page."""

    place = Place("Cape Vine")

    vine: CapeVineRulesFacts
    maps: MapNameRepo
    companions: CompanionRepo

    def build(self) -> None:
        maps, companions = self.maps.as_list, self.companions.as_list
        for one in self.vine.as_list:
            if not (0 <= one.unlock_map < len(maps) and 0 <= one.companion < len(companions)):
                self.version.problem(f"CapeVineRulesView: map {one.unlock_map} or companion {one.companion} is past the build's lists")
                return
            pet = companions[one.companion]
            if pet.bonus2 is None:
                self.version.problem(f"CapeVineRulesView: companion {one.companion} has no levelled bonus")
                return
            self.add(self.vine.key, CapeVinePageRules(
                vine=one, unlock_map_name=str(maps[one.unlock_map].name), companion_name=str(pet.display_name),
                companion_bonus=pet.bonus, companion_levelled=pet.bonus2,
                multiplier=RuleFormula(fact=CAPE_VINE_MULTIPLIER.name, rule="CapevineBonusMulti", arguments=[0]),
                last_only=[] if one.stats_add_up else one.stats))
