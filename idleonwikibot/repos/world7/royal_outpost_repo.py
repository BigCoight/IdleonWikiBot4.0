"""The maps the Royal Guardian can build an outpost on, and the kills that clear each."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world7.royal_outpost import RoyalOutpost
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules
from idleonwikibot.repos.misc.map_repo import MapRepo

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
    """

    sections = (DETAILS, KILLS_SET, SCREENS, FACTS)
    category = "Worlds/7"

    maps: MapRepo

    def build(self) -> None:
        rules = game_rules(self, RULES)
        if rules is None:
            return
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
            self.add(str(index), RoyalOutpost(map_id=index, map=one.internal_name, kills=kills))
