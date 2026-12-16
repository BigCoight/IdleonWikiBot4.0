"""The Mining, Choppin, Catching and Spelunking nodes, with the efficiency each yield needs, run from the game's rules."""

from __future__ import annotations

import re
from collections.abc import Callable

from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.general.skills.harvest_rules import HARVEST_RULES
from idleonwikibot.models._core.plain_values import Figures
from idleonwikibot.models.general.skills.skilling_node import SkillingNode
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.maps.scene_monster_repo import SceneMonsterRepo

CHANCE = "ChanceToHarvest"

#: Each skill's ``afkType``, and the ``SkillStats`` branch giving its items a hit.
SKILLS = {"MINING": "MiningOreValue", "CHOPPIN": "ChoppinOreValue", "CATCHING": "CatchingOreValue",
          "SPELUNKING": "SpelunkingOreValue"}

#: The yields of more than one item a hit the table gives.
MORE_ITEMS = section_column((2, 3, 4))

#: The highest efficiency searched, as a multiple of the node's defence: four
#: items a hit take about 2,560 times it, so a node's every column is found
#: however large its defence grows.
MOST = 10**6

#: The bonuses a yield takes beyond efficiency, at nothing: a skill's prowess and
#: Choppin's buff (`GetBuffBonuses(460, 2)`).
#: How a rule reads the node's defence: ``<monsters>.h[<node>].h.Defence``, by
#: the locals the minifier chose.
DEFENCE = re.compile(r"(\w+)\.h\[(\w+)\]\.h\.Defence")
NO_BONUS = {"ArbitraryCode(...)": lambda *_arguments: 0, "GetBuffBonuses(...)": lambda *_arguments: 0}


def _chance(rule: GameRule, defence: float) -> Callable[[int], float]:
    return lambda efficiency: rule.run(bindings={"DummyNumbersStatManager": {"h": {"Chnc2HarvDN": efficiency / defence}}})


def _items(rule: GameRule, node: str, defence: float) -> Callable[[int], float]:
    found = DEFENCE.search(rule.expression)
    monsters, key = (found.group(1), found.group(2)) if found else ("s", "r")
    bound: dict[str, Evaluated] = {**NO_BONUS, monsters: {"h": {node: {"h": {"Defence": defence}}}}, key: node}
    return lambda efficiency: rule.run(efficiency, bindings=bound)


def _reaches(measure: Callable[[int], float], least: float, strictly: bool = False) -> Callable[[int], bool]:
    """Whether ``measure`` at an efficiency reaches ``least`` (passes it, with ``strictly``)."""

    def reaches(efficiency: int) -> bool:
        value = measure(efficiency)
        return value > least if strictly else value >= least

    return reaches


#: A catching node's id and its nest monster's, each followed by the same number.
BUG, NEST = "Bug", "BugNest"
#: The internal name of the game's filler map.
FILLER = "Z"
#: The ``afkType`` of a catching node.
CATCHING = "CATCHING"


class SkillingNodeRepo(Repository[SkillingNode]):
    """One row per node of the four skills, keyed by its monster id, in the game's order.

    A node's maps are those whose table names it (``enemy``, ``afk_target_side``) and those whose own
    code places it (`SceneMonsterRepo`).

    A catching node ``Bug<n>`` is drawn as nest ``BugNest<n>``, a monster of its own; the nest's name is
    the node's ``nest``. The game pairs them by number and puts nest ``n`` on the map ``BugNestCurrentMap``
    gives it, which is checked to be one of the node's own maps where both are known.
    """

    nest_map_values = Section(Figures, "BugNestCurrentMap", one=True)
    place = Place("Skills")

    monsters: MonsterRepo
    maps: MapRepo
    scenes: SceneMonsterRepo

    def build(self) -> None:
        rules = self.rules(HARVEST_RULES)
        if rules is None:
            return
        areas: dict[str, list[str]] = {}
        maps = self.maps.as_list
        for one in maps:
            for node in (str(one.enemy), str(one.afk_target_side)):
                if node:
                    areas.setdefault(node, []).append(str(one.name).replace("_", " "))
        # A node a map's own code places (Equinox Valley's dream nodes) works there too.
        for placed in self.scenes.as_list:
            if 0 <= int(placed.map) < len(maps):
                areas.setdefault(str(placed.monster), []).append(str(maps[int(placed.map)].name).replace("_", " "))
        for monster in self.monsters.as_list:
            ore = SKILLS.get(str(monster.afk_type))
            if ore is None:
                continue
            node, defence = str(monster.internal_name), float(monster.defence)
            chance, items = _chance(rules[CHANCE], defence), _items(rules[ore], node, defence)
            most = MOST * max(1, int(defence))
            try:
                row = SkillingNode(
                    id=node, skill=str(monster.afk_type), name=str(monster.name).replace("_", " "),
                    defence=defence, exp=monster.exp_given,
                    first_chance=least_whole(_reaches(chance, 0, strictly=True), 0, most),
                    every_hit=least_whole(_reaches(chance, 1), 0, most),
                    more_items=[least_whole(_reaches(items, n), 0, most) for n in MORE_ITEMS],
                    areas=list(dict.fromkeys(areas.get(node, []))),
                )
            except (RuleRefused, ValueError) as error:
                self.refused(f"{HARVEST_RULES.name} {node}", error)
                continue
            if row.skill == CATCHING:
                row = row.model_copy(update={"nest": self._nest(node, row.areas)})
            self.add(node, row)

    def _nest(self, node: str, areas: list[str]) -> str:
        """The name of catching node ``node``'s nest, "" where the game has none."""
        number = node.removeprefix(BUG)
        nest = self.monsters.get(f"{NEST}{number}") if number.isdigit() else None
        if nest is None:
            return ""
        nest_maps = self.nest_map_values.values
        maps = self.maps.as_list
        at = int(nest_maps[int(number) - 1]) if int(number) <= len(nest_maps) else -1
        # Map 99 and the like are the game's filler ("Z"), and 999 is past the maps: no place to check.
        if areas and 0 <= at < len(maps) and str(maps[at].internal_name) != FILLER                 and str(maps[at].name).replace("_", " ") not in areas:
            self.version.problem(f"SkillingNodeRepo: nest {NEST}{number} stands on map {at}, not on {node}'s maps")
        return str(nest.name).replace("_", " ")
