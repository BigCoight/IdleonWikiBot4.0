"""The Hat Rack page's join: the rack's rules with the map that unlocks them and the four things
that add to their count.

Built for the build being sent, never exported; a View's row sits with it.
"""

from __future__ import annotations

from idleonwikibot.facts.world_3.hat_rack.hat_rack_multiplier_rule import (
    HAT_RACK_MULTIPLIER,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_3.hat_rack.hat_rack_rules import HatRackRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.world_3.hat_rack.hat_rack_rules_facts import HatRackRulesFacts
from idleonwikibot.repos.world_7.minehead.minehead_opponent_repo import (
    MineheadOpponentRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_repo import SushiRepo


class HatRackPageRules(Model):
    """The rack's rules, with the name the game shows for its ``unlock_map``, and what each term of
    the multiplier's count is: the ``companion`` owned and levelled, the ``event_upgrade`` (worth
    ``event_times``), the Minehead ``opponent`` once beaten and the ``sushi`` once unlocked."""

    rack: HatRackRules
    unlock_map_name: str
    companion_name: str
    companion_bonus: Numeric
    companion_levelled: Numeric
    event_upgrade_name: str
    opponent_name: str
    opponent_bonus: Numeric
    sushi_name: str
    sushi_bonus: Numeric
    #: The multiplier on every deposited hat.
    multiplier: RuleFormula


class HatRackRulesView(View[HatRackPageRules]):
    """`HatRackRulesFacts`' one row joined by index with `MapNameRepo`, `CompanionRepo`,
    `EventShopUpgradeRepo`, `MineheadOpponentRepo` and `SushiRepo`. **An index none of a list's
    rows hold, or a companion with no levelled bonus, is a problem**, which holds the page."""

    place = Place("Hat Rack")

    rack: HatRackRulesFacts
    maps: MapNameRepo
    companions: CompanionRepo
    upgrades: EventShopUpgradeRepo
    opponents: MineheadOpponentRepo
    sushi: SushiRepo

    def build(self) -> None:
        maps, companions = self.maps.as_list, self.companions.as_list
        for one in self.rack.as_list:
            upgrade = next((row for row in self.upgrades.as_list if row.index == one.event_upgrade), None)
            opponent = self.opponents.get(str(one.opponent))
            dish = next((row for row in self.sushi.as_list if row.index == one.sushi), None)
            if (upgrade is None or opponent is None or dish is None
                    or not (0 <= one.unlock_map < len(maps) and 0 <= one.companion < len(companions))):
                self.version.problem(f"HatRackRulesView: map {one.unlock_map}, companion {one.companion}, event upgrade "
                                     f"{one.event_upgrade}, opponent {one.opponent} or sushi {one.sushi} is past the build's lists")
                return
            pet = companions[one.companion]
            if pet.bonus2 is None:
                self.version.problem(f"HatRackRulesView: companion {one.companion} has no levelled bonus")
                return
            self.add(self.rack.key, HatRackPageRules(
                rack=one, unlock_map_name=str(maps[one.unlock_map].name), companion_name=str(pet.display_name),
                companion_bonus=pet.bonus, companion_levelled=pet.bonus2, event_upgrade_name=str(upgrade.name),
                opponent_name=str(opponent.name), opponent_bonus=opponent.bonus_amount,
                sushi_name=str(dish.name), sushi_bonus=dish.unlock_bonus,
                multiplier=RuleFormula(fact=HAT_RACK_MULTIPLIER.name, rule="HatrackBonusMulti", arguments=[])))
