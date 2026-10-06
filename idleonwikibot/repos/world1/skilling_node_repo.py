"""The Mining, Choppin, Catching and Spelunking nodes, with the efficiency each yield needs, run from the game's rules."""

from __future__ import annotations

import re
from collections.abc import Callable

from idleonwikibot.facts.rules import GameRule, RuleRefused
from idleonwikibot.facts.world7.table_rules import HARVEST_RULES
from idleonwikibot.models.world1.skilling_node import SkillingNode
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_rules import least_whole
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.misc.map_repo import MapRepo

RULES = "harvest_rules"
CHANCE = "ChanceToHarvest"

#: Each skill's ``afkType``, and the ``SkillStats`` branch giving its items a hit.
SKILLS = {"MINING": "MiningOreValue", "CHOPPIN": "ChoppinOreValue", "CATCHING": "CatchingOreValue",
          "SPELUNKING": "SpelunkingOreValue"}

#: The yields of more than one item a hit the table gives.
MORE_ITEMS = (2, 3, 4)

#: The highest efficiency searched, many times any node's defence.
MOST = 10**15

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
    bound = {**NO_BONUS, monsters: {"h": {node: {"h": {"Defence": defence}}}}, key: node}
    return lambda efficiency: rule.run(efficiency, bindings=bound)


def _reaches(measure: Callable[[int], float], least: float, strictly: bool = False) -> Callable[[int], bool]:
    """Whether ``measure`` at an efficiency reaches ``least`` (passes it, with ``strictly``)."""

    def reaches(efficiency: int) -> bool:
        value = measure(efficiency)
        return value > least if strictly else value >= least

    return reaches


class SkillingNodeRepo(Repository[SkillingNode]):
    """One row per node of the four skills, keyed by its monster id, in the game's order."""
    category = "Worlds/1"

    monsters: MonsterRepo
    maps: MapRepo

    def build(self) -> None:
        rules = self.rules(HARVEST_RULES)
        if rules is None:
            return
        areas: dict[str, list[str]] = {}
        for one in self.maps.as_list:
            for node in (str(one.enemy), str(one.afk_target_side)):
                if node:
                    areas.setdefault(node, []).append(str(one.name).replace("_", " "))
        for monster in self.monsters.as_list:
            ore = SKILLS.get(str(monster.afk_type))
            if ore is None:
                continue
            node, defence = str(monster.internal_name), float(monster.defence)
            chance, items = _chance(rules[CHANCE], defence), _items(rules[ore], node, defence)
            try:
                row = SkillingNode(
                    id=node, skill=str(monster.afk_type), name=str(monster.name).replace("_", " "),
                    defence=defence, exp=monster.exp_given,
                    first_chance=least_whole(_reaches(chance, 0, strictly=True), 0, MOST),
                    every_hit=least_whole(_reaches(chance, 1), 0, MOST),
                    more_items=[least_whole(_reaches(items, n), 0, MOST) for n in MORE_ITEMS],
                    areas=list(dict.fromkeys(areas.get(node, []))),
                )
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{RULES} {node}: {error}")
                continue
            self.add(node, row)
