"""The maps the Royal Guardian can build an outpost on, and the kills that clear each."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_6.royal_guardian_rules import ROYAL_GUARDIAN_RULES
from idleonwikibot.models.world_6.royal_armory.royal_outpost import RoyalOutpost
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import maps_per_world
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.world_6.royal_armory.armory_upgrade_repo import ArmoryUpgradeRepo

#: The tables the rules read: every map's details, the kills set map by map,
#: and the maps that are screens of another.
DETAILS, KILLS_SET, SCREENS = "MapDetails", "RG_KillReq", "NonAFKscreens"


class RoyalOutpostRepo(Repository[RoyalOutpost]):
    """One row per map ``HasOutpost`` allows, keyed by the map's index.

    Both rules are run as the game runs them, over every map `MapRepo` holds:
    ``HasOutpost`` refuses a fixed list of maps, every fiftieth, a map that is a
    screen of another and one whose details mark it unused; ``OutpostKillsReq``
    takes the kills ``RG_KillReq`` sets for the map, else its formula of the
    map's index and its portal's first kill count. **Neither is restated here**:
    the tables are bound as the game holds them.

    **The worlds reached are the most the Armory can sell**: ``MapWorldsUnlocked``
    is run with every Armory upgrade on a shelf at its highest level and every
    one on no shelf at none, since nothing can buy it.
    """

    sections = (DETAILS, KILLS_SET, SCREENS)
    place = Place("Royal Armory", plumbing=True)

    maps: MapRepo
    armory: ArmoryUpgradeRepo

    def build(self) -> None:
        rules = self.rules(ROYAL_GUARDIAN_RULES)
        if rules is None:
            return
        try:
            reached = int(rules["MapWorldsUnlocked"].run(0, 0, bindings={"RoyalG(...)": self._bought}))
        except RuleRefused as error:
            self.refused("the worlds reached", error)
            return
        per_world = maps_per_world()
        bindings: dict[str, Any] = {
            "CustomLists": {"h": {DETAILS: self.version.section_read_by_rules(DETAILS)}},
            "CustomMaps": {"h": {
                KILLS_SET: {"h": self.version.section_read_by_rules(KILLS_SET)},
                SCREENS: {"h": self.version.section_read_by_rules(SCREENS)},
            }},
        }
        for one in self.maps.as_list:
            index = int(one.id)
            try:
                if rules["HasOutpost"].run(index, 0, bindings=bindings) != 1:
                    continue
                kills = rules["OutpostKillsReq"].run(index, 0, bindings=bindings)
            except RuleRefused as error:
                self.refused(f"map {index}", error)
                continue
            world = index // per_world
            self.add(str(index), RoyalOutpost(
                map_id=index, map=one.internal_name, kills=kills, world=world, world_reached=world < reached,
            ))

    def _bought(self, *arguments: Evaluated) -> Evaluated:
        """An Armory upgrade's bonus at the most a player can buy of it.

        Raises:
            RuleRefused: If the rule asks for anything but an Armory bonus.
        """
        name, row = arguments[0], arguments[1]
        if name != "ArmoryUpgBonus":
            raise RuleRefused(f"MapWorldsUnlocked reads RoyalG({name!r})")
        upgrades = self.armory.as_list
        one = upgrades[whole(row)]
        on_shelf = getattr(one, "shelf", None) is not None
        return float(one.value) * float(one.max_level) if on_shelf else 0.0
