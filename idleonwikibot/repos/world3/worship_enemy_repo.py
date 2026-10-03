"""Worship's enemy ranks and sizes and their health, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.world3.worship_enemy import WorshipEnemy, WorshipScreen
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

RULES, HEALTH, ENEMIES = "worship_mob_rules", "WorshipMobHpMulti", "worship_enemies"

#: The screen's one row.
ONLY = "worship"


class WorshipScreenRepo(Repository[WorshipScreen]):
    """One row, ``worship``, from the ``worship_enemies`` code fact."""

    sections = (FACTS,)
    category = "Worlds/3"

    def build(self) -> None:
        fact = code_fact(self, ENEMIES)
        if fact is None:
            return
        self.add(ONLY, WorshipScreen(sizes=fact["sizes"], skull_cap=fact["skullCap"], soul_prefix=fact["soul"]["prefix"],
                                     soul_from=fact["soul"]["from"], tower_from=fact["towerFrom"]))


class WorshipEnemyRepo(Repository[WorshipEnemy]):
    """Rows ``rank <n>``, 0 to the highest skull, then ``size <n>``, from 1.

    The ranks stop at the screen's skull cap: ranks past it
    wear its skull, and the health keeps growing by the same rule.
    """

    sections = (FACTS,)
    category = "Worlds/3"

    screens: WorshipScreenRepo

    def build(self) -> None:
        screen = self.screens.get(ONLY)
        rules = game_rules(self, RULES)
        if screen is None or rules is None:
            return
        rule = rules[HEALTH]
        try:
            first = rule.run(1, 0)
            for rank in range(screen.skull_cap + 1):
                self.add(f"rank {rank}", WorshipEnemy(kind="rank", number=rank, health=rule.run(1, rank) / first))
            for size, name in enumerate(screen.sizes, start=1):
                self.add(f"size {size}", WorshipEnemy(kind="size", number=size, name=name, health=rule.run(size, 0)))
        except RuleRefused as error:
            self.version.problem(f"{RULES}: {error}")
