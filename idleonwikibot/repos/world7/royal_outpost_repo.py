"""The maps the Royal Guardian can build an outpost on, and the kills that clear each."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world7.royal_guardian_rules import ROYAL_GUARDIAN_RULES
from idleonwikibot.models.world7.royal_outpost import RoyalOutpost
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.misc.upgrades.armory_upgrade_repo import ArmoryUpgradeRepo
from idleonwikibot.repos.overrides import maps_per_world

#: The code fact holding the rules.
RULES = "royal_guardian_rules"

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
    category = "Worlds/7"

    maps: MapRepo
    armory: ArmoryUpgradeRepo

    def build(self) -> None:
        rules = self.rules(ROYAL_GUARDIAN_RULES)
        if rules is None:
            return
        try:
            reached = int(rules["MapWorldsUnlocked"].run(0, 0, bindings={"RoyalG(...)": self._bought}))
        except RuleRefused as error:
            self.version.problem(f"{type(self).__name__}: the worlds reached: {error}")
            return
        per_world = maps_per_world()
        bindings: dict[str, Any] = {
            "CustomLists": {"h": {DETAILS: self.section(DETAILS)}},
            "CustomMaps": {"h": {
                KILLS_SET: {"h": self.section(KILLS_SET)},
                SCREENS: {"h": self.section(SCREENS)},
            }},
        }
        for one in self.maps.as_list:
            index = int(one.id)
            try:
                if rules["HasOutpost"].run(index, 0, bindings=bindings) != 1:
                    continue
                kills = rules["OutpostKillsReq"].run(index, 0, bindings=bindings)
            except RuleRefused as error:
                self.version.problem(f"{type(self).__name__}: map {index}: {error}")
                continue
            world = index // per_world
            self.add(str(index), RoyalOutpost(
                map_id=index, map=one.internal_name, kills=kills, world=world, world_reached=world < reached,
            ))

    def _bought(self, name: str, row: float, _: float) -> float:
        """An Armory upgrade's bonus at the most a player can buy of it.

        Raises:
            RuleRefused: If the rule asks for anything but an Armory bonus.
        """
        if name != "ArmoryUpgBonus":
            raise RuleRefused(f"MapWorldsUnlocked reads RoyalG({name!r})")
        upgrades = self.armory.as_list
        one = upgrades[int(row)]
        on_shelf = getattr(one, "shelf", None) is not None
        return float(one.value) * float(one.max_level) if on_shelf else 0.0
